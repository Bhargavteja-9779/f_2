# HANDOFF (session 5, in progress)
## Running
- Reviewers R16-R21 launched as fresh background agents (outputs REVIEW/review_R16..R21.md + issues_R16..R21.csv). If the session died, check which files exist and relaunch the missing ones.
## Done
- Phases 0-6; reviews R00-R13 on v1 (174 issues, all status 'open' pending verifier).
- Amendment A2 corrected re-run complete; v2 secondary + post hoc analyses; v2 tables/figures; manuscript v2 rewritten, rendered, DOCX/PDF + Supplementary; `make analysis`, `make paper`; strict check_numbers 0; style_lint OK; 33/33 refs verified; tests 17 pass.
- Author responses: REVIEW/response_R00..R06.md + author_claims_A.csv (43 fixed, 11 limitation, 26 open) — complete.
- Author responses R07..R13 + author_claims_B.csv: written by an agent that was STOPPED at session end — check completeness before use.
- E.6 gate v3 (fresh scorer on v2): FAIL — interpretability 2 (< ref median 3.5), novelty 3 (< q75 3.25); total 36 vs ref median 31 (benchmark/benchmark_report_v3.md). E.6.5 iteration 2 required.
- Review cycle 1 on v2 (J.5): R14 (desk) and R15 (novelty) reports + issues CSVs received; R16-R21 NOT done (stopped).
## Next actions
1. DONE (session 5): R07-R13 responses complete.
2. Rebuild kit (`python3 scripts/make_review_kit.py`) and run reviewers R16 (statistician), R17 (data/generalisation), R18 (competitor), R19 (AE), R20 (final rejector), R21 (integrity) — each a fresh agent reading REVIEW/kit/README.md rules; outputs REVIEW/review_R<nn>.md + issues_R<nn>.csv.
3. Merge R14-R21 issues into REVIEW/issues.csv; fresh verifier sets statuses using author_claims_A/B.csv.
4. E.6.5 iteration 2 upgrades (register as amendment A3 BEFORE running): candidates — independent external cohort (BV-BRC), ResFinder/PointFinder baselines, mechanism-level interpretability (determinant effect sizes vs published MIC shifts; lineage-confounding test of SHAP), CLSI2020/EUCAST classifiers tuned on their own edition, cefoxitin rule keys.
## Known problems
- Needs cloud environment f_2 (env_01VDp8qLLv4wkA9f2n427CgW (session 5): ftp.ncbi.nlm.nih.gov, eutils, api.crossref.org, doi.org, api.openalex.org, zenodo.org). In a new account this environment will not exist: recreate it with those hosts.
- One subagent (benchmark scorer) was stopped by an API safeguard flag ("biology-adjacent"); scores it delivered are recorded as v3.
- api.datacite.org unreachable (OSF DOIs unverifiable).
- Open issues from responses: classifiers all tuned on CLSI 2026 bAcc; cefoxitin rule counts ESBLs; no power analysis; no ECOFF analysis; Salmonella gentamicin/cefoxitin/amox-clav tasks undiscussed; data/interim not shipped (make_splits.py).
## HUMAN BLOCKERS
- None blocking the loop. Human placeholders (authors, affiliations, CRediT, funding, repo URL/Zenodo DOI, exact AI model version + verification sentence) — manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
