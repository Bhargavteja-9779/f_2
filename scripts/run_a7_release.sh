#!/usr/bin/env bash
# A7/V2 release re-evaluation of the CLSI-label binary classifiers with corrected training labels (re-tuned, seeds 0-9; resumable).
set -euo pipefail
python3 run_all.py --mode full --release --reason "A7 binary truth fix" --workers 3 --methods binary_harmonised,binary_harmonised_hier --out results/runs_a7 >> results/release_a7_binary.log 2>&1
echo A7_RUN_COMPLETE >> results/release_a7_binary.log
