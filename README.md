# 📊 Optimization — Marketing Budget Allocation

An operations-research project: allocate a fixed marketing budget across
channels to **maximize expected return** under per-channel floors and
saturation caps. Solved exactly as a **linear program** with
`scipy.optimize.linprog` (HiGHS) and compared to a **greedy heuristic**, plus a
sensitivity sweep of the total budget.

