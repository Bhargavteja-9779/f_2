# Response to Reviewer R08 (reproduction)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 6, limitation 1, open 3.

## R08-1 (MAJOR)

> Hyperparameter sampling is seeded with Python's salted hash(), so tuning is not reproducible (two quick runs chose different configs; deterministic only with PYTHONHASHSEED)

**Response:** Fixed in code: `tune()` seeds `sample_configs` with `zlib.crc32(f"{method}|{species}|{drug}")` (src/bpdrift/experiment.py), covered by tests/test_a2_fixes.py::test_tuning_seed_deterministic. Sec 2.8 and README.md ("Hyperparameter sampling is seeded deterministically (CRC32 of method, species and drug)") state it. All reported results were re-run with this seeding (A2).

*Where:* Sec 2.8; README.md; PREREGISTRATION.md A2 correction (6). *Evidence:* src/bpdrift/experiment.py; tests/test_a2_fixes.py. *Claimed status:* fixed.

## R08-2 (MAJOR)

> EUCAST lookup drops 'Non-meningitis' systemic breakpoints; 7/53 tasks (incl. Kp meropenem/ciprofloxacin, E. coli ciprofloxacin) lose EUCAST labels; only 21/53 tasks have EUCAST coverage and this is undisclosed

**Response:** `lookup()` in src/bpdrift/breakpoints.py now keeps EUCAST systemic rows stored with site "Non-meningitis"/"Intravenous" (test: test_eucast_systemic_rows_used). Sec 2.4 states: "including EUCAST rows labelled for non-meningitis or intravenous use". EUCAST "I" is now on the susceptible side (A2 correction 3). The EUCAST analyses are restricted to tasks whose breakpoints differ, now 33 tasks (Sec 2.10, Table 5).

*Where:* Sec 2.4; Sec 2.10 (33 CLSI vs EUCAST tasks); PREREGISTRATION.md A2 correction (4). *Evidence:* src/bpdrift/breakpoints.py; tests/test_a2_fixes.py. *Claimed status:* fixed.

## R08-3 (MAJOR)

> README gives no regeneration path (stats, tables, figures, render, check, docx); check_numbers fails with 33 unmatched numbers when given used_values.json and passes only against the full values file

**Response:** README.md now documents the regeneration path: `make analysis` (statistics, post hoc, audit, error/SHAP/subgroup/cost analyses from results/runs_v2) and `make paper` (tables, figures, values, render, strict number check, lint, DOCX and PDF). scripts/check_numbers.py is now strict: it strips values inserted from placeholders in manuscript/rendered/manuscript_marked.md and fails on any remaining non-structural number; on the current files it reports "not structural: 0". It no longer accepts a number merely because it occurs somewhere in the values file.

*Where:* README.md 'Reproducing the reported (amendment A2) results'; Makefile targets analysis/paper. *Evidence:* Makefile; README.md; scripts/check_numbers.py. *Claimed status:* fixed.

## R08-4 (MAJOR)

> Kit/DOCX/PDF stale vs repo: 1,186 vs 1,341 logged accesses; kit Figure 7 differs from regenerated figure; cost numbers (9 s, 63 s) from partial logs (regenerated 7.7 s, 43.9 s)

**Response:** The access count is now generated from the log (2,628, Sec 2.11). Cost numbers come from the v2 logs (Supplementary Table S6; Sec 3.8: median tuning time 6.3 s for AFT). DOCX/PDF were rebuilt from the v2 manuscript (commit 54a7a168b). The v1 review kit was stale when this issue was raised. It has since been regenerated for v2 by scripts/make_review_kit.py (commit bff0615b5; REVIEW/kit/README.md "manuscript v2"; REVIEW/kit/manuscript.md has the v2 title). Old Figure 7 no longer exists.

*Where:* Sec 2.11 (2,628 accesses); Sec 3.8 and Supplementary Table S6 (cost); REVIEW/kit (regenerated). *Evidence:* manuscript/Final_Manuscript.docx; manuscript/Final_Manuscript.pdf; REVIEW/kit/README.md; scripts/make_review_kit.py; tables/TableS6_cost.md. *Claimed status:* fixed.

## R08-5 (MAJOR)

> Hard-coded numbers with no generating script (15-38% unseen alleles from an unlogged test-set inspection; 0.861/0.870 '34 of 50' really 34/16/3 of 53; 35, 11, 18 tasks; raw counts hard-coded in collect_values)

**Response:** Every number in the text is now a {{placeholder}} filled by scripts/collect_values.py from results/data files and checked by the strict check_numbers.py (see R08-3). The unlogged "15–38% unseen alleles" figure and the "34 of 50" inner-CV statement were removed from the manuscript rather than kept. The only literals left in collect_values.py are design constants (seeds, thresholds, software versions; `V["const"]`). Consequence: the unseen-allele failure mode is now described only qualitatively (Sec 4 para 3), see R13-9.

*Where:* Whole manuscript (all numbers are placeholders); scripts/collect_values.py. *Evidence:* scripts/collect_values.py; results/manuscript_values.json; scripts/check_numbers.py. *Claimed status:* fixed.

## R08-6 (MODERATE)

> Breakpoint audit artefacts: polymyxin B CLSI S=0.0001 placeholder makes the 42% Kp disagreement a mapping artefact; Campylobacter ciprofloxacin claim (EUCAST-based) is not in Fig 2C

**Response:** Partly addressed. Sec 3.1 and the Figure 2 caption now state that "for colistin and polymyxin B the current CLSI edition has no susceptible category, so every historical susceptible call disagrees", so the 42% K. pneumoniae–polymyxin B value is flagged as a consequence of the missing S category rather than drift; the breakpoint lookup itself was not changed for these agents. Still open: Sec 3.1 cites "48% for Campylobacter jejuni and ciprofloxacin (Figure 2C)", but Figure 2C does not show this pair. The value comes from results/audit_rq1.json `disagree_by_pair_top`, which compares deposited calls of any standard with the same-standard 2026 edition, whereas Figure 2C shows deposited CLSI calls only. The text–figure mismatch reported by the reviewer remains.

*Where:* Sec 3.1 para 2; Figure 2C and its caption. *Evidence:* results/audit_rq1.json; scripts/audit_rq1.py; figures/Figure2_audit.png. *Claimed status:* open.

## R08-7 (MODERATE)

> 'Single' release run was 3 invocations over 14 commits with duplicate accesses; preregistration only in own git repo, committed 29 min before test access; no external registry

**Response:** The three invocations and four duplicated units are disclosed in PREREGISTRATION.md D1, and Sec 2.11 reports every logged access. The protocol was only registered in the project's own git repository. Sec 2.11 says so ("registered in the repository before the first release run") and the Supplementary Material reproduces it verbatim with git timestamps. Registration in an external registry cannot be done retroactively. The short interval between registration and first access is not stated in the manuscript; readers can check it from the git history.

*Where:* Sec 2.11 ('The protocol was registered in the repository before the first release run'); PREREGISTRATION.md D1. *Evidence:* experiments/PREREGISTRATION.md; results/test_access_log.csv. *Claimed status:* limitation.

## R08-8 (MINOR)

> Stale or misnamed artefacts (error_records_aft vs aft_xgb); Pandas4Warning in collect_values

**Response:** The v2 artefacts are named by method (results/error_records_aft_xgb_v2.csv.gz, results/error_records_aft_hier_v2.csv.gz, error_analysis_*_v2.json). The v1 file error_records_aft.csv.gz is kept unchanged as a superseded v1 output (README "History"). We could not reproduce the pandas warning with the pinned pandas 3.0.5 when running the groupby/apply step of collect_values.py with warnings enabled. We did not re-run the whole script for this response.

*Where:* results/ (v2 artefact names). *Evidence:* results/error_records_aft_xgb_v2.csv.gz; scripts/collect_values.py. *Claimed status:* fixed.

## R08-9 (MINOR)

> Environment: only direct deps pinned, pypdf unpinned, Python version not in README, root system install, python vs python3

**Response:** Partly addressed. The Makefile and README consistently use `python3`, the manuscript states Python 3.13 (Sec 2.13) and scripts/setup_env.sh says "Python 3.13 tested". Not addressed: `pypdf` is still unpinned in requirements.txt, there is no full lock file of transitive dependencies, README.md does not state the Python version, and installation is still into the system interpreter.

*Where:* requirements.txt; README.md; scripts/setup_env.sh. *Evidence:* requirements.txt; scripts/setup_env.sh; Makefile. *Claimed status:* open.

## R08-10 (MINOR)

> Data availability placeholders; raw NCBI snapshot not archived, so upstream filtering cannot be re-checked

**Response:** Not yet addressed. The Data Availability Statement still contains "[REPOSITORY URL]" and "[Zenodo DOI]", which the human authors must fill in. Archiving the raw NCBI retrieval (not only the frozen derived file) is planned for that deposit and has not been done.

*Where:* Data Availability Statement (manuscript/build/matter.json). *Evidence:* manuscript/build/matter.json. *Claimed status:* open.
