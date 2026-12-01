# HANDOFF
## Done
- Phases 0-6 done (journal Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy; data frozen; prereg-v1; v1 + A1 runs).
- Review rounds R00-R13 on manuscript v1; 174 issues in REVIEW/issues.csv (all still 'open' until verifier pass).
- Amendment A2 corrected re-run COMPLETE (results/runs_v2; statistics_v2.json; posthoc_v2.json labelled post hoc).
- Manuscript v2 written and rendered (manuscript/source/manuscript.md -> rendered; Final_Manuscript.docx/.pdf; Supplementary_Material.docx/.pdf). Reframed: retaining censored MICs matters; interval likelihood no bAcc gain; EA definition reverses ranking; features > learners; corrected rule hard to beat; RQ3 n.s.
- One-command regeneration: `make analysis` (from committed per-seed results) and `make paper`.
- check_numbers (strict, marked render) 0 unmatched; style_lint OK; similarity OK; 33/33 refs verified; tests 17 pass; verify_state OK.
## Running
- Author-response subagents writing REVIEW/response_R00..R13.md and REVIEW/author_claims_A.csv / _B.csv (if absent after a restart: redo this step).
## Next three actions
1. Fresh verifier subagent: check each author claim against files; set status closed/open in REVIEW/issues.csv (author may not close own issues).
2. Re-run E.6 benchmark gate on v2 with a fresh scorer (benchmark/our_scores.csv, scripts/benchmark_compare.py -> benchmark_report_v3.md).
3. New full review cycle on v2 (R0, R2, R3, R5, R7, R10, R11, R12; "previous reviewers were too lenient"), fix, loop (J.5).
## Known problems
- Session needs cloud environment f_2 (env_01CjGVictxjoXTa5sazrmBQ2; allows ftp.ncbi.nlm.nih.gov, eutils, api.crossref.org, doi.org, api.openalex.org, zenodo.org). Default environment blocks NCBI FTP.
- api.datacite.org not reachable: OSF DOIs cannot be verified (Paidisetty 2026 citation dropped for this reason).
- Figure captions in matter.json contain a few hand-typed structural counts (task numbers, acceptance limits); check against tables before submission.
## HUMAN BLOCKERS
- None blocking the loop. Human-only placeholders (authors, affiliations, CRediT, funding, repository URL/Zenodo DOI, exact AI model version and author verification sentence in the Generative AI statement) must be filled by the human authors before submission (manuscript/AUTHOR_VERIFICATION_CHECKLIST.md).
