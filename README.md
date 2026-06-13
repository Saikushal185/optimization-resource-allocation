# 📊 Optimization — Marketing Budget Allocation

An operations-research project: allocate a fixed marketing budget across
channels to **maximize expected return** under per-channel floors and
saturation caps. Solved exactly as a **linear program** with
`scipy.optimize.linprog` (HiGHS) and compared to a **greedy heuristic**, plus a
sensitivity sweep of the total budget.

## What this project demonstrates
- **LP modeling** — turning a business question (where should the budget go?)
  into an objective, decision variables, and constraints.
- **Exact optimization** — solving it with the HiGHS simplex/interior-point
  solver, not a hand-tuned rule.
- **Heuristic vs optimal** — a greedy "fill highest-ROI first" rule, which is
  provably optimal for *this* purely linear problem (a useful sanity check) but
  is the first thing to break once realistic non-linear effects appear.
- **Sensitivity analysis** — how the optimal return changes as the budget
  grows, surfacing diminishing returns once high-ROI channels saturate.

## Demo

```text
$ python3 src/optimize.py
Budget $100,000 across 8 channels

channel       roi       cap   LP spend     greedy
social       2.49    37,323     37,323     37,323
podcast      2.27    30,836     30,836     30,836
affiliate    2.18    27,624     27,624     27,624
influencer   1.91    27,844        743        743
