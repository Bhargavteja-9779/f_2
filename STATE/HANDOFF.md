# HANDOFF (end of session 5, stopped at user request: usage limit)
## Done this session
- C.0 resume; new personal env f_2 (hosts: ftp.ncbi.nlm.nih.gov, eutils.ncbi.nlm.nih.gov, api.crossref.org, doi.org, api.openalex.org, zenodo.org). In a NEW ACCOUNT this environment will not exist: recreate it with those hosts before get_data.py (NCBI FTP is blocked otherwise).
- R07-R13 responses verified complete (author_claims_B.csv, 94 rows); issues.csv round labels normalised.
- Review cycle 1 on manuscript v2: R14, R15 (session 4), R16, R17, R19, R20, R21 received (REVIEW/review_R*.md + issues_R*.csv). R18 (competitor) COMPLETE: major revision, 5 MAJOR 5 MODERATE 5 MINOR; its training-CV control scripts in REVIEW/r18_controls/. Key: binary classifiers scored at untuned 0.5 threshold; train-derived threshold flips AFT-vs-CLSI2026 non-inferiority and hierarchical classifier beats rule by +0.028; AFT sigma fixed (drives exact-EA penalty); tuning-draw noise ~ effect sizes.
- DECISIONS D6 draft: iteration-2 upgrade candidates with prior-art check (CRyPTIC 2023 Nat Commun 10.1038/s41467-023-44325-5 must be cited).
## Consensus of cycle-1 reviewers (drives A3)
- Inference must be clustered by species (7 species, 53 dependent tasks); species-cluster CIs include zero for most effects (R16-1, R17-4, R19, R20).
- Drop-censored effect partly a sample-size artefact: add size-matched random-subsample control (R17-1); outcome-selected training set (R19).
- Interval-likelihood models worse than constant training-mode predictor on exact MICs: add constant baseline and report (R19, R20).
- Leakage: 13% locked-test isolates are genotype+antibiogram twins of training isolates across submitters (R17-2); single-submitter test sides for 5/7 species (R17-3); Salmonella locked test 40% not "a fifth" (R19, R20).
- RQ3 confounded: classifiers tuned on CLSI 2026 only (R20) -> edition-specific tuning.
- Hierarchical features test-informed; registered A1 confirmation failed and untouched A1 run unreported (R16-5, R20, R21-1, R21-2) -> report honestly, label exploratory.
- Rule baseline is own drug-key mapping, fires on marR_S3N (R19); 22% MICs from Vitek/Phoenix undisclosed (R19); multiclass ignores EUCAST R breakpoint (R20).
- Methods wording "independent review rounds" must say AI-simulated; deviations D5-D10 missing from Supplementary PDF; back-matter placeholders contradictory (R14-1, R21-3/5/7).
- Re-censoring / simulation study of EA requested (R19) = upgrade U2.
## Next actions
1. R18 done. 2. Merge R14-R21 issues into REVIEW/issues.csv; fresh verifier sets statuses (R00-R13 via author_claims_A/B.csv). 3. Register amendment A3 in experiments/PREREGISTRATION.md BEFORE running: U2 re-censoring experiment, U1 determinant MIC-shift under censoring treatments with SNP-cluster adjustment, species-cluster primary inference, size-matched control, constant baseline, twin-aware leakage sensitivity, edition-specific tuning; all on training/validation unless a release run is registered. 4. Implement, run, manuscript v3, responses R14-R21, rerun gate (benchmark_report_v4), next review cycle.
## Known problems
- api.datacite.org unreachable (OSF DOIs unverifiable).
- A benchmark-scorer subagent was once stopped by an API safeguard flag; keep agent prompts strictly computational.
## HUMAN BLOCKERS
- None blocking the loop. Human placeholders (authors, affiliations, CRediT, funding, repo URL/Zenodo DOI, exact AI model version + verification sentence) — manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
