"""Budget allocation by linear programming vs a greedy heuristic.

Maximize total expected return  sum(roi_i * x_i)  subject to:
  * sum(x_i) <= TOTAL_BUDGET            (budget)
  * min_spend_i <= x_i <= max_spend_i   (per-channel floors and caps)

This is a linear program, solved exactly with scipy.optimize.linprog
(HiGHS). We compare it to a greedy heuristic (fill the highest-ROI channels
first) — which is optimal for *this* LP but breaks once realistic non-linear
constraints appear — and run a sensitivity analysis sweeping the total budget.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "channels.csv"
REPORTS = ROOT / "reports"
TOTAL_BUDGET = 100_000.0


def solve_lp(roi, lo, hi, budget):
    # linprog minimizes; negate ROI to maximize return
    res = linprog(c=-roi, A_ub=np.ones((1, len(roi))), b_ub=[budget],
                  bounds=list(zip(lo, hi)), method="highs")
    return res.x, -res.fun


def solve_greedy(roi, lo, hi, budget):
    x = lo.copy().astype(float)
    remaining = budget - x.sum()
    for i in np.argsort(-roi):           # highest ROI first
        if remaining <= 0:
            break
        add = min(hi[i] - x[i], remaining)
        x[i] += add
        remaining -= add
    return x, float(roi @ x)


def main():
    df = pd.read_csv(DATA)
    roi = df["roi"].to_numpy()
    lo = df["min_spend"].to_numpy(dtype=float)
    hi = df["max_spend"].to_numpy(dtype=float)

    if lo.sum() > TOTAL_BUDGET:
        raise SystemExit("Infeasible: minimum spends exceed the budget")

    x_lp, ret_lp = solve_lp(roi, lo, hi, TOTAL_BUDGET)
    x_gr, ret_gr = solve_greedy(roi, lo, hi, TOTAL_BUDGET)

    print(f"Budget ${TOTAL_BUDGET:,.0f} across {len(df)} channels\n")
    print(f"{'channel':<11} {'roi':>5} {'cap':>9} {'LP spend':>10} "
          f"{'greedy':>10}")
    for i, ch in enumerate(df["channel"]):
        print(f"{ch:<11} {roi[i]:>5.2f} {hi[i]:>9,.0f} "
              f"{x_lp[i]:>10,.0f} {x_gr[i]:>10,.0f}")
    print(f"\nLP optimal return     = ${ret_lp:,.0f}")
    print(f"Greedy heuristic ret. = ${ret_gr:,.0f}  "
          f"({(ret_gr/ret_lp)*100:.2f}% of optimal)")
    print(f"Budget used (LP)      = ${x_lp.sum():,.0f}")

    # Sensitivity: optimal return vs total budget
    budgets = np.linspace(lo.sum() + 5000, hi.sum(), 25)
    returns = [solve_lp(roi, lo, hi, b)[1] for b in budgets]

    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "metrics.json").write_text(json.dumps({
        "total_budget": TOTAL_BUDGET,
        "lp_return": round(float(ret_lp), 2),
        "greedy_return": round(float(ret_gr), 2),
        "greedy_optimality_pct": round(float(ret_gr / ret_lp * 100), 3),
        "allocation": {ch: round(float(x_lp[i]), 0)
                       for i, ch in enumerate(df["channel"])},
    }, indent=2))

    plt.figure(figsize=(8, 5))
    plt.plot(budgets / 1000, np.array(returns) / 1000, marker="o", ms=3)
    plt.axvline(TOTAL_BUDGET / 1000, ls="--", color="grey",
                label="current budget")
    plt.xlabel("total budget ($k)"); plt.ylabel("optimal return ($k)")
    plt.title("Sensitivity: optimal return vs budget (diminishing returns)")
    plt.legend(); plt.tight_layout()
    plt.savefig(REPORTS / "sensitivity.png", dpi=110)
    print(f"\nWrote {REPORTS/'metrics.json'} and {REPORTS/'sensitivity.png'}")


if __name__ == "__main__":
    main()
