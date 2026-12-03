# Response to Reviewer R18

Manuscript version answered: v3 (amendment A3 controlled experiments and re-scoring; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are copied from the current rendered manuscript, tables/ or results/ files (mainly results/a3/statistics_a3.json and results/A3_DECISION.md). Tables and figures were renumbered in v3: the v2 comparator table is now Table 5, portability Table 6, hierarchical Table 7, the A3 results Table 4, and the post hoc families Supplementary Table S6.

Important correction found while preparing this response: scripts/a3_statistics.py (E2 block, line ~87, `share_size = 1 - s.a.mean() / s.b.mean()`) reports as "share of the discard penalty explained by size" the quantity 1 − (all − size-matched)/(all − exact-only). Amendment A3 registered the share as (all − size-matched)/(all − exact-only). The size-matched subsample has the same number of records as the exact-only set, so all − size-matched (+0.055) is the effect of size and size-matched − exact-only (+0.154) is the effect of the censored labels at fixed size. Size therefore explains about 26% of the penalty, not 74%, and the v3 statements that sample size explains most of the discard loss are inverted. Claims that rest on that figure are marked open below until the script, Table 4, the Abstract, Sec 2.12, 3.2, 4 and 5 are corrected.

Claimed status (for the independent verifier; the authors do not close issues): fixed 4, limitation 1, open 10.

## R18-1 (MAJOR)

> Binary/logistic baselines are unweighted and scored at an untuned 0.5 threshold under class imbalance. With a training-prevalence threshold (no test information), AFT minus the CLSI 2026 classifier goes from +0.015 to -0.017 (cluster CI -0.031 to -0.003, so non-inferiority fails), the win over the deposited-label classifier disappears (+0.001), and the hierarchical binary classifier beats the rule by +0.028 (34/15).

**Response:** Partly addressed. Amendment A3 (E4) re-scored every probabilistic method at the training-set non-susceptible prevalence, and Sec 2.8 now discloses the operating point: "Binary classifiers were unweighted and, like all probabilistic methods, scored at a threshold of 0.5 in the registered analysis; a training-prevalence threshold was added by amendment A3 (Section 2.12)." Sec 3.5 reports the hierarchical classifier result the reviewer found: "the hierarchical binary classifier exceeded the rule in bAcc by +0.028 (CI +0.006 to +0.056) with fewer major errors, on the locked test only (external set +0.030, inconclusive)". Still open: (i) in our re-scoring, AFT minus the CLSI 2026 classifier at the prevalence threshold is −0.032 (species-cluster CI −0.085 to +0.001; results/a3/statistics_a3.json, rescore.locked_test.E4_bacc_tprev). Its lower bound is below the −0.02 margin, so non-inferiority is not shown at this threshold. Sec 3.5 still states "The AFT model was non-inferior to the CLSI 2026 classifier" without saying that this holds only at 0.5. (ii) The deposited-label classifier was not included in the E4 contrasts. Sec 3.5 still reports the AFT win over it (+0.020, Holm p = 0.023), although its species-cluster CI (−0.005 to +0.050, Table 5) includes zero. (iii) Class-weighted classifiers were not trained.

*Where:* Sec 2.8; Sec 3.5 para 1–2; Table 4 (E4 rows). *Evidence:* results/a3/statistics_a3.json (rescore E4_bacc_tprev); results/A3_DECISION.md (E4); tables/Table5_comparators.md. *Claimed status:* open.

## R18-2 (MAJOR)

> The VME claim against the rule compares different operating points (rule ME 0.064 vs learners about 0.02). At a prevalence threshold the hierarchical binary classifier has VME 0.040 vs 0.036 at half the ME. The rule's drug keys and intrinsic exclusions were edited after test exposure. Report VME at matched ME and freeze the rule from an external source.

**Response:** The VME claim was qualified. The Abstract no longer contains a rule-versus-learner VME statement. Sec 3.5: "these profiles depend on the operating point … With every probabilistic method re-thresholded at the training-set prevalence of non-susceptibility (Table 4), the per-task VME differences between learners and the rule were all inconclusive (AFT +0.035, CI −0.014 to +0.064)". We did not run the registered VME at matched ME, and v3 says so: "The registered comparison of VME at the threshold matching the rule's training major-error rate could not be run because training out-of-fold predictions were not stored (Deviation D11)." We did not freeze the rule from an external source. Sec 2.7 states that the rule is "our own mapping of catalogue subclasses to drugs" that was changed "after review of the first analysis". Sec 4 states that the corrections came after test exposure: "Both test sets were evaluated before the corrected analysis … the corrected analysis is not a fresh confirmation."

*Where:* Abstract; Sec 2.7; Sec 3.5 para 2; Sec 4 limitations; PREREGISTRATION.md D11. *Evidence:* results/a3/statistics_a3.json (E4_vme_std_tprev); results/A3_DECISION.md (E4). *Claimed status:* limitation.

## R18-3 (MAJOR)

> The discard-censored arm (-0.187, the lead abstract result) confounds data quantity with label shift: median 23% of records are exact, 10 tasks have fewer than 10 minority-class exact records, and prevalence among exact records differs by a median of 0.16. Add a subsample-to-n_exact control and a prior-corrected exact-only control.

**Response:** Both controls were run (amendment A3, E2, training-set CV, 52 tasks), and a controlled version was added (E1). Results in results/a3/statistics_a3.json (E2): all − exact-only +0.209 (CI 0.147 to 0.253); all − size-matched subsample +0.055 (0.026 to 0.076); size-matched − exact-only +0.154 (0.106 to 0.199); size- and class-ratio-matched − exact-only +0.098 (0.030 to 0.131). v3 interprets these incorrectly. The Abstract says "in a size-matched control, sample size explained 74% of this loss and the censored labels themselves 0.055", and Sec 3.2 says "size accounted for 74% (64%–86%) of the penalty". The size-matched subsample has the size of the exact-only set, so the 0.055 gap to all records is the effect of size, and the 0.154 gap to exact-only records is the effect of including censored labels at fixed size. scripts/a3_statistics.py (line ~87) computes 1 − (all − size-matched)/(all − exact-only) instead of the registered (all − size-matched)/(all − exact-only). The correct share explained by size is about 26% (1 − 0.737; the stored bootstrap interval 0.64–0.86 for the complement corresponds to about 0.14–0.36, to be recomputed). The substantive answer to the reviewer is therefore stronger than v3 says: at matched size, and even at matched class ratio, censored records still carry most of the effect. The class-ratio-matched control is reported correctly in Sec 3.2. Open until the script, Table 4, the Abstract, Sec 1 (contributions), 2.12, 3.2, 4 para 1 and the Conclusion ("mostly through the loss of training records") are corrected.

*Where:* Abstract; Sec 2.12 (E2 formula); Sec 3.2 para 2; Sec 4 para 1; Sec 5; Table 4 (E2 rows); Figure 3B. *Evidence:* results/a3/statistics_a3.json (E2); scripts/a3_statistics.py (E2 block); experiments/PREREGISTRATION.md (A3, E2 definition). *Claimed status:* open.

## R18-4 (MAJOR)

> The exact-EA penalty depends on the fixed, bAcc-selected AFT scale sigma, which is never estimated. Training-CV exact EA is 0.65 at sigma 0.5 and 0.48 at 1.5; about 40% of the gap vs regression is a tuning artefact. AFT exact EA on the test set (0.613) is below the majority predictor (0.649). Predicted medians of 0 (log divide-by-zero) occur. Estimate or tune sigma by interval NLL and report EA vs sigma.

**Response:** E5 (training-set CV, 53 tasks) evaluated σ ∈ {0.25, 0.5, 1, 1.5, 2} and σ chosen by validation interval NLL. Sec 3.3: "Part of the exact-MIC loss comes from the scale σ, which the registered protocol tuned on bAcc. Exact EA fell from 0.62 at σ = 0.5 to 0.41 at σ = 2 in cross-validation while bAcc changed less (from 0.84 to 0.80), and choosing σ by validation likelihood … selected σ = 2 in 24 of 53 tasks and changed exact EA by a further −0.101 (CI −0.177 to −0.057) and bAcc by −0.032 relative to the bAcc-tuned scale (Table 4)." The comparison with the majority predictor is reported (E3, Sec 3.3): "AFT −0.048, CI −0.231 to +0.194" on the locked test and "−0.158, CI −0.328 to −0.020" on the external set. The zero-median point is not addressed (see R18-14).

*Where:* Sec 3.3 para 3–4; Table 4 (E5, E3 rows); Sec 4 para 2. *Evidence:* results/a3/statistics_a3.json (E5, rescore E3_ea_exact); results/a3/e5_task_level.csv. *Claimed status:* fixed.

## R18-5 (MAJOR)

> Variation from the 12-configuration random draw (within-task inner-CV range 0.077; best minus median 0.02-0.03) is as large as the reported effects. Paired methods get different configuration draws (on shared configurations AFT vs exactified AFT is +0.011, p=0.33, vs +0.028 at the selected configuration). The AFT space is 6x larger with the same budget, and tuning variance is excluded from the CIs. Repeat tuning with at least 5 sampling seeds or shared grids.

**Response:** Not addressed. Tuning was not repeated with several sampling seeds or on shared grids, and the CIs still exclude tuning variance. Sec 2.8 still describes one draw of 12 configurations per method, seeded "deterministically from the method and task names". We note that the AFT-versus-collapse contrast that this issue mainly concerns is no longer reported as a difference in v3 (Sec 3.3: "Neither a difference nor equivalence within ±0.02 was shown"). Doing this would need a repeated training-set tuning run with ≥5 sampling seeds (or a shared grid) for each method pair, and the tuning-seed spread added to the reported intervals.

*Where:* Sec 2.8. *Evidence:* src/bpdrift/experiment.py (sample_configs, tune). *Claimed status:* open.

## R18-6 (MODERATE)

> Linear/logistic budget misreported: 12 draws with replacement from 5 penalties (mean 4.6 distinct, minimum 2) despite 'five values, all evaluated'. Penalty not scaled by n and features not standardised. Evaluate a full, wider grid and rerun.

**Response:** Not fixed. Sec 2.8 now says "12 random hyperparameter configurations (five penalty values for linear interval regression)". This still does not say that the 12 draws are made with replacement from five values, so not all five are evaluated in every task (src/bpdrift/experiment.py sample_configs uses rng.choice per draw). The penalty is still not scaled by n, features are not standardised, and no wider grid was run.

*Where:* Sec 2.8; Supplementary Table S1. *Evidence:* src/bpdrift/experiment.py (sample_configs); tables/TableS1_search_spaces.md. *Claimed status:* open.

## R18-7 (MODERATE)

> The multiclass comparator uses signed, panel-specific classes (median 13 classes vs 9 harmonised steps; 5 classes with fewer than 10 records) and no ordinal structure. It is the only significant RQ4 learner win. Add harmonised-step multiclass and ordinal models.

**Response:** Not addressed. No harmonised-step multiclass or ordinal model was added. Sec 2.7 describes the comparator accurately ("gradient-boosted multiclass classification over observed readings including their signs"), and Sec 3.5 still reports the AFT win over it (+0.027, Holm p = 0.017; species-cluster CI +0.003 to +0.067, Table 5) without saying that the class structure may handicap it.

*Where:* Sec 2.7; Sec 3.5; Table 5. *Evidence:* src/bpdrift/models.py (MultiClass); tables/Table5_comparators.md. *Claimed status:* open.

## R18-8 (MODERATE)

> 'Features matter more than loss/learner' is never tested as a contrast. The effects lie within tuning noise, the threshold choice alone moves bAcc by +0.032, the hierarchical gain confounds levels with vocabulary threshold and count encoding, and only AMRFinderPlus encodings are compared. Test the paired contrast and add ablations.

**Response:** The claim was withdrawn rather than tested. v3 no longer says that features matter more than the loss or learner. The Discussion says: "Hierarchical features … were designed after inspecting test-set errors, their species-cluster intervals include zero, and the registered confirmation on fresh tasks failed both in its untouched and in its corrected evaluation. We therefore do not recommend them as a default on this evidence." The point about operating points is now in the text (Sec 4: "The operating point mattered as much as the learner"). Not done: the paired features-versus-learner contrast, ablations that separate hierarchy levels from vocabulary threshold and count encoding, and non-AMRFinderPlus encodings. The Sec 3.7 heading ("Catalogue-hierarchical features helped every learner") is stronger than its species-cluster intervals.

*Where:* Abstract (claim removed); Sec 3.7; Sec 4 para 4–5. *Evidence:* manuscript/rendered/manuscript.md; tables/TableS6_posthoc.md. *Claimed status:* fixed.

## R18-9 (MODERATE)

> Abstract and Results report task-level Wilcoxon/Holm significance while the species-cluster CIs include zero (interval EA +0.030 [-0.004,+0.057]; hierarchical gains; deposited-label classifier). Use cluster-aware inference as primary.

**Response:** Largely done, but not consistently. Sec 2.10: "the primary inference, fixed by amendment A3, is the mean paired difference with a 95% confidence interval from a two-stage bootstrap that resamples species and then tasks within species … A difference is called supported only when this interval excludes zero". The Abstract contains no p-values. Sec 3.3 no longer reads the interval-EA result as support ("given the cluster interval that includes zero … we do not read it as support"). Sec 3.7 notes that the hierarchical CIs include zero. Still inconsistent with the rule: Sec 3.5 says the AFT model "was better than … the classifier trained on deposited labels (+0.020, Holm p = 0.023)", although its species-cluster CI is −0.005 to +0.050 (Table 5). The Sec 3.7 heading says hierarchical features "helped every learner". Open until these two statements follow the primary inference.

*Where:* Sec 2.10; Abstract; Sec 3.3; Sec 3.5 para 1; Sec 3.7. *Evidence:* tables/Table5_comparators.md; tables/TableS6_posthoc.md; scripts/a3_statistics.py. *Claimed status:* open.

## R18-10 (MODERATE)

> RQ3 portability: stale classifiers are scored at 0.5, and CLSI-to-EUCAST scenarios mix a change of positive class (NS to R) with breakpoint changes. Indeterminate records differ by edition. Rerun with prior-aware thresholds, separate the scenario types and add a positive control.

**Response:** Amendment A3 E6 re-tuned the stale classifiers on their own edition and scored all RQ3 comparisons at 0.5 and at the training-prevalence threshold. Sec 3.6: "When they were tuned on their own training edition instead (Table 4), the AFT model beat the CLSI 2020 classifier by +0.042 (CI +0.012 to +0.070) on the locked test, but this rests on 11 tasks in 4 species and was not confirmed on the external set (+0.036, CI −0.005 to +0.086); the EUCAST comparisons were inconclusive at both thresholds." In results/a3/statistics_a3.json the positive-class change is a separate scenario ("CLSI 2026 -> EUCAST 2026 (positive class changes NS -> R)": +0.022, CI −0.002 to +0.050 at 0.5; −0.025, CI −0.158 to +0.033 at the prevalence threshold). Not done: the manuscript text does not single out the positive-class scenario, no positive control was added, and edition-dependent indeterminate records are not analysed.

*Where:* Sec 3.6; Table 4 (E6 rows); Table 6. *Evidence:* results/a3/statistics_a3.json (rescore E6_RQ3_t05, E6_RQ3_tprev); results/A3_DECISION.md (E6). *Claimed status:* fixed.

## R18-11 (MINOR)

> The RQ2 decision rule lets interval-aware EA (metric-dependent and sigma-dependent) declare RQ2 supported. Report RQ2 as not supported on the primary endpoint.

**Response:** Sec 3.3 reports the primary endpoint as not showing a difference ("Neither a difference nor equivalence within ±0.02 was shown (90% CI +0.001 to +0.039)"). It reports the decision-rule outcome openly and declines to read it as support: "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met; given the cluster interval that includes zero and the opposite result on exact MICs, we do not read it as support for the censored likelihood." The σ-dependence of EA is shown by E5 (Sec 3.3).

*Where:* Sec 3.3 para 1 and 4. *Evidence:* tables/Table3_censoring.md; results/a3/statistics_a3.json (E5). *Claimed status:* fixed.

## R18-12 (MINOR)

> ECE is not comparable across methods: AFT uses a fixed sigma hyperparameter, regression uses the in-sample residual SD, classifiers use native probabilities. Recalibrate on inner CV or drop ECE.

**Response:** Not addressed. Table 2 still reports ECE_median for all methods, including the deterministic rule and methods with different sources of predictive spread. No inner-CV recalibration was done. E5 shows that AFT ECE varies with σ (0.099 at σ = 0.5 to 0.137 at σ = 2, results/a3/statistics_a3.json E5.by_scale), which supports the reviewer's point.

*Where:* Table 2. *Evidence:* tables/Table2_methods.md; results/a3/statistics_a3.json (E5). *Claimed status:* open.

## R18-13 (MINOR)

> Search spaces lack scale_pos_weight, early stopping and max_delta_step. There is no allele-level logistic and no random-forest/LightGBM baseline.

**Response:** Not addressed. Search spaces are unchanged (Supplementary Table S1). Logistic regression exists only with hierarchical features, and no random-forest or LightGBM baseline was added. v3 does not state this as a limitation.

*Where:* Supplementary Table S1; Sec 2.7. *Evidence:* tables/TableS1_search_spaces.md; src/bpdrift/experiment.py (METHODS). *Claimed status:* open.

## R18-14 (MINOR)

> The AFT returns predicted medians of 0 (log divide-by-zero), with steps at the 2^-12 floor in 7 tasks (up to 4% of records) in training CV. Unreported. Clip, count and run a sensitivity analysis.

**Response:** Not addressed. src/bpdrift/models.py AFTBoost.predict still computes `np.log(self.m.predict(...))` without clipping. The manuscript does not report how often this happens, and no sensitivity analysis was run.

*Where:* not in manuscript. *Evidence:* src/bpdrift/models.py (AFTBoost.predict). *Claimed status:* open.

## R18-15 (MINOR)

> Back matter has placeholders (repository URL, Zenodo DOI, contributions, funding, AI model/version and verification).

**Response:** Not addressed. These are human-author items. manuscript/build/matter.json still contains "[REPOSITORY URL]", "[Zenodo DOI]", CRediT and funding templates, "[AUTHORS: insert exact model name and version]", and the statement "Until this sentence is completed by the authors, no human verification has taken place." manuscript/AUTHOR_VERIFICATION_CHECKLIST.md lists them.

*Where:* Back matter (Data Availability, Author Contributions, Funding, Generative AI Statement). *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open.
