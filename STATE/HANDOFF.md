# HANDOFF
## Done
- Phases 0-6 done (journal Frontiers in Microbiology; data frozen; prereg-v1; v1 release + A1 runs; manuscript v1; DOCX).
- Session 2: review rounds R00-R13 done by independent subagents (REVIEW/review_R*.md); 174 issues in REVIEW/issues.csv (12 FATAL).
- Amendment A2 (experiments/PREREGISTRATION.md) written BEFORE any v2 evaluation: data QC (data/QC_V2.md, mic_long_v2.parquet), comparator '>x'->2x fix, EUCAST I/site fixes, intrinsic genes excluded from rule, deterministic tuning seed, abl_aft_hier without rule column, new controls linear_interval_hier and logistic_hier. tests/test_a2_fixes.py.
## Running
- A2 corrected release run -> results/runs_v2 (resumable). If the session dies rerun exactly:
  `bash scripts/run_a2_release.sh` (main then fresh, 19 methods; resumable).
- Session 3 estimate (4 CPU): main 715/1007 units done, ~1.7 h left; fresh 304 units ~1.8 h.
## Next three actions
1. Finish runs_v2 (main + fresh); summarise to results/raw_results_v2.csv.
2. scripts/statistics_v2.py (prereg Holm families, mean+median, sign test, species bootstrap, LOSO, exact EA, standard VME/ME, human subgroup).
3. Rewrite manuscript to v2 results (honest claims; title/abstract), fix desk items (R00), rebuild DOCX; responses; verifier closes issues.
## Known problems
- Session 3 works on claude/dreamy-dijkstra-im818v (push access appears available).
## HUMAN BLOCKERS
- Push access (link GitHub to Claude) to sync commits.
