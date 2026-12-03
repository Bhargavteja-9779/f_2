#!/usr/bin/env bash
# A4/S8 release re-evaluation of multiclass_xgb with the EUCAST positive-class fix (tuned configs copied from results/runs_v2; resumable).
set -euo pipefail
python3 run_all.py --mode full --release --reason "A4 multiclass EUCAST fix" --workers 4 --methods multiclass_xgb --out results/runs_a4 >> results/release_a4_multiclass.log 2>&1
echo A4_RUN_COMPLETE >> results/release_a4_multiclass.log
