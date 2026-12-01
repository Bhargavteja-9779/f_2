#!/usr/bin/env bash
# A2 corrected release run (amendment A2): main task set, then fresh (A1) task set. Resumable via DONE markers.
set -euo pipefail
M=abl_aft_drop_censored,abl_aft_exactified,abl_aft_genes_only,abl_aft_hier,aft_hier,aft_xgb,amrfinder_rule,binary_clsi2020,binary_deposited,binary_eucast2026,binary_harmonised,binary_harmonised_hier,linear_interval,linear_interval_hier,logistic_hier,majority,multiclass_xgb,reg_exact_hier,reg_exact_xgb
python3 run_all.py --mode full --release --reason "A2 corrected re-analysis" --workers 4 --methods "$M" >> results/release_v2_main.log 2>&1
python3 run_all.py --mode full --release --reason "A2 corrected re-analysis" --workers 4 --methods "$M" --taskset fresh >> results/release_v2_fresh.log 2>&1
echo A2_RUN_COMPLETE >> results/release_v2_fresh.log
