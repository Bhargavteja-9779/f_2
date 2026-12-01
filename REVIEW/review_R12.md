# Review R12: Integrity and leakage audit

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology submission; REVIEW/kit/manuscript.md, manuscript/Final_Manuscript.docx)

**Reviewer focus:** test-set access, pre-registration deviations, seeds, originality, reference verification, the Generative AI statement, data licences, selective reporting, and whether the manuscript's numbers trace to the results files. Under this round's rules any integrity finding is automatically FATAL.

**Scratch work:** /tmp/reviewer_R12/. I modified no tracked file outside REVIEW/.

## What I checked, and how

| Item | Evidence used |
|---|---|
| Test-access log | `results/test_access_log.csv` (1,341 rows), parsed by reason, commit, timestamp, and (task, method) duplicates; compared with `git log` timestamps of the pre-registration tag (1aa110ac0, 05:00:32 UTC), release completion (9d24ba097, 09:18:42), amendment A1 (72fb288e1, 09:25:02) and the manuscript commits (754e2e842 10:25:47; da89422f9 10:26:13; 59f9d648c 10:29:33) |
| Pre-registration | `experiments/PREREGISTRATION.md` and `git diff 1aa110ac0 HEAD`. The v1 body is unchanged; only A1 was appended. |
| Statistics | `results/statistics.json`, `results/statistics_A1.json`, `scripts/statistics.py` (Holm families) |
| Seeds | `results/raw_results.csv`: all 1,119 (task, method) units have exactly seeds 0–9, so seeds comply with prereg §7 |
| Numbers | `scripts/check_numbers.py` run on the kit manuscript and on `manuscript/rendered/manuscript.md`; placeholders traced in `manuscript/source/manuscript.md` and `scripts/collect_values.py` |
| Originality | `REVIEW/similarity_report.md`; `scripts/similarity_check.py` re-run at n = 8 and n = 6 |
| References | `manuscript/references/verification.csv`, `scripts/verify_refs.py`, in-text citations against the reference list in the DOCX |
| Generative AI statement | DOCX converted to text with pandoc |
| Licences | `data/DATASETS.md` |
| Selective reporting | `git log --stat -- results experiments`, `results/dev/iteration1_inner_cv.csv`, `scripts/make_figures.py`, `results/shap_top10_aft_hier.csv` |

Some things are done well. The v1 pre-registration body was never edited after the tag. A1 was committed 15 s before the first fresh-task access (09:25:19 vs 09:25:34). All seeds are complete. Every reported p-value I checked matches the JSON files. The post hoc evaluation on the 53 v1 tasks is labelled post hoc in Table 5. These points do not offset the problems below.

---

## Issues

### R12-1 — FATAL — A1 confirmation failed but is reported as "confirmed"
- **Location:** Abstract ("confirmed on 16 tasks that no model had seen, gave a small but consistent improvement"); §3.6 heading ("...improve prediction and confirm on fresh tasks"); §3.6 text ("we therefore report it as a confirmed but modest gain"); Discussion ¶3 ("a small, confirmed improvement"); Conclusion ("decisive").
- **Evidence:** Amendment A1 registers **A1-H1: `aft_hier` > `aft_xgb` (primary metric, fresh locked test)**. In `statistics_A1.json` (A1H1_fresh_locked_test), n = 15, mean diff 0.031, Wilcoxon p = 0.0554 (Holm 0.0554), `significant: false`. The fresh external temporal set gives p = 0.052, also not significant. The superiority half of A1-H2 against `binary_harmonised_hier` also failed: p = 0.22, and the **mean difference is negative (−0.004)**. The only significant result is the cluster-disjoint subset (p = 0.018), which A1 never named as the confirmatory endpoint. Pre-registration §10 says: "Non-significant differences will be reported as such, never as improvements."
- **Why it matters:** This is outcome switching from the registered endpoint to a favourable subset. The headline novelty claim of the second half of the paper rests on it.
- **Fix:** State in the abstract, §3.6 heading and Discussion that **A1-H1 was not confirmed** (p = 0.055) and that the superiority hypothesis A1-H2 over the hierarchical binary classifier failed. Report the cluster-disjoint result as secondary and exploratory. Remove "confirmed" and "consistent" everywhere. Retitle §3.6.
- **New experiment:** No.

### R12-2 — FATAL — Number of test-set accesses misreported; manuscript written while test evaluations were still running
- **Location:** §2.10 ("1,186 logged task–method accesses in 6 release invocations"). The same figure is in Final_Manuscript.docx.
- **Evidence:** The log has **1,341** rows. `results/manuscript_values.json` → `access.n_lines = 1341`. `manuscript/rendered/manuscript.md` says 1,341, but the kit and the DOCX say 1,186. `check_numbers.py REVIEW/kit/manuscript.md` flags exactly this number as unmatched. The 1,186 figure is a snapshot taken during the learning-curve release run: rows "prereg §12 learning curve" run from 10:18:40 to **10:29:31**, after the manuscript draft commit (10:25:47) and the review snapshot (10:26:13). At least 136 accesses (1,341 − 1,205) happened after the manuscript text was committed. Other defects in the log:
  - Four v1 units were logged twice (E. coli cefoxitin `binary_deposited`, E. coli chloramphenicol `multiclass_xgb`, E. coli gentamicin `binary_deposited` and `binary_harmonised`).
  - Six fresh-task accesses (S. aureus linezolid: rule and binary methods) have no results in `raw_results.csv`.
  - The "1 release run" of prereg §11 was in fact three invocations: 4 + 170 + 483 rows, across "thread fix" and "worker restart".
- **Why it matters:** The number of looks at the locked test is the paper's main safeguard against test-set overfitting. Understating it by 155 accesses (12%) is a reporting integrity failure, whatever the cause.
- **Fix:** Report the correct total, plus a table broken down by reason (v1 4/170/483; A1 fresh 260; A1 post hoc 212; learning curve 212), the duplicates, and the accesses without results. Freeze the manuscript only after all test evaluations finish, and regenerate the DOCX from `manuscript/rendered`.
- **New experiment:** No.

### R12-3 — FATAL — RQ3 Holm family split against the pre-registration, turning a failed hypothesis into "supported"; superiority re-framed as equivalence
- **Location:** §3.4; Discussion ¶2 ("and better when moving to CLSI breakpoints"); title ("transfers across ... breakpoint editions"); amendment A1 ("RQ3 was supported only for EUCAST 2026 → CLSI 2026"); `scripts/statistics.py` lines 57–59.
- **Evidence:**
  - Prereg §9 defines **one** RQ3 Holm family with "up to 3" comparisons: AFT vs `binary_clsi2020` (CLSI 2026 truth); AFT vs `binary_harmonised` (EUCAST truth); AFT vs `binary_eucast2026` (CLSI truth).
  - `statistics.py` calls `compare()` separately for each scenario, so Holm runs within each call. The EUCAST→CLSI comparison is a family of one: p_holm = p_raw = 0.0386.
  - Under the registered family, the raw p-values are 0.131, 0.605 and 0.0386, and the smallest Holm-adjusted p is 0.0386 × 3 = **0.116**. **RQ3 is not supported in any scenario.**
  - §3.4 also says AFT was "numerically above a classifier trained on 2026 labels". In `statistics.json` the median difference is **−0.0003**, with 5 wins and 6 losses.
  - Prereg RQ3 is a superiority hypothesis ("beat stale-edition classifiers"). The paper now presents it as equivalence ("matched", "transfers ... as well as"). The only equivalence margin registered is the CLSI 2026 non-inferiority test against `binary_harmonised`.
  - Prereg §10's failure rule says that if neither RQ2 nor RQ3 is supported, the method claim fails. With RQ3 failed, the method claim survives only through the external-temporal arm of RQ2, which the manuscript does not say.
- **Fix:** Recompute RQ3 with the registered family and report RQ3 as not supported. Delete "better when moving to CLSI" and "numerically above". Disclose the family change as a deviation. Retitle, since "transfers across breakpoint editions" is a re-framed failed hypothesis.
- **New experiment:** No.

### R12-4 — FATAL — Selective presentation: learning-curve comparators and Figure 6B feature exclusion
- **Location:** §2.12, §3.7, Figure 7; §3.6 last sentence, Figure 6B.
- **Evidence:**
  - **Learning curve.** Prereg §12 says "AFT and the **two strongest comparators**". By locked-test mean balanced accuracy (`statistics.json` RQ4), the two strongest were `linear_interval` (0.869) and `binary_deposited` (0.863). The run used `binary_harmonised` (0.858) and `reg_exact_xgb` (0.836, the **weakest** ML comparator). It also added `aft_hier_lcurve`, which was not registered, on the already-seen v1 test. §3.7 then claims "AFT-hier at or above the comparators at every fraction" with no post hoc label, and the Figure 7 caption does not say post hoc.
  - **Figure 6B.** `scripts/make_figures.py:119` drops the feature `N:n_tokens` (number of determinants) before taking the "top features". In K. pneumoniae–levofloxacin it ranks **3rd** (mean |SHAP| 1.04, above qnrB). Across tasks, `n_tokens` is in the top 10 for 41/53 tasks and ranks 1st in 2. `collect_values.py:32` also drops it before computing "the highest-weighted feature was a drug-relevant determinant in 63% of tasks". With all features kept, the share is 32/53 = **60.4%**, and 45% of all top-3 features are not drug-relevant. The caption and text do not mention the exclusion.
- **Why it matters:** Picking weak comparators and hiding a non-specific burden feature both bias the reader towards the authors' model and towards "interpretable structure". Reviewer patterns B1/F1/F3 (lineage or burden markers) apply directly.
- **Fix:** Re-run the learning curve with the registered comparators (linear interval and binary deposited), keeping the others if wanted, and label `aft_hier` as post hoc. Restore `n_tokens` in Figure 6B and in the 63% statistic, or state and justify the exclusion. Show SHAP summaries across tasks, not one hand-picked task.
- **New experiment:** Yes (learning-curve re-run, minor compute).

### R12-5 — FATAL — Undisclosed deviations and unreported registered analyses; post hoc analyses presented as confirmatory
- **Location:** PREREGISTRATION.md "Deviations: (none yet)"; §2.12; §3.3; Abstract ("gains concentrated in tasks with heavily right-censored MICs").
- **Evidence:**
  - Prereg §11 requires every later change to be recorded under Deviations, which still reads "(none yet)". Undisclosed deviations: the RQ3 family split (R12-3); the learning-curve comparators (R12-4); the separate RQ2-EA family with 5 comparators, where RQ2 registered 3; and the genes-only ablation tested as its own unadjusted family.
  - The **censoring-mechanism analysis (§3.3, Figure 4)** is not in the pre-registration or in Methods. Commit 781801546 calls it "mechanism analysis (exploratory)". The 10% "ambiguity-inducing censoring" cut-off is post hoc. Yet it is in the abstract, and the text says "This is the mechanism the method was designed to address". It does not replicate on the fresh tasks with v1 features (ρ = 0.27, p = 0.32; Figure 4A).
  - **Registered but not run or not reported:** `abl_aft_hier` (A1 says it will be evaluated on fresh tasks; it is absent from the access log and `raw_results.csv`); error analysis "by submitter" (`error_analysis.json` has only rule-hit, distance and species); SHAP effects "compared with published single-site interval-regression effects" (Lipworth et al.); memory cost; per-species breakdown in the main text; RQ1 disagreement under EUCAST 2026; per-task bootstrap CIs over isolates (`task_ci.csv` exists but is not cited).
- **Fix:** Fill in the Deviations section and add a Supplementary "Pre-registration compliance" table listing each registered item as reported / where, deviated / why, or not done / why. Label §3.3 and Figure 4 as exploratory and remove that claim from the abstract, or move it to a clearly post hoc paragraph. Run or report the missing registered analyses.
- **New experiment:** Partly (by-submitter error analysis and the SHAP comparison with published effects use existing predictions).

### R12-6 — FATAL — Generative AI statement asserts human verification that the materials do not support
- **Location:** DOCX "Generative AI Statement"; author block; Author Contributions; Data Availability.
- **Evidence:**
  - The statement says "All datasets, code, numerical results, figures and citations were verified by the authors against the primary sources". But the author block is "[Author One], [Author Two]", Author Contributions and Funding are template placeholders, and Data Availability gives "[REPOSITORY URL]" and "[Zenodo DOI]".
  - The git history shows pre-registration (05:00), release run, amendment, A1 runs, manuscript and DOCX (10:29) within about 5.5 h on a single day, all committed by an autonomous agent.
  - Citation "verification" is `scripts/verify_refs.py`, which only checks that each DOI resolves in Crossref or DataCite.
  - The test-access count error (R12-2), the mislabelled statistics (R12-8) and the uncited references (R12-10) show that no full human check of numbers and citations took place.
- **Why it matters:** Frontiers requires an accurate disclosure. A claim of human verification that has not been done misrepresents who is accountable for the content.
- **Fix:** Either have named human authors actually carry out and document the verification (which items, by whom, when), or rewrite the statement to describe accurately what was automated and what was checked by people. Complete the author, contribution, funding and repository fields before resubmission.
- **New experiment:** No.

### R12-7 — MAJOR — The fresh confirmation set is not independent of the inspected test data; "no model had seen" overstates
- **Location:** Abstract ("16 tasks that no model had seen"); §2.13; Discussion ("a fresh set of tasks that no model had touched"); §2.5 ("external temporal set that was never used for any decision").
- **Evidence:**
  - The fresh tasks reuse the same isolate split. **67% of the fresh tasks' locked-test isolates (564/842)** are also in the locked test of the v1 tasks.
  - The A1 feature design was motivated by inspecting those held-out laboratories' genotypes: "15–38% of test isolates carried a drug-relevant allele that never appeared in that task's training data". Fresh-task *labels* were unseen, but the test *feature distribution* that motivated the change was not.
  - The A1 "What was seen" paragraph explicitly uses v1 external-temporal results ("supported on the external temporal set"). This contradicts §2.5's statement that the external set was never used for any decision.
- **Fix:** Disclose the isolate overlap and its implications. Correct §2.5. For a genuinely independent confirmation, evaluate on isolates absent from every previously inspected set, for example NCBI submissions after the 2026-11-29 freeze, or held-out submitters never used in any test set.
- **New experiment:** Yes.

### R12-8 — MAJOR — The number-provenance check passes numbers attached to the wrong statistic
- **Location:** §3.2, §3.6, §3.4; `scripts/check_numbers.py`.
- **Evidence:**
  - §3.2: "median 0.858 balanced accuracy for the edition-specific classifier". The source placeholder is `binary_harmonised.mean_comp` (a **mean**). Table 2 gives the median as **0.887**. The sentence is also garbled: it sets a classifier's balanced accuracy against the rule's major-error rate.
  - §3.6: "AFT-hier reached a **median** balanced accuracy of 0.827". The placeholder is `mean_prop`, a mean.
  - §3.2: essential agreement improved "by a median of 0.026 **dilution**". EA is a proportion of isolates, not a dilution.
  - §3.4: "numerically above" is false (R12-3). The "63%" figure depends on an undisclosed exclusion (R12-4).
  - `check_numbers.py` accepts any single digit, any year, and any number that appears *anywhere* in the values JSON, whatever its meaning. It therefore cannot catch these errors.
- **Fix:** Correct each statement. Change the checker so every number is bound to a named placeholder whose key encodes the statistic (mean, median, CI, p), and lint the text around it ("median" next to a `mean_*` key is an error).
- **New experiment:** No.

### R12-9 — MODERATE — Analysis and logging code changed during and after the release run
- **Location:** `scripts/statistics.py`; `run_all.py` (commit 8b2815e04).
- **Evidence:**
  - `statistics.py` was first committed at 05:04:31, after the pre-registration tag (05:00:32) and after the first locked-test accesses (05:01:56). It was modified again at 10:13 after all results were known (0cc4abbe4).
  - During the release run (05:08), `run_all.py` changed its logging so that a unit is logged once, and only if some seed is still incomplete. Earlier partial runs of a unit are therefore not recorded separately.
  - Downstream reads of stored locked-test predictions (error analysis, Figure 6A, mechanism analysis) are never logged.
- **Fix:** Disclose these changes. Tag the analysis code with the pre-registration, or state the commit used. Log every read of locked-test predictions.
- **New experiment:** No.

### R12-10 — MODERATE — Reference list problems; "verified" means only that the DOI resolves
- **Location:** Reference list; `manuscript/references/verification.csv`.
- **Evidence:**
  - All 30 DOIs resolve (29 Crossref, 1 DataCite).
  - **Six listed references are never cited in the text:** McDermott 2016, CRyPTIC 2024, Kahlmeter 2023, Elseifi 2026, VanOeffelen 2021 and Weis 2022. Weis 2022 is the cross-site benchmark that reviewer pattern D3 expects to be *discussed*.
  - The text cites "Nguyen et al., 2018a,b", but the list has Nguyen 2018 (Sci Rep) and Nguyen **2019** (J Clin Microbiol) with no a/b suffixes.
  - The Paidisetty entry is malformed ("Rohin Paidisetty (2026)"). It is an OSF pre-registration on almost the same question (catalogue version and breakpoint edition vs discordance in NCBI Pathogen Detection) and gets one clause; any overlap or relationship should be stated.
  - Quantitative claims rest on a bioRxiv preprint (Aselstyne 2026) that is labelled only in the list.
  - No check was made that any cited source supports the sentence citing it.
- **Fix:** Cite or remove the six orphan references. Fix the Nguyen labels and years. Format Paidisetty correctly and discuss its relationship to this study. Check each citation's content against its claim.
- **New experiment:** No.

### R12-11 — MODERATE — AMRFinderPlus database version heterogeneity is a potential temporal confound
- **Location:** §2.1; `data/DATASETS.md` D2/D4.
- **Evidence:** Genotypes were called with AMRFinderPlus 4.2.5/4.2.7 and DB releases from 2025-12-03.1 to 2026-08-07.1, varying by isolate. The rule and hierarchy use catalogue 2026-10-29.1. The calling-DB version will correlate with submission and processing date, and therefore with the external temporal split. The "unseen allele" phenomenon may partly reflect DB version rather than biology.
- **Fix:** Tabulate DB version by split. Run a sensitivity analysis restricted to one DB version, or re-call AMRFinderPlus with a single DB.
- **New experiment:** Yes (sensitivity analysis).

### R12-12 — MINOR — The similarity screen covers abstracts only
- **Location:** REVIEW/similarity_report.md.
- **Evidence:** The 8-gram comparison was against 386 records, of which only 354 have abstracts. No full texts were checked. At n = 6, two further near-overlaps appear: Batisti Biffignandi 2024 ("minimum inhibitory concentrations (MICs) are the") and an IJACSA 2026 paper ("Brier score and expected calibration error"). Both are trivial.
- **Fix:** Run a full-text similarity check (iThenticate or Crossref Similarity Check) and correct the "386 abstracts" wording.
- **New experiment:** No.

### R12-13 — MINOR — Licences of the released derived data are not stated
- **Location:** data/DATASETS.md; Data Availability.
- **Evidence:** The licence of the released frozen dataset and code is not stated. The breakpoint values come from the AMR R package (GPL-2) but originate in CLSI/EUCAST documents with their own terms (CLSI M100 is copyrighted). The NCBI statement simplifies NCBI's disclaimer (submitters may retain rights).
- **Fix:** Add LICENSE files (code, data), state the terms that apply to CLSI/EUCAST breakpoints, and cite NCBI's data-use policy accurately.
- **New experiment:** No.

### R12-14 — MINOR — "16 fresh tasks" but the inferential tests use 15
- **Location:** Abstract, §2.13, §3.6.
- **Evidence:** All A1 balanced-accuracy tests have n = 15. For S. aureus linezolid, the rule and binary units were logged as accessed but have no results.
- **Fix:** Say why the task drops out, and give n = 15 wherever a test is reported.
- **New experiment:** No.

---

## Check against REVIEW/real_reviewer_patterns.md (integrity-relevant subset)
- **B2 (leakage / duplicates / preprocessing):** Feature vocabulary is fitted on training data only. Submitter-held-out and cluster-disjoint subsets are reported. **However**, the A1 design draws on inspection of the test set (R12-7), and the DB-version confound is not handled (R12-11).
- **C3 (uncertainty):** Bootstrap CIs exist. Per-task CIs (`task_ci.csv`) are not reported.
- **C4 (procedure documented / consistent):** Holm families are inconsistent with the pre-registration (R12-3, R12-5).
- **D1/D2 (rule and null baselines):** Both present. The rule's lower VME (0.029 vs 0.090 for AFT) is under-reported in the text.
- **F1/F2/F3 (interpretability, overclaiming):** "Interpretable structure" relies on a hidden burden feature and one hand-picked task (R12-4).
- **G1–G3 (reproducibility):** Code, splits, hashes and per-seed results exist. The repository URL and DOI are placeholders.
- **H1 (TRIPOD-style reporting):** No TRIPOD/TRIPOD-AI checklist; the data flow is only partially given.
- **H2 (clinical overstatement):** The limitations paragraph is appropriately cautious.

## Why there are this many FATAL items
Round rules make every integrity finding FATAL. Each item above is an objective mismatch, verified from the repository: registered rule vs reported claim, log vs text, registered Holm family vs code, registered comparator vs used comparator, figure code vs caption, or declared verification vs evidence. None depends on my judgement of the science.

## Scores (1–10)
- Novelty: 5
- Rigour: 3
- Statistics: 3
- Reproducibility: 5
- Clarity: 5
- Journal fit: 6

## Recommendation: **Reject**
The underlying audit and the pre-registered v1 analysis are valuable and largely reported honestly in §3.2. But the second half of the paper reports a failed confirmatory hypothesis as confirmed, splits a registered Holm family to rescue RQ3, presents comparators and features selectively, understates the number of test-set accesses, and contains an unsupported human-verification declaration. These must all be corrected, and the deviations disclosed, before the work can be considered again.
