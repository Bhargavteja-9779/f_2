# Review R21: integrity and leakage audit

**Manuscript:** "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (manuscript v2, Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy)
**Role:** integrity and leakage auditor (round R21)
**Date:** 2026-12-02

## Scope of the audit

I followed REVIEW/kit/README.md. I did not open STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md or any earlier REVIEW/review_*, response_*, issues*.csv or author_claims*.csv file. Beyond the kit, and as this audit allows, I read results/test_access_log.csv, experiments/PREREGISTRATION.md, REVIEW/similarity_report.md, manuscript/references/verification.csv, data/DATASETS.md, data/LEAKAGE_AUDIT.md and data/QC_V2.md. I also inspected the git history read-only (`git log`, `git show`, `git diff`). I did not commit, check out or change anything, and I did not run any release or test-set evaluation. Every computation below used committed result files only.

What I did:

1. **Test-access log.** Tabulated 2,628 log rows by reason and commit. Checked every historical version of the log on all branches (25 versions) against the final file. The log is append-only: no row was ever removed. Cross-checked the log against every `config.yaml` with `release: true` under results/runs and results/runs_v2: 1,125 and 1,287 task–method units, and none is missing from the log. Also matched access timestamps to amendment commit times.
2. **Amendment timing.** Prereg v1 was committed at 2026-11-30 05:00:32 and the first test access came at 05:01:56. A1 was committed at 09:25:02 (text fixed at 09:25:19), against a first A1 access at 09:25:34. A2 was committed at 2026-12-01 16:17:56, against a first A2 access at 16:18:47. Deviations D5–D8 were committed at 2026-12-01 23:48 and D9–D10 at 2026-12-02 03:57, both after all results existed. Diffs of src/ and run_all.py across both release runs: in the A2 run only the wrapper scripts/run_a2_release.sh was added; in the v1 run the access-logging code in run_all.py changed.
3. **Seeds.** Refit seeds are 0–9 for every method in raw_results_v2.csv (19 methods). The split seed is 20261130, and the learning-curve seeds are 0–4. All match the registration.
4. **Number reproduction.** From raw_results_v2.csv, task_level_v2.csv, statistics_v2.json, posthoc_v2.json, error_analysis_aft_xgb_v2.json, per_submitter_v2.csv, subgroup_human_v2.csv, shap_top10_aft_hier_v2.csv, mechanism_censoring_v2.json, cost_summary_v2.csv, pred_cost_v2.csv, audit_rq1.json and the frozen data, I independently recomputed about 60 manuscript numbers. These include the headline RQ2 results (0.187, +0.019, +0.012, Wilcoxon and Holm p), RQ3, RQ4, A1, PH1/PH2, EA, error-by-distance, per-submitter range, human subgroup, SHAP share, cost, dataset counts and audit shares. All reproduce. The one small discrepancy is noted under R21-20.
5. **Selective reporting.** Compared every registered RQ, metric, analysis and family in PREREGISTRATION.md (v1, A1, A2) with the manuscript, the tables and the Supplementary Material PDF (text extracted).
6. **Citations.** All 33 entries in verification.csv are marked verified. I re-queried 19 DOIs live against api.crossref.org: Aselstyne, both Tamma papers, Gerada, Holt, Elseifi, Lipworth, Sallam, Yu, Barnwal, Berends, Batisti Biffignandi, Cusack, Van, Humphries, CRyPTIC, Hu, Michael and Kahlmeter. I also re-queried the Shuaibu deposit against the Zenodo API. Every record exists, and authors, titles, journals, volumes and pages match the reference list except for the minor points under R21-19. I did not check whether each source supports the specific sentence it is cited for, except for Shuaibu.
7. **Generative-AI statement and data licences.** Checked against the Frontiers policy: name, version and source of the tool; description of its use; human responsibility; AI not credited as an author. Also checked the repository for licence files.

Overall verdict on integrity: **no fabrication found and no unlogged test access found.** The access log is complete with respect to the stored outputs, the numbers reproduce, the seeds are the registered ones, and every reference exists. The problems are with disclosure and with the confirmatory framing:

- The decision to add the paper's main positive finding was informed by the test set.
- The only untouched confirmation is not reported.
- The deviations written after the results are missing from the Supplementary Material.
- The "independent" reviews that triggered the corrections were AI-simulated, and those simulated reviewers had seen the test results.
- The back matter is not ready for submission.

None of these, in my judgement, reaches FATAL, because each is at least partly disclosed somewhere: in the Supplementary protocol, in the AI statement or in Section 2.11. Taken together, though, they mean the confirmatory claims cannot stand as written.

## Issues

### R21-1 — MAJOR — The hierarchical representation (the paper's main positive result) was designed after inspecting the locked test set; the main text says "chosen on training-set cross-validation"
- **Location:** Abstract ("improved every learner by 0.027–0.035 (post hoc), more than any choice of loss"); §2.11 ("chosen on training-set cross-validation after the error analysis of the first run"); §3.5; §4 paragraph 3 and the recommendations; Conclusion; Supplementary Methods, Amendment A1 "Diagnosis".
- **Evidence:**
  - Amendment A1 (commit 72fb288e1, 2026-11-30 09:25:02) justifies the upgrade with a locked-test analysis: "(ii) … 15–38% of test isolates carrying a drug-relevant determinant carry ≥1 relevant allele absent from the training vocabulary, while the catalogue rule recognises them".
  - That commit also adds results/error_analysis.json, which is built from locked-test predictions.
  - No committed script computes the "15–38%" figure: `grep` for vocabulary-gap code in scripts/ and src/ finds nothing, and `git log -S"15–38%"` shows the figure appears only in text files. So this test-informed analysis is neither reproducible nor logged as a test-set use.
  - The hierarchical gains reported in the abstract (PH1, Figure 4A, Table S8) are measured on the same locked test that motivated the design.
  - The registered fresh-task confirmation was not significant (see R21-2).
  - The "fresh" tasks' locked-test isolates overlap 67% with the main locked test (A2 text), which is the same isolate pool used for the diagnosis.
- **Why it matters:** This is test-informed model development: a transductive look at test covariates, followed by evaluation on those same isolates. The main text describes the choice as made by training cross-validation and does not say that a locked-test error analysis prompted it. The abstract, Discussion and recommendations nonetheless promote "catalogue-aware features matter more than the censoring model" as a headline, and the confirmatory evidence does not support it.
- **Fix:**
  1. In §2.11 and in the Limitations, state that the representation was motivated by an analysis of locked-test predictions and genotypes.
  2. Commit the script that produced the 15–38% figure, and list this analysis among the test-set uses in §2.11.
  3. Remove "more than any choice of loss" and the feature recommendation from the abstract and conclusion, or qualify them explicitly as hypothesis-generating findings from a test-informed design whose registered confirmation failed.
  4. Consider retitling the claim in §3.5 accordingly.
- **New experiment:** No. A genuinely untouched confirmation, for example on isolates deposited after the data freeze, would be the only way to restore the claim; that is optional.

### R21-2 — MAJOR — The "registered confirmation of amendment A1" reported in the paper is a second evaluation of the same test data with changed code and a changed multiplicity family; the untouched, one-shot confirmation is not reported
- **Location:** Abstract ("a registered confirmation on 15 further tasks was not significant"); §3.5 paragraph 3; Table 6; Table S3; Supplementary Methods A1 and A2.
- **Evidence:**
  - The registered A1 confirmation ran once, on 2026-11-30 09:25–09:35. The log shows 260 accesses with reason "amendment A1 confirmation on fresh task set". Results are in results/statistics_A1.json:
    - A1-H1 (aft_hier vs aft_xgb, fresh locked test, 15 tasks): +0.031, CI [0.004, 0.054], 11/4, Holm p = 0.055.
    - A1-H2 vs reg_exact_hier: +0.051, Holm p = 0.005 (significant).
    - A1-H2 vs binary_harmonised_hier: −0.004, Holm p = 0.22.
    - Non-inferiority: met.
  - The manuscript instead reports the A2 re-run of the same fresh tasks: +0.013, CI −0.055 to +0.059, Holm p = 0.83, and −0.032, Holm p = 0.83 (statistics_v2.json, A1_fresh_locked_test).
  - The re-run differs from the registered analysis in three ways:
    - the fresh tasks were evaluated a second time (part of the 1,287 A2 accesses);
    - the code differed, including the comparator coding;
    - A1's registered H1 family (one comparison) and H2 family (two comparisons) were merged into one three-comparison Holm family in A2.
  - Table S3 compares v1 and v2 only for the main tasks and has no A1 row.
- **Why it matters:** The registration explicitly called this the "primary confirmation", evaluated "once" on data "never evaluated by any method". It was the only untouched confirmatory test in the study, and readers are never shown its result. Calling the second evaluation "the registered confirmation" misdescribes it. Reporting it would not have helped the authors (the original H1 was also non-significant), but registration discipline requires reporting it.
- **Fix:**
  1. Report the original A1 confirmation with its registered families, alongside the A2 re-analysis, and label the latter "corrected re-analysis (second access to the fresh tasks)".
  2. Add A1 rows to Table S3.
  3. Note that the original A1-H2 result against reg_exact_hier used the mis-coded comparator.
  4. Describe the family merge as a deviation.
- **New experiment:** No.

### R21-3 — MAJOR — Six post-result deviations (D5–D10) are missing from the Supplementary Material, although the manuscript says it contains "the registered protocol with its deviations"
- **Location:** Supplementary_Material.pdf (Supplementary Methods); Back matter ("Supplementary Methods containing the registered protocol, its deviations and amendments A1 and A2"); Data Availability.
- **Evidence:**
  - In the text extracted from Supplementary_Material.pdf, the deviations stop at D4.
  - experiments/PREREGISTRATION.md also contains:
    - D5: learning curve not reported;
    - D6: the planned comparison of SHAP values with published effect estimates not done;
    - D7: post hoc families PH1/PH2;
    - D8: S. aureus–linezolid excluded;
    - D9: RQ1 confidence intervals bootstrap records, not isolates;
    - D10: the registered rank-biserial correlation dropped.
  - D5–D8 were committed at 2026-12-01T23:48Z and D9–D10 at 2026-12-02T03:57Z. Both batches came after the A2 results (fa62d709d, 22:04Z) and after the PDF was built (54a7a168b, 23:47Z).
  - D5–D8 are also dated "2026-12-02" although they were committed on 2026-12-01 UTC.
- **Why it matters:** A reader of the submitted package cannot see that a registered RQ5 analysis was run and withheld, that a registered effect size was dropped, or that the RQ1 confidence intervals understate uncertainty. A deviation list that exists only in a repository the reviewers cannot see does not count as disclosure.
- **Fix:**
  1. Regenerate the Supplementary Material from the current protocol.
  2. Add a deviation table giving, for each item, the date (UTC), the commit hash, whether it was written before or after the relevant results, and its effect on the conclusions.
  3. Mention the key deviations in §2.11.
- **New experiment:** No.

### R21-4 — MODERATE — The registered effect-size estimand (median paired difference, task-bootstrap CI, rank-biserial) was replaced after v1 results by the mean with a species-cluster CI, and the abstract headlines the larger mean
- **Location:** Abstract; §2.10; §3.2–3.4; Tables 3–6; Supplementary A2 ("Statistics").
- **Evidence:**
  - Prereg §9 registered: "Effect size: median paired difference with 95% bootstrap CI (10,000 resamples of tasks); also matched-pairs rank-biserial correlation".
  - Prereg §9 also registered the non-inferiority test as a "one-sided 97.5% bootstrap CI of the median difference".
  - A2 (16:17Z on 2026-12-01) was written after v1 had shown a median Δ of +0.000 (A1 text). It made the mean and the species-cluster CI the reported quantities.
  - The abstract now reports means: +0.019 (median +0.002), −0.146 for exact EA (median −0.088) and 0.187 (median 0.154).
  - The non-inferiority result in §3.4 is the species-cluster CI of the mean, not the registered median-based bound. That bound, median_lower_975 = 0.000 in statistics_v2.json, also passes.
  - The manuscript does not say the estimand changed. D10 (dropping rank-biserial) is in the repository only (see R21-3).
- **Why it matters:** Changing the summary statistic after seeing the data is a recognised outcome-switching risk. Here it does not reverse any conclusion, but it inflates the abstract's numbers by roughly 10-fold for the primary comparison.
- **Fix:**
  1. Report the registered median and its task-bootstrap CI first, in the abstract and in Table 3.
  2. Give the mean and the species-cluster CI as a declared additional analysis.
  3. Report rank-biserial or list its omission in §2.10.
  4. Report the registered non-inferiority bound.
- **New experiment:** No.

### R21-5 — MAJOR — The 14 "independent review rounds" that triggered the corrections were AI-simulated reviews, and those simulated reviewers had seen the test results
- **Location:** §1 last paragraph ("Independent review of a first analysis found errors…"); §2.11 ("Fourteen independent review rounds…"); Supplementary A2 ("Why. Fourteen independent review rounds…"); Generative AI statement ("ran simulated peer-review rounds").
- **Evidence:**
  - The Generative AI statement says the autonomous agent "ran simulated peer-review rounds".
  - A2 cites REVIEW/review_R00..R13.md. The git history shows these review files were produced and committed by the agent's own session (commits dcde01a61–5020c26b1, 2026-12-01 15:57–16:12Z), about five minutes before A2 was committed.
  - The simulated reviewers were given the v1 manuscript and results, including the test-set results.
- **Why it matters:**
  - "Independent review" will be read as review by independent humans or external peers. The text presents the corrections as externally prompted and outcome-blind ("defined by the protocol and clinical standards rather than by their effect on results"), while the actors who proposed them were AI reviewers with full knowledge of the test results, run inside the same system.
  - The corrections happen to have reduced the AFT advantage (Table S3), which mitigates concern about the direction of bias. But readers cannot judge selective correction: whether flagged errors that would have helped the AFT model were acted on while others were not.
- **Fix:**
  1. Replace "independent review" everywhere with an accurate description, for example "AI-simulated internal review rounds run by the same agent framework, with access to the test-set results".
  2. Provide, in the Supplementary Material, the full list of errors those rounds flagged and the action taken on each (corrected / not corrected, with reason), so that selective correction can be ruled out.
- **New experiment:** No.

### R21-6 — MODERATE — "Preregistered" rests on commits to a private repository written by the agent itself, with no external timestamp and no immutable tag
- **Location:** Title context, Abstract ("53 preregistered species–drug tasks"), §1 ("We therefore ran a preregistered benchmark"), §2.11, Conclusion.
- **Evidence:**
  - PREREGISTRATION.md: "Registered by Git commit (timestamp = proof) … tag pushes are blocked by the environment".
  - Commit timestamps are set by the author. No OSF, AsPredicted or Zenodo snapshot of the registration commit is cited.
  - The registration and the first test access were 84 s apart (05:00:32 and 05:01:56).
  - The registration and both amendments were written by the same autonomous agent that then ran the analyses, with no record of human approval at the time.
- **Why it matters:** Readers of a Frontiers paper take "preregistered" to mean a protocol fixed with a third party before the data were seen. Here, verifying that rests on trusting the repository history. The access log is internally consistent (I checked it is append-only across all 25 versions), but that does not establish the order of events independently.
- **Fix:**
  1. Either deposit the full git history (bundle) on Zenodo and cite the registration commit hash plus independent evidence of its time (for example GitHub push events), or reword to "protocol registered in a version-controlled repository before the first test-set run".
  2. State in §2.11 that the protocol and amendments were written by the AI agent, and say whether and when a human approved them.
- **New experiment:** No.

### R21-7 — MAJOR — The Generative-AI statement and back matter do not meet Frontiers policy and contradict each other
- **Location:** Back matter: Generative AI Statement, Author Contributions, Funding, Data Availability.
- **Evidence:**
  - The AI statement contains "[AUTHORS: insert exact model name and version]", an open end date "[date]", and an unfilled human-verification sentence. Frontiers requires the name, version, model and source of the tool, and an explicit statement of human responsibility.
  - The CRediT template assigns "conceptualization, methodology, software, formal analysis, writing – original draft" to a human author. The AI statement says the agent "selected the journal and topic, assembled and analysed the public datasets, wrote and ran the code …, drafted the text". If both stand, one of them is false.
  - The AI statement also omits that the agent:
    - wrote the preregistration and both amendments;
    - chose the post hoc analyses (D7) after seeing the results;
    - decided which analyses not to report (D5, D6).
  - Data Availability uses "[REPOSITORY URL]" and "[Zenodo DOI]", and Funding is a placeholder.
- **Why it matters:** Accurate attribution of intellectual contribution and human accountability are core integrity requirements under Frontiers and COPE. In its current state the package cannot be submitted, and a careless completion of the CRediT template would create a false authorship claim.
- **Fix:**
  1. Complete the model name, version and dates.
  2. Make CRediT consistent with the AI statement, crediting humans only for what they did.
  3. Extend the AI statement to cover protocol and amendment authorship, analysis-selection decisions and the simulated reviews.
  4. Add the human verification and responsibility sentence.
  5. Supply the actual repository URL and archive DOI before submission.
- **New experiment:** No.

### R21-8 — MODERATE — Registered RQ5 and the learning curve were dropped silently from the paper although 212 test accesses were spent and the results exist
- **Location:** §1 (lists RQ2a, RQ2b, RQ3, RQ4 and the amendment; RQ5 is never named); §2.11 ("212 for a preregistered learning curve"); §2.12 ("not repeated after the corrections"); results/learning_curve.csv; prereg §2 (RQ5) and §12.
- **Evidence:**
  - Prereg RQ5 asks whether conclusions hold "under reduced training data".
  - The v1 learning curve (results/learning_curve.csv, 2,862 rows) shows the AFT model's advantage over the CLSI 2026 classifier shrinking with more data: +0.045 at 25%, +0.031 at 50% and +0.018 at 100% of training submitters.
  - It also ran a non-registered comparator set: aft_hier instead of the "two strongest comparators" (D5, which is in the repository only).
  - The manuscript gives no result and no reason beyond "not repeated".
- **Why it matters:** This is selective reporting of a registered research question that consumed test-set accesses. The withheld result bears directly on when the censoring model might matter, which is the paper's question.
- **Fix:**
  1. Report the v1 learning curve in the Supplementary Material, clearly labelled as pre-correction and with the comparator deviation noted.
  2. Alternatively, re-run it under A2 as an additional, logged and labelled release evaluation.
  3. Name RQ5 in §1 and map each of its components (external set, cluster-disjoint subset, per-species, reduced data) to where it is reported.
- **New experiment:** Optional (re-run under A2 would be a new logged test access; reporting the existing v1 file needs none).

### R21-9 — MODERATE — A1 promised "All v1 results will be reported unchanged"; the paper shows only five v1 rows
- **Location:** Supplementary A1 ("All v1 results will be reported unchanged"); Table S3; §2.11.
- **Evidence:**
  - Table S3 gives five v1 vs v2 comparisons on bAcc.
  - Missing from it:
    - the v1 RQ3 results (A1 text: "RQ3 was supported only for EUCAST 2026 → CLSI 2026");
    - the v1 EA results;
    - the v1 decision-rule outcomes;
    - the v1 A1 secondary results on the main tasks;
    - the original A1 confirmation (R21-2).
  - The v1 statistics exist in results/statistics.json and results/statistics_A1.json.
- **Why it matters:** Under the registered decision rule, v1 met RQ2 (on the external set) and partly met RQ3. The corrections reversed both. Readers should see, in one place, every registered decision before and after correction.
- **Fix:** Extend Table S3 to all registered families (RQ2, RQ3, RQ4, A1-H1 and A1-H2, on locked and external sets) with v1 and v2 estimates, p-values and decision-rule outcomes. Clearly flag the v1 results that depended on the coding errors.
- **New experiment:** No.

### R21-10 — MODERATE — The rule and the hierarchical features may carry phenotype information about test isolates through AMRFinderPlus curation; this is unquantified
- **Location:** §2.1, §2.6, §2.7, §3.4–3.5, §4 Limitations ("The genotype is the AMRFinderPlus call, which is informed by phenotype"); data/LEAKAGE_AUDIT.md item 7.
- **Evidence:**
  - The AMRFinderPlus database and its subclass assignments, which drive both the corrected rule and the hierarchical subclass and "drug-relevant" features, were curated and validated against phenotyped surveillance isolates. Feldgarden et al. (2019, cited) used NARMS isolates.
  - Those isolates are probably among the deposited antibiograms that dominate the locked test: for example 3,937 Salmonella locked-test isolates.
  - Genotyping used several database versions (2025-12-03.1 to 2026-08-07.1) and two AMRFinderPlus versions (4.2.5 and 4.2.7), according to DATASETS.md. The Methods give only the catalogue version 2026-10-29.1 used for annotation.
  - The genotyping database post-dates many training isolates.
- **Why it matters:** "No learner beat the corrected rule" and "catalogue-hierarchical features improved every learner" may be inflated wherever the catalogue was tuned on the test isolates themselves. This is a label-leakage pathway that the submitter split cannot block.
- **Fix:**
  1. Cross-match BioSamples against the published AMRFinder/AMRFinderPlus validation sets and report rule and learner bAcc/VME with those isolates excluded, using stored predictions (no new test access).
  2. Report the genotyping software and database versions in §2.1, with their distribution across splits.
- **New experiment:** Yes (re-scoring of stored predictions on subsets; no model refit).

### R21-11 — MODERATE — Post hoc and test-informed results are promoted without labels, and the post hoc status of the AFT representation effect is misstated
- **Location:** Abstract ("all learners had higher pooled very-major-error rates than the rule"); §3.4 (per-task VME comparison); §4 paragraph 3 ("They are post hoc for three of the four learners").
- **Evidence:**
  - The PH2 VME family was defined after the A2 results (D7; posthoc_v2.py committed 22:24Z after statistics_v2 at 22:04Z). The abstract states the VME claim without the post hoc label it gives the feature claim.
  - On the locked test the hierarchical learners' per-task VME excess over the rule is not significant (Holm p = 0.17 for all three; posthoc_v2.json).
  - The Discussion says the representation gains are "post hoc for three of the four learners", implying the AFT gain on the main tasks is confirmatory. A1 registered the main-task comparisons only as "Secondary (labelled post hoc, test previously seen)", so all four are post hoc.
- **Fix:**
  1. Label the VME comparison as post hoc in the abstract, and state that the hierarchical learners' per-task VME excess is not significant on the locked test.
  2. Change the Discussion to "post hoc for all four learners on the main tasks".
- **New experiment:** No.

### R21-12 — MODERATE — Licences and the data/code release are incomplete
- **Location:** Data Availability; repository root (no LICENSE file); data/DATASETS.md (D3: AMR package GPL-2); manuscript/AUTHOR_VERIFICATION_CHECKLIST.md item D (still unchecked).
- **Evidence:**
  - The repository has no licence for code or derived data.
  - Breakpoints come from the GPL-2 AMR package. The terms of the CLSI breakpoints it contains are not discussed.
  - DATASETS.md asserts "NCBI places no restrictions on use", without citing the NCBI policy and without noting that submitters may hold rights.
  - The archive DOI and URL are placeholders.
- **Why it matters:** Frontiers requires data to be openly available with clear reuse terms. Without a licence the released code and data are legally not reusable, and GPL-2 obligations may apply to redistributed derived tables.
- **Fix:**
  1. Add an OSI licence for the code and a data licence (for example CC-BY 4.0) for derived tables, compatible with GPL-2 where AMR-package data are redistributed.
  2. Cite the NCBI data-use policy.
  3. State the CLSI and EUCAST breakpoint terms.
  4. Mint the Zenodo DOI.
- **New experiment:** No.

### R21-13 — MINOR — The exploratory censoring–gain analysis reports only the non-significant pair
- **Location:** §3.2 paragraph 3; Supplementary Figure S1; Table S7.
- **Evidence:** The text reports "ρ = 0.22, p = 0.12" for AFT vs regression and concludes "It did not". Table S7 also shows the hierarchical pair (aft_hier vs reg_exact_hier, main 53 tasks) with right-censoring ρ = 0.305, p = 0.026 (mechanism_censoring_v2.json).
- **Fix:** Report both pairs in the text, with the caveat about multiplicity.
- **New experiment:** No.

### R21-14 — MINOR — "Within one dilution of the breakpoint" is computed asymmetrically
- **Location:** §3.7 ("67% occurred within one dilution of the susceptible breakpoint"); scripts/extra_analyses.py part_errors.
- **Evidence:** The code uses `X.dist.between(0, 1)`, that is, steps 0 and +1 only. It excludes −1, so the figure is not "within one dilution" in the usual ±1 sense.
- **Fix:** Either recompute for ±1, or describe the window as "at the breakpoint or one dilution above".
- **New experiment:** No.

### R21-15 — MINOR — The breakpoint-drift highlights are selectively worded
- **Location:** §3.1 paragraph 2; Figure 2C.
- **Evidence:** The text says disagreement "reach[ed] 42% for K. pneumoniae and polymyxin B". audit_rq1.json shows higher values:
  - C. coli–ciprofloxacin 51.5% (n = 1,426), which meets the 200-record threshold but is not mentioned;
  - P. aeruginosa polymyxin B 100% and colistin 88%;
  - E. coli polymyxin B 76%.

  The last three fall below the 200-record threshold, which is stated only in the figure legend.
- **Fix:** State the ≥200-record threshold in the text and report the top pairs, including C. coli.
- **New experiment:** No.

### R21-16 — MINOR — Registered metric (Brier score) and registered ablation (genes only) are not reported in the text
- **Location:** §2.9 and §3; Table 4; prereg §5 and §8.
- **Evidence:**
  - Brier is computed (raw_results_v2.csv) but appears nowhere, and no deviation covers it. AFT vs exactified AFT: −0.0125, Wilcoxon p = 0.009; AFT vs rule: −0.019, p = 0.024 (my computation from task_level_v2.csv).
  - The registered `abl_aft_genes_only` ablation appears only in Table 4. There it is significant (+0.045, Holm p = 0.017) but undiscussed, although it shows point mutations matter.
- **Fix:** Report Brier with ECE, or declare its omission, and give one sentence on the genes-only ablation.
- **New experiment:** No.

### R21-17 — MINOR — The abstract's non-inferiority claim for "each edition" goes beyond the registered test
- **Location:** Abstract ("non-inferior to classifiers retrained for each edition"); §3.6; Figure 5 ("descriptive").
- **Evidence:** The only registered non-inferiority test is AFT vs the CLSI 2026 classifier on all 53 tasks. The retrained-classifier comparisons in RQ3ref are descriptive (−0.004, species CI [−0.016, +0.009] for EUCAST). The figure legend calls them descriptive, but the abstract states non-inferiority as a finding.
- **Fix:** Say "descriptively comparable to", or report a declared non-preregistered non-inferiority analysis.
- **New experiment:** No.

### R21-18 — MINOR — Small inaccuracies in the access accounting and freeze times
- **Location:** §2.11; test_access_log.csv; git history.
- **Evidence:**
  1. The 657 first-run accesses include 4 duplicate log entries (D1), but §2.11 presents 657 as accesses.
  2. A2 seed outputs carry seven commit hashes (including e195fe53b, 4 seeds), whereas the text says "six".
  3. The access-logging logic in run_all.py was changed during the v1 run (between 1aa110ac0 and 9d24ba097: logging moved from per invocation to the first undone seed). This is not disclosed.
  4. Analysis scripts were committed after the corresponding release runs had started: statistics_A1.py at 09:26:20 vs the first A1 access at 09:25:34; statistics_v2.py at 16:19:17 vs the first A2 access at 16:18:47.
  5. The dates on D5–D8 do not match their commit times (R21-3).
- **Fix:** Correct the counts and add one sentence on these points to §2.11 and the deviation table.
- **New experiment:** No.

### R21-19 — MINOR — Citation spot-check: all exist; minor metadata and characterisation points
- **Location:** References; §1 paragraph 3; §4 paragraph 2.
- **Evidence:**
  - 19 of 19 DOIs resolve on live Crossref with matching metadata, and Zenodo 10.5281/zenodo.23279195 resolves.
  - Tamma et al. is given as "(2022) … Clinical Infectious Diseases 77, 1585-1590". It was published online in 2022, but volume 77 is the 2023 issue.
  - Holt et al. (2026) has no volume or article number.
  - The Shuaibu deposit describes leave-one-study-out validation in addition to random K-fold. The manuscript describes it only as scoring "within one species", which understates prior evaluation on held-out studies relevant to the claim that cross-laboratory transfer "has not been tested". The deposit also supports a manuscript ("Treating '>64' as 64 …") that should be cited if it is available.
  - The similarity report flags one 8-gram, a standard organisation name, which is not a concern.
  - verification.csv checks existence and metadata only, not whether each source supports its sentence. The AI statement's "every reference was checked" should say that.
- **Fix:**
  1. Fix the metadata for Tamma and Holt.
  2. Describe Shuaibu's leave-one-study-out design and narrow the novelty sentence.
  3. Clarify in the AI statement what "checked" covered.
- **New experiment:** No.

### R21-20 — MINOR — The external BioProject-overlap figure depends on the source
- **Location:** §2.5 and §4 ("1.8% of external isolates").
- **Evidence:** collect_values.py computes 1.76% from Pathogen Detection bioproject_acc on the v1 split file. Using the BioSample-derived bioproject in mic_long_v2 gives 1.95%.
- **Fix:** State the source, or use the frozen v2 data.
- **New experiment:** No.

## Why there is no FATAL finding

I looked specifically for the following:

- unlogged test evaluations (none: all 2,412 release units in the run directories are in the log, and the log was never truncated);
- amendments committed after the runs they govern (none: A1 and A2 precede their first accesses);
- non-registered seeds (none);
- numbers that do not reproduce (none of the roughly 60 I checked);
- fabricated references (none).

The problems I found (R21-1, R21-2, R21-3, R21-5) are failures of disclosure and framing. Each is at least partly disclosed: in the Supplementary protocol (the A1 diagnosis text), in §2.11 ("not an untouched confirmation", "post hoc"), or in the AI statement ("simulated peer-review rounds"). The direction of the corrections also argues against motivated manipulation: they weakened the AFT model's advantage and strengthened the rule comparator. If the authors do not fix R21-1, R21-2, R21-3 and R21-5, an editor could reasonably reclassify them as integrity breaches.

There are five MAJOR and seven MODERATE issues, so no explanation for a shortfall is needed.

## Scores (1–10)

| Criterion | Score | Comment |
|---|---|---|
| Novelty | 5 | A multi-laboratory test of the censored-likelihood claim and the EA-definition result are useful. The feature result is test-informed and unconfirmed. |
| Rigour | 4 | Good logging and corrections, but every reported test result comes from data seen before; the only untouched confirmation is unreported; the main positive finding was designed with test information. |
| Statistics | 5 | Appropriate paired tests, Holm, species-cluster CIs and LOSO, but the registered estimand was switched and some post hoc results lack labels. |
| Reproducibility | 7 | Numbers reproduce from committed files; seeds and environment are consistent; one test-informed analysis has no script; no licence; placeholders. |
| Clarity | 6 | Clearly written, but the access history and confirmatory status are hard to follow, and "independent review" misleads. |
| Journal fit | 7 | Fits Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy), though it reads as a methods/benchmark paper. |

## Recommendation

**Major revision.** The integrity record is unusually well documented and I found no fabrication or hidden test access. The confirmatory framing, however, must be corrected before publication:

- disclose the test-informed origin of the representation (R21-1);
- report the untouched A1 confirmation (R21-2);
- ship the complete deviation list (R21-3);
- describe the AI-simulated reviews accurately (R21-5);
- complete the AI statement and authorship back matter consistently with Frontiers policy (R21-7).

The feature-representation claim should be removed from the abstract and the recommendations, or clearly demoted.
