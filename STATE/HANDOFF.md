# HANDOFF
## Done
- Phases 0-6 done (journal Frontiers in Microbiology; data frozen; prereg-v1; v1 release + A1 runs; manuscript v1; DOCX).
- Review rounds R00-R13 (REVIEW/review_R*.md); 174 issues in REVIEW/issues.csv (12 FATAL).
- Amendment A2 registered before v2 evaluation; A2 corrected release run COMPLETE (results/runs_v2, 1,287 units x 10 seeds, main + fresh).
- results/raw_results_v2.csv, results/task_level_v2.csv, results/statistics_v2.json; outcome vs decision rules in results/V2_DECISION.md.
## Key result (v2)
RQ2 formally supported only on interval-aware EA (Holm p=0.002); balanced accuracy n.s.; exact-only EA worse; RQ3 portability n.s.; non-inferior to retrained binary classifier; A1 fresh confirmation fails. Manuscript must be reframed (STATE/DECISIONS.md).
## Running
- Nothing.
## Next three actions
1. Point figure/table/values scripts (make_figures.py, make_tables.py, collect_values.py, mechanism_censoring.py, extra_analyses.py) at v2 outputs; regenerate figures/tables/manuscript_values.
2. Rewrite title/abstract/results/discussion per results/V2_DECISION.md; fix desk items (R00); check_numbers, style_lint; rebuild DOCX.
3. Write per-issue responses in REVIEW/issues.csv; run verifier round(s) to close issues.
## Known problems
- Data download needs the f_2 cloud environment (env_01CjGVictxjoXTa5sazrmBQ2, allows ftp.ncbi.nlm.nih.gov); Default blocks it.
## HUMAN BLOCKERS
- None.
