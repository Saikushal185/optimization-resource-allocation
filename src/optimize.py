"""Budget allocation by linear programming.

Maximize total expected return sum(roi_i * x_i) subject to a total budget and
per-channel caps, solved exactly with scipy.optimize.linprog (HiGHS).
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "channels.csv"
TOTAL_BUDGET = 100_000.0


def solve_lp(roi, lo, hi, budget):
    # linprog minimizes; negate ROI to maximize return
    res = linprog(c=-roi, A_ub=np.ones((1, len(roi))), b_ub=[budget],
                  bounds=list(zip(lo, hi)), method="highs")
    return res.x, -res.fun


def main():
    df = pd.read_csv(DATA)
    roi = df["roi"].to_numpy()
    lo = df["min_spend"].to_numpy(dtype=float)
    hi = df["max_spend"].to_numpy(dtype=float)

    x_lp, ret_lp = solve_lp(roi, lo, hi, TOTAL_BUDGET)
    print(f"Budget ${TOTAL_BUDGET:,.0f} across {len(df)} channels\n")
    print(f"{'channel':<11} {'roi':>5} {'cap':>9} {'LP spend':>10}")
    for i, ch in enumerate(df["channel"]):
        print(f"{ch:<11} {roi[i]:>5.2f} {hi[i]:>9,.0f} {x_lp[i]:>10,.0f}")
    print(f"\nLP optimal return = ${ret_lp:,.0f}")
    print(f"Budget used (LP)  = ${x_lp.sum():,.0f}")


if __name__ == "__main__":
    main()
