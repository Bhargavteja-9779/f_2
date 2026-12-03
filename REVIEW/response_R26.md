# Response to Reviewer R26 (competing researcher)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The review was written against v3. Relevant changes: Deviation D12 (6805d85e2); amendment A4 registered before any run (309acd1a0). It covers S1 known-truth E9 simulation (f5c3ff672), S2 E1 by limit position (f5c3ff672), S3 submitter-matched E2 control, S4 common-configuration comparison and S6 rule-coding sensitivity (85d119702), S7 re-scoring (cc26a10d3), and S8 corrected multiclass release (code fix 309acd1a0, release and text 636f52d23). Manuscript v4: c73f17ea1, d323d4bf2.

The reviewer's control scripts (REVIEW/r26_controls/) were very useful. A4 adopts and extends four of them: the paired configuration, the limit-position strata, the submitter-matched control and the E9 known-truth simulation. Several comparator and metric points remain open.

Claimed status (for the independent verifier): fixed 7, limitation 0, open 11.

## R26-1 (FATAL)

> The E2 share explained by size is the complement of the registered formula: size explains 26%, not 74%; the Abstract/3.2/Discussion/Conclusion invert the mechanism and mix train-CV and test bases.

**Response:** Corrected as Deviation D12. scripts/a3_statistics.py now computes the registered ratio (L81–90), and results/a3/statistics_a3.json gives 0.263 [0.141, 0.360]. The Abstract, Sec 2.12, Sec 3.2, Discussion, Conclusion and Figure 3B now state that size explains 26%. The Abstract names the training-CV basis. Whether "this loss" should still refer to the test-set loss is tracked under R24-13.

*Where:* Abstract; Sec 2.12; Sec 3.2; Sec 4; Sec 5; Figure 3B. *Evidence:* experiments/PREREGISTRATION.md (D12); results/a3/statistics_a3.json (E2). *Commit:* 6805d85e2, bb9cb091a. *Claimed status:* fixed.

## R26-2 (MAJOR)

> The non-size part of the discard penalty (0.154) is confounded with submitter/panel composition; a submitter-stratified size-matched control is needed.

**Response:** Done as A4/S3, following the reviewer's design. Subsamples match the exact-only set in size and per-submitter record counts. Submitter composition explained none of the penalty (−0.001, CI −0.011 to +0.011, equivalent). Within-submitter selection cost 0.155 (CI 0.109 to 0.197), and 0.094 remained after matching per-submitter S/NS counts (Sec 3.2; Figure 3B).

*Where:* Sec 2.12; Sec 3.2; Sec 4 para 1; Figure 3B. *Evidence:* results/a4/statistics_a4.json (S3); results/a4/e2s/. *Commit:* 85d119702, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R26-3 (MAJOR)

> The E1 bAcc gain occurs only when the synthetic limit falls on the wrong side of the breakpoint (+0.172 vs +0.001); the collapse comparator mislabels; the dose-response reflects the breakpoint-crossing share, not censoring heaviness.

**Response:** Confirmed by A4/S2: +0.143 (CI +0.065 to +0.243) in indeterminate folds, −0.001 (equivalent) otherwise. Sec 3.3 explains the mislabelling: "The collapse maps '> x' to 2x; when 2x does not exceed the breakpoint, it turns a possibly resistant isolate into a susceptible training label". The Abstract, Discussion para 2, the recommendations and Figure 3A (strata triangles) were changed accordingly.

*Where:* Abstract; Sec 3.3; Sec 4 paras 2 and 7; Figure 3A. *Evidence:* results/a4/statistics_a4.json (S2). *Commit:* f5c3ff672, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R26-4 (MAJOR)

> The interval-vs-collapse ablation is unpaired (0/69 shared configurations); with a common configuration the CV difference is +0.028 (AFT config) vs +0.001 (collapse config).

**Response:** Done as A4/S4 with both common configurations. The results match the reviewer's: +0.028 (CI +0.006 to +0.049; species-level p 0.062) with the AFT configuration, and +0.001 (equivalent) with the configuration tuned for collapsed values. Exact EA was lower with the likelihood under either configuration (−0.154, −0.182). Sec 3.3 reports this, together with the correlation with the share of indeterminate records (ρ = 0.41). The registered test-set comparison (Table 3, Figure 4) is still the unpaired one, and is reported as registered.

*Where:* Sec 2.12; Sec 3.3 para 2. *Evidence:* results/a4/statistics_a4.json (S4); results/a4/pair/; scripts/a4_traincv.py. *Commit:* 85d119702, d323d4bf2. *Claimed status:* fixed.

## R26-5 (MAJOR)

> E9 shrinkage is driven by unpenalised Gaussian extrapolations; in a known-truth synthetic check the interval estimate is less biased but has no lower MAE, and the gap is 0.6–0.7 dilutions, not 3.6.

**Response:** We ran a registered known-truth simulation (A4/S1) on the real designs and panel limits of all E9 tasks (221 families, 20 replicates). It differs from the reviewer's check. Here the interval likelihood had both lower bias (+0.01 vs −1.69) and lower MAE (0.32 vs 1.70) than the collapse. The collapse-minus-interval gap was −1.95 where at least half the carriers were right-censored. A ridge penalty added bias (−0.63) without reducing MAE. We agree with the reviewer's main point: the real-data −3.6 overstates the bias. The text therefore now takes the magnitude from the simulation ("about two dilutions"). It reports real-data ridge fits (−1.41) and medians, and treats interval estimates above the panel as lower bounds. Our simulation draws residuals from the same Gaussian model the interval likelihood assumes. A misspecified generating model, which may be what drives the reviewer's smaller MAE gap, was not tested.

*Where:* Abstract; Sec 3.4; Sec 4 para 3; Sec 5; Figure 3C. *Evidence:* results/a4/statistics_a4.json (S1, S1b); scripts/a4_e9_sim.py; REVIEW/r26_controls/. *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* fixed.

## R26-6 (MAJOR)

> The rule comparator coding is test-informed and worth ±0.04 bAcc; the RQ4 conclusion flips with coding.

**Response:** A4/S6 recomputed the rule on training data under each coding: 0.874 (corrected), 0.838 (intrinsic genes counted), 0.829 (no point mutations). The AFT model's cross-validated advantage over the rule was inconclusive under every coding (−0.025, +0.011, +0.020) (Sec 3.5). Sec 2.11 now labels the corrected rule a "test-informed comparator", and Sec 3.5 states that "The rule's advantage depends on how it is coded, and the coding was revised after the first test results". The Discussion limitation sentence that the corrections "reduced rather than created" advantages is still in place; it is tracked as open under R29-6.

*Where:* Sec 2.11; Sec 3.5 para 1. *Evidence:* results/a4/statistics_a4.json (S6); results/a4/rule_sens_train.csv; scripts/a4_rule_sens.py. *Commit:* 42510eea4, 85d119702, c73f17ea1. *Claimed status:* fixed.

## R26-7 (MAJOR)

> RQ3/E6: the AFT re-read model is tuned on target-edition (CLSI 2026) bAcc while the edition-tuned stale classifier is not; the only supported RQ3 contrast (+0.042, 4 species) is biased toward AFT.

**Response:** Not addressed. The AFT model was not re-tuned on the source edition. Sec 3.6 notes that the +0.042 "rests on 11 tasks in 4 species and was not confirmed on the external set", and that RQ3 is not supported as a general claim. It does not mention the tuning asymmetry.

*Where:* Sec 3.6; Table 4 (E6). *Evidence:* tables/Table4_amendment_A3.md. *Claimed status:* open.

## R26-8 (MODERATE)

> The AFT's RQ4 wins are against weakly coded comparators: the multiclass model has an EUCAST p_ns bug (uses S not R), deposited labels mix editions; the multiclass win is driven by one species.

**Response:** Partly addressed. The EUCAST bug was fixed in MultiClass.p_ns (src/bpdrift/models.py, 309acd1a0), and the model was refitted with its stored configuration and re-evaluated on both test sets (A4/S8; 53 logged units; results/a4/s8_multiclass.json). Under EUCAST 2026 its locked-test bAcc rose from 0.782 to 0.861. The AFT model's EUCAST advantage fell from +0.090 to +0.012 (locked) and from +0.074 to +0.006 (external, equivalent). CLSI results were unchanged. Sec 3.5 reports this. Not addressed: the CLSI 2026 AFT-minus-multiclass win (+0.027) is still presented in Sec 3.5 without noting that one species drives it (S. aureus species mean +0.24; others ≤ +0.03). The deposited-label comparator was not changed.

*Where:* Sec 3.5; Table 5; src/bpdrift/models.py. *Evidence:* results/a4/s8_multiclass.json; results/test_access_log.csv ("A4 multiclass EUCAST fix"). *Commit:* 309acd1a0, 636f52d23. *Claimed status:* open.

## R26-9 (MODERATE)

> The species-cluster bootstrap with 4–7 clusters is anti-conservative; the E4 hierarchical classifier–rule, E4 aft_hier–binary_hier and E3 external −0.158 contrasts are not supported by species-level t.

**Response:** Partly addressed. Species-level t and sign-flip inference (A4/S5) was added only for the Abstract and Conclusion contrasts. The three contrasts the reviewer names are still reported in Sec 3.3 and 3.5 on the cluster bootstrap alone.

*Where:* Sec 2.10; Sec 3.3; Sec 3.5; Table 4. *Evidence:* results/a4/statistics_a4.json (S5). *Claimed status:* open.

## R26-10 (MODERATE)

> The exact-EA metric and the constant baseline are both conditioned on on-scale exact records; a censoring-consistent EA and an interval-censored mode baseline are needed.

**Response:** Not addressed beyond disclosure. Sec 2.9 states that exact EA "describes MIC prediction where the panel resolved the MIC, not for all isolates". No censoring-consistent EA or interval-censored mode baseline was added.

*Where:* Sec 2.9; Sec 3.3. *Evidence:* src/bpdrift/models.py (MajorityStep unchanged). *Claimed status:* open.

## R26-11 (MODERATE)

> E1 nominal censoring fractions mislabel the realised ones (both 40% = 59%); right censoring is supported at 25% only; all nine EA means are negative, not eight.

**Response:** Partly addressed. The "eight of nine" statement was removed. Sec 3.3 gives realised shares for two scenarios (22% at nominal right 25%, 58% at nominal two-sided 40%) and reports right censoring at 25% only. The Figure 3 legend still says "at 10%, 25% or 40% of records", and Table 4 uses nominal labels.

*Where:* Sec 3.3; Figure 3A legend; Table 4. *Evidence:* results/a4/statistics_a4.json (S2 realised_frac). *Claimed status:* open.

## R26-12 (MODERATE)

> The E5 NLL-selected scale includes values outside the registered tuning space (sigma = 2 in 24/53), with other hyperparameters fixed at bAcc-tuned values.

**Response:** Not addressed; see R24-9. Sec 3.3 reports σ = 2 in 24 of 53 tasks without noting that it lies outside the registered space or at the grid edge.

*Where:* Sec 3.3 para 3; Table 4 (E5); Table S1. *Evidence:* results/a3/statistics_a3.json (E5). *Claimed status:* open.

## R26-13 (MODERATE)

> The E4 operating-point comparison re-thresholds the learners but not the binary rule, and stacks two test-informed choices.

**Response:** Not addressed. Sec 3.5 still compares re-thresholded learners with the unchanged rule.

*Where:* Sec 3.5; Discussion para 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R26-14 (MODERATE)

> Generative AI statement: no human verification has taken place.

**Response:** Unchanged. The statement still ends "Until this sentence is completed by the authors, no human verification has taken place." This needs the human authors.

*Where:* Generative AI statement. *Evidence:* manuscript/build/matter.json. *Claimed status:* open (human authors required).

## R26-15 (MINOR)

> Linear interval regression did not evaluate all five penalties (all 5 in only 46/69 tasks), contrary to the Methods/registration.

**Response:** Not addressed. Sec 2.8 still says "five penalty values for linear interval regression".

*Where:* Sec 2.8. *Evidence:* src/bpdrift/experiment.py. *Claimed status:* open.

## R26-16 (MINOR)

> RegExact probabilities use the in-sample residual SD (over-confident), affecting ECE and E4 for this comparator.

**Response:** Not addressed; RegExact is unchanged in src/bpdrift/models.py.

*Where:* src/bpdrift/models.py; Table 2. *Evidence:* src/bpdrift/models.py. *Claimed status:* open.

## R26-17 (MINOR)

> The median 0.1% indeterminate hides the mean 3.5% and max 67% per task, the regime where censoring treatment matters.

**Response:** Not addressed, and the text is now inconsistent. A4 computed per-task indeterminate shares of training records (results/a4/task_indeterminate_share.csv: median 0.015%, mean 3.4%, max 67%). Sec 3.3 quotes "median task 0.02%", while Discussion para 2 still says "0.1% of records". Neither gives the mean or the maximum.

*Where:* Sec 3.3 para 2; Sec 4 para 2. *Evidence:* results/a4/task_indeterminate_share.csv. *Claimed status:* open.

## R26-18 (MINOR)

> E7 twins are defined partly by an identical antibiogram (the outcome), which is a weak leakage control.

**Response:** A4/S7 adds two outcome-free leakage controls: isolates whose sorted genotype never occurs in training (4,298 locked-test isolates), and the "independent" subset defined by submitter alias, BioProject and SNP cluster. Sec 3.8 reports both. The discard cost was 0.179 on novel genotypes and 0.175 on independent isolates. The learner-versus-rule comparison depends on leakage (Sec 3.5).

*Where:* Sec 2.12 (S7); Sec 3.8 para 3; Sec 3.5. *Evidence:* results/a4/statistics_a4.json (S7); results/a4/rescore_subsets.json. *Commit:* cc26a10d3, d323d4bf2. *Claimed status:* fixed.
