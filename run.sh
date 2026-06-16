#!/usr/bin/env bash
# Generate the allocation problem and solve it with LP vs a greedy heuristic.
set -e
cd "$(dirname "$0")"

pip install -r requirements.txt
python3 src/generate_data.py
python3 src/optimize.py
echo ""
echo "See reports/sensitivity.png and reports/metrics.json"
