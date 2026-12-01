# Review R08: reproduction review

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology, Original Research)
**Reviewer focus:** independent reproduction from a clean clone, following only the README.
**Scratch area:** `/tmp/reviewer_08/` (clone at `/tmp/reviewer_08/clone`, logs `*.log`). No tracked file outside `REVIEW/` was modified.

## 1. What I did (commands, timings, outcome)

| # | Command (in clean clone) | Time | Outcome |
|---|---|---|---|
| 1 | `git clone /home/user/f_2 /tmp/reviewer_08/clone` | <10 s | OK (617 MB, 507 MB of it `results/runs`) |
| 2 | `bash scripts/setup_env.sh` (README step 1) | 7 s | OK. pip already satisfied; 5 reference files downloaded; all 8 SHA-256 checksums match; 11/11 unit tests pass |
| 3 | `python3 run_all.py --mode quick` (README step 2) | 28 s | OK, 36 units. EUCAST classifier SKIPPED for both quick tasks ("labels unavailable"); see R08-2 |
| 4 | Second `run_all.py --mode quick` into a fresh dir | 28 s | **Tuned hyperparameters differ between the two runs** (see R08-1) |
| 5 | `scripts/make_tables.py` | 2 s | OK. All 7 tables byte-identical to the committed ones and to `REVIEW/kit/` |
| 6 | `scripts/make_figures.py` | 7 s | OK. All 14 figure files byte-identical to the committed ones. **The kit's Figure 7 (PNG and TIFF) differs from the committed figure** (R08-4) |
| 7 | `scripts/collect_values.py` | 1 s | OK (Pandas4Warning: future-incompatible call) |
| 8 | `scripts/render_manuscript.py` | <1 s | "68 placeholders; unresolved 0". Output identical to the committed `manuscript/rendered/manuscript.md`, **but that file differs from the kit manuscript** (1,341 vs 1,186 logged accesses) |
| 9 | `scripts/check_numbers.py manuscript/rendered/manuscript.md manuscript/rendered/used_values.json` (the file that render_manuscript's docstring says is "for check_numbers.py") | <1 s | **FAIL: 33 unmatched numbers**, exit 1 |
| 9b | same, run against `results/manuscript_values.json` | <1 s | passes (0 unmatched). Neither README nor Makefile says which file to use |
| 10 | Not in README, found by reading code: `summarise_runs.py results/runs` → `raw_results.csv` | 5 s | 123,680 rows, identical to the committed file |
| 11 | `audit_rq1.py`, `statistics.py`, `statistics_A1.py`, `mechanism_censoring.py`, `extra_analyses.py --part errors/shap/ci` | about 4 min | All JSON/CSV outputs identical to the committed ones (gzip timestamps aside) |
| 12 | `extra_analyses.py --part cost` | <1 s | **`cost_summary.csv` differs from the committed file**: AFT tuning median 7.7 s (manuscript says 9 s), multiclass 43.9 s (manuscript says 63 s) |
| 13 | Refit of one committed unit (Kp–amikacin, AFT, seed 0) from its committed `tuning.json` in release mode (clone only) | 4 s | metrics.json and predictions.parquet bit-identical to the committed ones |
| 14 | Quick mode twice with `PYTHONHASHSEED=0` | 2 × 28 s | identical metrics (md5 match), which confirms the cause of R08-1 |

**Skipped, each would take more than 15 minutes or touch live data:** a full re-run of `run_all.py --mode full` (1,125 units × 10 seeds; the logs show the release run took hours); `extra_analyses.py --part lcurve` (re-accesses the locked test, 53×4×3×5 fits); `get_data.py --rebuild` (live NCBI; by design will not match the frozen checksum); the DOCX build (`manuscript/build/build_docx.js`, a Node script that the README does not mention).

**Overall:** the downstream chain from committed per-seed results to tables, figures and statistics is deterministic and reproduces exactly. That is better than most submissions. However, (i) the upstream tuning cannot be reproduced, (ii) a breakpoint-lookup bug silently removes EUCAST breakpoints from 7 of 53 tasks, (iii) the review kit is stale relative to the repository, and (iv) several manuscript numbers do not come from any script.

## 2. Issues

### R08-1 MAJOR: hyperparameter search is seeded with Python's salted `hash()`, so tuning is not reproducible
- **Location:** `src/bpdrift/experiment.py:133`: `cfgs = sample_configs(space, ..., seed=hash((method, species, drug)) % 2**31)`. PREREGISTRATION §"Tuning" says the "sampling seed [is] derived from method/species/drug".
- **Evidence:** Python's string hash is randomised per process unless `PYTHONHASHSEED` is set. Two `python3 -c "print(hash(('aft_xgb','Klebsiella pneumoniae','amikacin'))%2**31)"` calls returned 1979191749 and 267074410. The variable is set nowhere in the repository. Two consecutive quick runs selected different configurations for every tuned method. For example, Kp–amikacin `aft_xgb` picked eta 0.1 / depth 2 / 300 trees in one run and eta 0.03 / depth 3 / 100 trees in the other, and `abl_aft_exactified` switched from a normal to a logistic distribution. With `PYTHONHASHSEED=0`, two runs are identical.
- **Why it matters:** the 12 random configurations evaluated for each of the 1,125 committed units depended on an unrecorded process salt. Nobody, the authors included, can regenerate `tuning.json` from scratch. The manuscript's claims of "deterministic seeds" and "the same tuning budget" therefore cannot be checked independently. Primary differences are of order 0.000–0.01 balanced accuracy, which is the same size as differences in tuning luck.
- **Fix:** derive the seed with `hashlib.sha256(f"{method}|{species}|{drug}".encode())`. Re-run tuning for all units and report whether any conclusion changes; at minimum, re-run the primary RQ2 and A1-H1 comparisons. State in Methods that the committed tuning was drawn under unrecorded salts.
- **Needs experiment:** yes (re-tune and re-run).

### R08-2 MAJOR: the EUCAST breakpoint lookup drops "Non-meningitis" rows, so 7 of 53 tasks silently lose their EUCAST breakpoints
- **Location:** `src/bpdrift/breakpoints.py` `lookup()`: `sub = sub[sub.site.isna() & (~sub.uti.astype(bool))]`.
- **Evidence:** in the AMR-package table, EUCAST 2026 systemic breakpoints for many Enterobacterales agents are stored with `site == "Non-meningitis"`. The filter discards them. `lookup('Escherichia coli','ciprofloxacin','EUCAST 2026')` returns `None`, although EUCAST gives S ≤ 0.25 / R > 0.5 mg/L. Only 21 of the 53 tasks have an EUCAST breakpoint. Seven of the missing 32 are lost purely because of this filter: E. coli ciprofloxacin, ceftriaxone and cefotaxime; S. enterica ceftriaxone; K. pneumoniae ceftriaxone, meropenem and ciprofloxacin. The last of these are the "heavily right-censored K. pneumoniae carbapenem and fluoroquinolone" tasks the manuscript highlights. The remaining missing tasks (for example the aminoglycosides) do legitimately lack an EUCAST systemic breakpoint.
- **Why it matters:** the CLSI↔EUCAST portability analysis (Section 3.4, Table 3, Figure 5, "18 tasks") and every EUCAST secondary metric rest on a reduced, non-random task set. Section 2.4 describes the rule as "systemic, non-urinary infections", which non-meningitis breakpoints satisfy. The manuscript nowhere says that EUCAST covers only 21 of 53 tasks.
- **Fix:** treat `Non-meningitis` (and similar systemic site labels) as systemic, re-derive EUCAST labels, re-train `binary_eucast2026`, re-run RQ3 and the EUCAST audit, and report task coverage per edition.
- **Needs experiment:** yes.

### R08-3 MAJOR: the README does not document how to regenerate results, tables, figures or the manuscript, and the regeneration path that is documented fails
- **Location:** `README.md`, `Makefile`, `scripts/check_numbers.py` docstring, `scripts/render_manuscript.py` docstring.
- **Evidence:** the README gives only setup and quick mode, plus "Full pre-registered study: see experiments/PREREGISTRATION.md". There is no command for the full run, the release run (`--release --reason`), the fresh task set (`--taskset fresh`), `summarise_runs.py`, the statistics scripts, `extra_analyses.py` parts, `mechanism_censoring.py`, `audit_rq1.py`, the table, figure and value scripts, rendering, the number check, or the DOCX build (Node, `build_docx.js`, undocumented dependency). I had to infer the order from docstrings. The Makefile has no targets for these steps. `render_manuscript.py` writes `used_values.json` "for check_numbers.py", but running the check with that file fails with 33 unmatched numbers. It passes only with `results/manuscript_values.json`, a file with hundreds of values in which any coincidental match passes, which weakens the check considerably. The README also points readers to `CLAUDE.md` and `STATE/` for "project state", which is not reproduction documentation.
- **Why it matters:** this is pattern G3. A reader following the README cannot regenerate a single table or figure.
- **Fix:** add a `make reproduce` target (or a README section) that runs, in order: summarise → audit → statistics → statistics_A1 → mechanism → extra analyses → tables → figures → values → render → check → docx. Give expected runtimes. Make `check_numbers.py` take `used_values.json` and pass.
- **Needs experiment:** no.

### R08-4 MAJOR: the submitted kit, DOCX and PDF are stale relative to the repository's own outputs
- **Location:** Methods §2.10; Figure 7; Section 3.7.
- **Evidence:**
  1. The kit manuscript, `Final_Manuscript.docx` and the kit PDF say "1,186 logged task–method accesses". The re-rendered manuscript and `results/test_access_log.csv` give 1,341. The extra 155 lines include learning-curve accesses made after the text was rendered.
  2. `REVIEW/kit/figures/Figure7_learning_curve.png` differs from the regenerated and committed `figures/Figure7_learning_curve.png`. At 100% of training groups, the kit shows AFT-v1 ≈ 0.895 and censored-as-exact regression ≈ 0.895; the committed figure shows 0.876 and 0.836. The kit version is also inconsistent with Table 4, where the AFT mean is 0.875.
  3. The cost numbers in Section 3.7 (AFT tuning 9 s, multiclass 63 s) come from a `cost_summary.csv` built from 6,530 of the 11,250 run logs. Regenerating it from the committed runs gives 7.7 s and 43.9 s.
- **Why it matters:** reviewers were given figures and numbers that the code does not produce. That undermines the claim that "every number comes from results/".
- **Fix:** rebuild the kit, DOCX and PDF from the final results and add a CI check that the kit figures hash-match `figures/`.
- **Needs experiment:** no.

### R08-5 MAJOR: several manuscript numbers are hard-coded and have no generating script; one implies an unlogged look at the test set
- **Location:** `manuscript/source/manuscript.md` §3.5, §3.6, §3.3, §3.4; `scripts/collect_values.py` lines 5–9.
- **Evidence:**
  1. "for several drugs 15–38% of test isolates carried a drug-relevant allele that never appeared in that task's training data". No script in `scripts/` computes this, and `error_analysis.json` has no such field. The sentence begins "Inspecting the held-out laboratories showed…". That is an inspection of locked-test genotypes that does not appear in `test_access_log.csv` and that motivated Amendment A1.
  2. "0.861 to 0.870 (34 of 50 tasks improved, p = 0.008)" is typed by hand. Re-computing from `results/dev/iteration1_inner_cv.csv` gives 53 tasks with 34 wins, 16 losses and 3 ties, Wilcoxon p = 0.0081, and these values are means. "34 of 50" misstates that.
  3. "35 tasks", "11 tasks", "18 tasks", "near 0.13", "> 0.25", "> 0.3" are typed by hand.
  4. `collect_values.py` hard-codes `n_biosamples_raw = 43544`, `n_antibiogram_rows_raw = 554881`, `n_linked_isolates_pd = 32041` and `n_dropped_dups = 1380`. These enter the allow-list as if they had been computed.
- **Why it matters:** these values cannot be audited. Point 1 also matters for the integrity of the test-set lock: the amendment was designed after looking at test-set genotypes.
- **Fix:** compute every number with a script, including the unseen-allele shares from training data only, or from a logged test access. Log the inspection that motivated A1. Disclose in §2.13 that the idea came from locked-test inspection.
- **Needs experiment:** no (analysis scripts only).

### R08-6 MODERATE: breakpoint-audit artefacts are presented as breakpoint drift
- **Location:** §3.1, Figure 2C, `results/audit_rq1_by_task.csv`.
- **Evidence:** CLSI gives polymyxin B no susceptible category for Enterobacterales. The pipeline stores `S = 0.0001` (`lookup('Klebsiella pneumoniae','polymyxin B','CLSI 2026')`), so every isolate becomes non-susceptible. The 42% "disagreement" for K. pneumoniae–polymyxin B (the top bar in Figure 2C) is therefore a mapping artefact, not a revision. Campylobacter–ciprofloxacin, which the text lists among the leaders, has 0.0% CLSI disagreement and does not appear in Figure 2C. Its 79–81% figure is the EUCAST comparison, which most plausibly reflects deposited calls based on ECOFFs or mislabelled standards (NARMS).
- **Fix:** exclude agents without an S category from S/NS audits, or treat them separately. Separate standard-attribution errors from genuine revisions. Correct the text so it matches Figure 2C.
- **Needs experiment:** no (re-analysis).

### R08-7 MODERATE: the "single preregistered release run" and the preregistration itself are weaker than the text implies
- **Location:** §2.10; `results/test_access_log.csv`; `git log -- experiments/PREREGISTRATION.md`.
- **Evidence:** the v1 "release run" spans three invocations ("prereg-v1 release run", "…resumed after thread fix", "…resumed after worker restart") and 14 different commit hashes. Four task–method pairs were accessed twice. `src/` did not change between these commits; only the threading and logging in `run_all.py` did. I verified this with `git diff`. The preregistration is a file in the authors' own git repository, committed 29 minutes before the first test access (05:00:32 vs 05:01:56). Amendment A1 was committed 32 s before the first fresh-task access. There is no external, timestamped registry (OSF, AsPredicted).
- **Fix:** describe the run as "three resumed invocations of one locked configuration" and list the duplicates. Deposit the preregistration and amendment on OSF or Zenodo with their git hashes, and soften "preregistered" to "registered in the project repository before test access".
- **Needs experiment:** no.

### R08-8 MINOR: stale or misnamed artefacts
- `extra_analyses.py --part errors` writes `results/error_records_aft_xgb.csv.gz`, but the committed file is `error_records_aft.csv.gz`. The content is identical; the name comes from an older version of the script.
- `collect_values.py` raises Pandas4Warning (`max(1)` positional argument), which will break under pandas 4.

### R08-9 MINOR: environment specification
- `requirements.txt` pins only direct dependencies, and `pypdf` is unpinned. There is no lock file or container.
- The README does not state Python 3.13, which is only in a comment in `setup_env.sh`.
- `setup_env.sh` installs into the system interpreter as root.
- The README uses `python`, while the scripts and Makefile use `python3`.

### R08-10 MINOR: data deposit not finalised
- The DOCX Data Availability statement still contains `[REPOSITORY URL]` and `[Zenodo DOI]`.
- The frozen parquet (with BioSample accessions) and the split files are committed and checksummed, which is good. The raw BioSample snapshot (43,544 records) and the Pathogen Detection metadata download are not archived. The upstream filtering steps (43,544 → 30,475) therefore cannot be re-checked once NCBI changes.

## 3. Check against REVIEW/real_reviewer_patterns.md (reproduction-relevant)

| Pattern | Status |
|---|---|
| G1 data deposited | Partly: frozen analysis table and splits committed; raw snapshot not archived; DOI placeholder (R08-10) |
| G2 tools, versions, DB pinned | Good: AMRFinderPlus 4.2.5/4.2.7, DB 2026-10-29.1, AMR commit, library versions. Broken by the tuning salt (R08-1) |
| G3 environment and install | Install works; README regeneration path missing (R08-3); no lock file (R08-9) |
| B2 leakage / test-set reuse | Test access logged, but an unlogged genotype inspection motivated A1 (R08-5); release run resumed (R08-7) |
| A1 breakpoint handling | Versioned, but the EUCAST lookup bug (R08-2) and the polymyxin S-placeholder artefact (R08-6) |
| C4 split and tuning documented | Documented, but not reproducible (R08-1) |
| H1 TRIPOD-style flow | Not assessed in depth here; see the writing review |

## 4. Scores and recommendation

| Criterion | Score (1–10) |
|---|---|
| Novelty | 5 |
| Rigour | 5 |
| Statistics | 5 |
| Reproducibility | 6 (excellent downstream determinism; upstream tuning not reproducible; EUCAST bug; stale kit) |
| Clarity | 6 |
| Journal fit | 7 |

**Recommendation: Major revision.** The conclusions most at risk are the EUCAST portability results (R08-2) and the claim that the work is reproducible end to end (R08-1, R08-3, R08-4). Both can be fixed, but the fixes require re-tuning and re-running the EUCAST analyses.
