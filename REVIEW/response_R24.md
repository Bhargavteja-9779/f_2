# Response to Reviewer R24 (statistics)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The review was written against v3. Relevant changes: Deviation D12 (6805d85e2); amendment A4 (registered 309acd1a0): S1/S1b known-truth simulation and E9 re-report, S2 limit-position strata, S5 species-level inference for Abstract/Conclusion contrasts (f5c3ff672), S3/S4/S6 (85d119702), S7 re-scoring (cc26a10d3), S8 multiclass fix (636f52d23); manuscript v4 (c73f17ea1, d323d4bf2).

We thank the reviewer for a detailed statistical review. The fatal error (the inverted size share) is fixed. A4 answers parts of several major points: species-level inference for the headline contrasts, and a known-truth check of E9. Most of the reviewer's inferential points remain open in the text: Holm-based claims, wording that treats inconclusive results as null, multiplicity, task weighting, sigma at the grid edge, and arm-specific tuning. We list them as open rather than claim them.

Claimed status (for the independent verifier): fixed 1, limitation 0, open 16.

## R24-1 (FATAL)

> The size-share decomposition is inverted: the registered formula gives 26%; the code and manuscript report 1 − that = 74% and call 0.055 the censored-label effect. The Abstract, 3.2, Discussion and Conclusion state the reverse of the data.

**Response:** We agree, and thank the reviewer. Corrected as Deviation D12. scripts/a3_statistics.py now computes the registered ratio (L81–90), and results/a3/statistics_a3.json gives 0.263 [0.141, 0.360]. The text now reads: Abstract "sample size explained 26% of this loss"; Sec 2.12 "(all − size-matched)/(all − exact only), as registered"; Sec 3.2 "Only a minority of this loss is a loss of sample size ... size accounted for 26% (14%–36%)"; Discussion "only 26% of the penalty was a sample-size effect"; Conclusion "about a quarter". Figure 3B was redrawn. Table 4 has no share row; its E2 rows (0.209, 0.055, 0.098) were correct. The mixing of training-CV and test bases in the Abstract is tracked separately under R24-13.

*Where:* Abstract; Sec 2.12; Sec 3.2; Sec 4; Sec 5; Figure 3B; scripts/a3_statistics.py. *Evidence:* experiments/PREREGISTRATION.md (D12); results/a3/statistics_a3.json (E2); results/A3_DECISION.md. *Commit:* 6805d85e2, bb9cb091a. *Claimed status:* fixed.

## R24-2 (MAJOR)

> A species-cluster percentile bootstrap with 4–7 clusters is anti-conservative and task-weighted. Species-level t/sign-flip: E3 external −0.158 is not supported (p = 0.109); E6 (4 sp.) min p = 0.125; the E9 CI doubles.

**Response:** Partly addressed. Amendment A4/S5 computes species means, a t-interval (df = species − 1) and an exact sign-flip p for every contrast in the Abstract or Conclusion. The registered rule is that a contrast is "supported" only if both the cluster CI excludes 0 and sign-flip p < 0.05 (results/a4/statistics_a4.json S5). The text quotes several of these p-values (Sec 3.2, 3.3, 3.4, 3.5). Not done: S5 was not applied to the other contrasts. In particular, Sec 3.3 still reports the external E3 contrast (AFT minus constant, −0.158) without noting that S5 classes it as "supported at task level only" (sign-flip p 0.109). Sec 3.6 reports the E6 +0.042 without a species-level analysis. The percentile bootstrap remains the primary inference.

*Where:* Sec 2.10; Sec 2.12 (S5); Sec 3.3; Sec 3.6; Table 4. *Evidence:* results/a4/statistics_a4.json (S5). *Commit:* f5c3ff672. *Claimed status:* open.

## R24-3 (MAJOR)

> Holm–Wilcoxon (declared secondary and anti-conservative) is used to claim effects whose primary CI includes 0: AFT > deposited (+0.020), AFT VME > rule (+0.052), locked exact EA −0.146; the operating-point narrative compares two different standards.

**Response:** Not fixed. Sec 3.5 still says the AFT model "was better than the multiclass MIC model (+0.027, Holm p = 0.017) and the classifier trained on deposited labels (+0.020, Holm p = 0.023)". It still reports that the AFT model's VME "exceeded the rule's by 0.052 (Holm p = 0.002)". Sec 3.3 still gives the exact-EA contrast with a Holm p only.

*Where:* Sec 3.3 para 4; Sec 3.5; Discussion. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R24-4 (MAJOR)

> Inconclusive results are stated as null or equivalent: "did not change bAcc" (+0.019, 90% CI +0.001 to +0.039), the rule "matched every learner", RQ3 "did not outperform". No power/MDE.

**Response:** Partly addressed. Sec 3.3 says "Neither a difference nor equivalence within ±0.02 was shown", and Discussion para 1 says "a difference neither shown nor excluded". Sec 3.6 now says "RQ3 is therefore not supported as a general claim". However, the Abstract still says "An interval-censored likelihood did not change balanced accuracy relative to collapsing censored values (+0.019, CI −0.002 to +0.043)". The rule is still "as accurate as every learner" (Abstract), and "matched the learners overall" (Conclusion), although the AFT-minus-rule contrast is inconclusive, not equivalent (S5: −0.015, CI −0.044 to +0.019). No power or minimum-detectable-effect analysis was added.

*Where:* Abstract; Sec 3.3; Sec 3.6; Sec 4 para 1; Sec 5. *Evidence:* results/a4/statistics_a4.json (S5). *Claimed status:* open.

## R24-5 (MAJOR)

> E9 "bias" is measured against non-identified interval MLEs under near-separation: shifts up to 18.7 log2, bootstrap CI widths up to 37, l2 = 1e-3, no convergence check, no known-truth validation; median −2.10 vs mean −2.78.

**Response:** Largely addressed. The known-truth validation is done: A4/S1 found the interval likelihood unbiased (+0.01) and collapse −1.95 where at least half the carriers were right-censored. The headline magnitude now comes from the simulation. Sec 3.4 reports the mean and the median (−2.78, median −2.10). It also gives ridge-penalised fits (l2 = 1) on both sides (−1.41) and the 146 identified families (−2.77). It discloses that 31 of 155 interval estimates exceeded eight dilutions. Not done: no optimiser convergence check was added (scripts/a3_determinants.py and scripts/a4_e9_real.py contain none), and the submitter-bootstrap CI widths are still not reported. We therefore leave the item open.

*Where:* Abstract; Sec 3.4; Table 4 (E9 rows unchanged); Figure 3C. *Evidence:* results/a4/statistics_a4.json (S1, S1b); scripts/a4_e9_sim.py; scripts/a4_e9_real.py. *Commit:* f5c3ff672, d323d4bf2. *Claimed status:* open.

## R24-6 (MODERATE)

> No multiplicity control over ~200 A3 contrasts; the featured E4 "supported" contrasts are chance-sized and use test-informed hierarchical features without a caveat at the point of use.

**Response:** Not fixed. No multiplicity control was added for the A3/A4 contrasts. Sec 3.5 adds "on the locked test only (external set +0.030, inconclusive)" to the E4 hierarchical-classifier-versus-rule contrast. It does not repeat at that point that the hierarchical features are test-informed (this is stated in Sec 2.6 and 2.11).

*Where:* Sec 2.12; Sec 3.5; Table 4. *Evidence:* tables/Table4_amendment_A3.md. *Claimed status:* open.

## R24-7 (MODERATE)

> The primary inference and NI test were changed after results were seen (A3); the registered median-based NI, rank-biserial and per-hypothesis verdicts are not reported; the RQ2 rule is disjunctive; the RQ4 Holm family includes the trivial majority and duplicates reg_exact.

**Response:** Not fixed. Sec 2.10 states that the species-cluster CI became primary by amendment A3. The rank-biserial omission is declared (D10). The registered median-based NI test and the per-hypothesis verdicts are not reported, and the RQ4 family is unchanged.

*Where:* Sec 2.10; Sec 2.11; Sec 3.3; Supplementary Methods. *Evidence:* experiments/PREREGISTRATION.md (A3, D10). *Claimed status:* open.

## R24-8 (MODERATE)

> The registered E1-H1/H2 verdicts are not stated; the Abstract's "improved under right censoring" rests on 1 of 3 right scenarios; the dose-response Spearman uses 96 pseudo-replicates from 32 tasks.

**Response:** Partly addressed. The Abstract no longer claims improvement "under right censoring". It reports the A4/S2 result instead: a gain only where censored readings straddle the breakpoint (+0.143). The task-level dose-response Spearman has been removed from Sec 3.3. Sec 3.3 now says that what decided the gain "was where the synthetic limit lay relative to the breakpoint, not how much was censored", which implies E1-H1 was not supported. The registered E1-H1 and E1-H2 verdicts are still not stated as such.

*Where:* Abstract; Sec 3.3 para 2; Table 4. *Evidence:* results/a4/statistics_a4.json (S2). *Commit:* c73f17ea1, d323d4bf2. *Claimed status:* open.

## R24-9 (MODERATE)

> Exact-EA conclusions depend on sigma; the NLL-selected sigma = 2.0 is the grid maximum in 24/53 tasks; E1 fixes sigma tuned on real-data bAcc for all arms.

**Response:** Not fixed. Sec 3.3 reports that likelihood-based selection "selected σ = 2 in 24 of 53 tasks". It does not say that this is the edge of the grid, so the optimum may lie outside it. No wider grid was run, and E1 was not rerun with arm-specific scales.

*Where:* Sec 3.3 para 3; Sec 2.12 E5. *Evidence:* results/a3/statistics_a3.json (E5). *Claimed status:* open.

## R24-10 (MODERATE)

> E1/E2/E5 reuse tuning folds and hyperparameters tuned with all records for the exact-only and subsample arms; this favours the "all" arm and biases the size decomposition.

**Response:** Partly addressed for one contrast only. A4/S4 compares the interval likelihood and the collapse under a common configuration, once with the tuned AFT configuration and once with the configuration tuned for collapsed values (Sec 3.3: +0.028 and +0.001). The exact-only and subsample arms of E1/E2 were not re-tuned, so the bias the reviewer describes for the size decomposition is not addressed.

*Where:* Sec 2.12; Sec 3.2; Sec 3.3. *Evidence:* results/a4/statistics_a4.json (S4); scripts/a4_traincv.py. *Commit:* 85d119702. *Claimed status:* open.

## R24-11 (MODERATE)

> Equal task weights ignore within-task sampling error (tasks with n_R = 6 or 1); acceptance counts (5 vs 8 tasks) use point estimates without confidence bounds.

**Response:** Not addressed. Task weighting and the acceptance counts in Sec 3.5 are unchanged.

*Where:* Sec 2.10; Sec 3.5; Table 2. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R24-12 (MODERATE)

> The claim that performance varied more between labs than between methods is untested; per-submitter ranges are inflated by binomial noise; no variance components.

**Response:** Not addressed. Sec 3.8 para 2 still opens "Performance varied more between held-out laboratories than between methods", and no variance-component analysis was done.

*Where:* Sec 3.8 para 2; Table S7. *Evidence:* tables/TableS7_per_submitter_spread.md. *Claimed status:* open.

## R24-13 (MINOR)

> "74% of this loss" attaches a training-CV ratio (penalty 0.209) to the locked-test loss 0.187.

**Response:** Partly addressed. The share is corrected to 26% and now explicitly labelled as a training-CV quantity ("In training-set cross-validation, sample size explained 26% of this loss"). However, "this loss" still refers to the 0.187 locked-test loss, and the CV penalty (0.209) is not given in the Abstract. Discussion para 1 has the same construction.

*Where:* Abstract; Sec 4 para 1. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R24-14 (MINOR)

> Human and non-human medians come from different task sets (40 vs 47); paired non-human medians are 0.912/0.911, not 0.930/0.930.

**Response:** Not fixed. Sec 3.8 still gives "0.853 for AFT and 0.890 for the rule, in 40 tasks" against "0.930 and 0.930" without pairing. The new Homo sapiens-only analysis (A4/S7) uses paired contrasts, but the unpaired medians remain in the text.

*Where:* Sec 3.8 para 2. *Evidence:* results/subgroup_human_v2.csv. *Claimed status:* open.

## R24-15 (MINOR)

> E9 "79% CIs exclude zero", Spearman 0.92 and 1.4 dilutions are computed on 221 interval rows, not on the 155 analysed families.

**Response:** Partly addressed. The "79%" statement was removed from Sec 3.4. The SNP-cluster sentence now discloses its denominator ("Spearman 0.92, computed over all 221 estimable interval-model families"). Amendment A4/S1b registered that the text would report these statistics over the 155 compared families, and that has not been done. This is an unrecorded departure from A4.

*Where:* Sec 3.4. *Evidence:* results/a3/statistics_a3.json (E9); experiments/PREREGISTRATION.md (A4 S1b). *Claimed status:* open.

## R24-16 (MINOR)

> Hierarchical gains are reported only on the locked test (CIs include 0); external-set CIs exclude 0 for AFT (+0.040) and reg_exact (+0.029) and are omitted.

**Response:** Not addressed. Sec 3.7 para 1 still reports locked-test gains only.

*Where:* Sec 3.7 para 1; Discussion. *Evidence:* tables/TableS6_posthoc.md. *Claimed status:* open.

## R24-17 (MINOR)

> The Abstract's "no MIC model reliably beat the training mode" conflicts with the supported locked-test gains of collapsed models (+0.098, +0.099).

**Response:** Not changed. The Abstract still says "on which no MIC model reliably beat predicting the training mode". Sec 3.3 reports that collapsed models beat the constant on the locked test (+0.098) but not on the external set. That is our reason for "reliably", but the Abstract does not state the qualification.

*Where:* Abstract; Sec 3.3 para 4; Sec 5. *Evidence:* tables/Table4_amendment_A3.md (E3). *Claimed status:* open.
