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
display      1.57    21,110      3,474      3,474
...
LP optimal return     = $229,921
Greedy heuristic ret. = $229,921  (100.00% of optimal)
Budget used (LP)      = $100,000
```

The LP pours money into the highest-ROI channels until they hit their caps,
then spills the remainder into the next best — fully using the budget. The
greedy heuristic matches it exactly here, which is the *correct* result for a
linear objective with simple bounds and a teaching point in itself.
`reports/sensitivity.png` shows the diminishing-returns curve as budget scales.

## Methods

| Method | Where | Idea |
|---|---|---|
| Linear program | `src/optimize.py` | HiGHS exact solve of max-return LP |
| Greedy heuristic | `src/optimize.py` | fill highest-ROI channels first |
| Sensitivity sweep | `src/optimize.py` | re-solve across a range of budgets |

## Project structure
```
optimization-resource-allocation/
├── data/channels.csv       # generated channel ROI, caps, floors
├── src/
│   ├── generate_data.py    # build the allocation instance
│   └── optimize.py         # LP vs greedy, allocation, sensitivity plot
├── reports/                # metrics.json, sensitivity.png
├── requirements.txt
├── torun.txt
└── license.md
```

## Run it
```bash
./run.sh        # or see torun.txt
```

**Production swap**: add diminishing-returns (concave) response curves and
solve as a convex program (cvxpy), or integer constraints (PuLP/OR-Tools) for
indivisible buys — exactly where the greedy heuristic stops being optimal.
