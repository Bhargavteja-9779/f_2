# HANDOFF
## Done
- Phase 0: journal = Frontiers in Microbiology (section Antimicrobials, Resistance and Chemotherapy).
- Topic frozen: censoring-aware genome→MIC prediction (AFT boosting) on NCBI public data, portability across labs and breakpoint editions. Literature matrix (53), novelty map, benchmark gate v1 PASS (planned study).
- Data frozen (data/frozen/mic_long_v1.parquet), splits + 53 tasks, leakage audit, PREREGISTRATION.md (tag prereg-v1 local; see STATE/TAGS.md).
## Running
- 2026-11-30 08:40 UTC: release run resumed after a worker restart (1,709/~6,890 seed-units done). If the session dies, rerun exactly: `python3 run_all.py --mode full --release --reason "prereg-v1 release run (resumed)" --workers 4` (resumable; DONE markers skip). Throughput ≈ 60 seed-units/min on 4 CPUs.
- Peer-review pattern collection (REVIEW/real_reviewer_patterns.md) delegated to a subagent; if missing, redo J.2b.
- Full release run (see state.json next_action). Results land in results/runs/<task>__<method>/<hash>/seed_k/ with DONE markers; rerun the same command to resume.
## Next three actions
1. Finish full release run; `python scripts/summarise_runs.py results/runs results/raw_results.csv`.
2. Statistics script (Wilcoxon over tasks, Holm, bootstrap) → results/statistics.json; RQ1 audit tables.
3. Additional pre-specified analyses (learning curve, error analysis, SHAP), figures/tables; tag experiments-v1; fresh-agent benchmark re-score.
## Known problems
- Tag pushes blocked (403) → STATE/TAGS.md. Live NCBI data change daily → frozen dataset is authoritative.
- CLSI Enterobacterales breakpoints in AMR package only from 2019/2020 (CLSI 2020 edition used for portability).
## HUMAN BLOCKERS
- none
