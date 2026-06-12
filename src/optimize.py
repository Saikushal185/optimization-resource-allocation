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


def solve_lp(roi, hi, budget):
    res = linprog(c=roi, A_ub=np.ones((1, len(roi))), b_ub=[budget],
                  bounds=list(zip(np.zeros(len(roi)), hi)), method="highs")
    return res.x, res.fun


def main():
    df = pd.read_csv(DATA)
    roi = df["roi"].to_numpy()
    hi = df["max_spend"].to_numpy(dtype=float)

    x_lp, ret_lp = solve_lp(roi, hi, TOTAL_BUDGET)
    print(f"Budget ${TOTAL_BUDGET:,.0f} across {len(df)} channels")
    print(f"LP return = ${ret_lp:,.0f}")


if __name__ == "__main__":
    main()
