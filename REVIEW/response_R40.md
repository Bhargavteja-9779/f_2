# Response to Reviewer R40 (statistics)

Manuscript version answered: v7 after the cycle-4 fixes (manuscript/source/manuscript.md as of commit db2a72919, rendered with `make paper`; numbers quoted from manuscript/rendered/manuscript.md, tables/ and results/a7/). The review was written against v7 before commits 8662c396d, a17f8ae3b (D17: main tables on the corrected truth with genus-level intervals) and db2a72919 (reframing; descriptive analyses in scripts/a7_r45_descriptives.py, results/a7/r45_descriptives.json). Section numbers refer to the current manuscript.

Thank you for recomputing family F. Your Holm adjustments under all three tests, the minimum detectable effect, the cross-genus submitter count and the F4/F5 90% intervals are now reported in the manuscript from results/a7/r45_descriptives.json, and they match your values. None of the requested re-analyses that need refitting (E2/S3 with own-tuned arms, a calibrated W3, a crossed random-effects model) has been run.

Claimed status (for the independent verifier): fixed 3, limitation 5, open 7.

## R40-1 (MAJOR)

> Genera are not independent units: CDC, FDA-CFSAN, FDA-CVM (and all FDA centres merged by A7) supply locked-test isolates in 3–4 genera; genus t-test independence fails; merging linked genera leaves 3 clusters.

**Response:** The manuscript no longer calls genera independent. It states the problem where readers need it:
- **Section 2.10:** "Genera are not independent: 12 of the 50 locked-test submitter groups contributed locked-test isolates in more than one genus, and these groups supplied 77% of locked-test isolates (for example CDC and the FDA centres), so genus means share laboratory effects and the genus-level intervals are probably too narrow."
- **Abstract:** "six genera sharing laboratories".
- **Section 4:** the limitations paragraph repeats this.
- **Laboratory-clustered bootstrap:** a two-stage bootstrap over genera and test laboratories is reported as a sensitivity analysis (Section 2.10; Section 3.2, "0.081 to 0.243").

Not done:
- a crossed genus × laboratory model;
- the three-cluster analysis you describe (merging the linked genera);
- a cross-genus laboratory table in the Supplement.

The figure of 77% comes from results/a7/r45_descriptives.json (xgenus: 12 of 50 groups, share 0.768).

*Where:* Abstract; Section 2.10; Section 4 (limitations). *Evidence:* results/a7/r45_descriptives.json (xgenus); results/a7/labboot.json. *Commit:* db2a72919. *Claimed status:* limitation.

## R40-2 (MAJOR)

> Holm family F was fixed after 7 of 8 members were seen and omits Abstract/Conclusion claims; >100 uncorrected tests; "better than" claims under deprecated task-level Wilcoxon.

**Response:** Partly addressed.
- **Timing of F.** Section 2.10 now says that the family was fixed "after the results of all but F7 had been seen at task or species-cluster level".
- **Claims outside F removed from Abstract and Conclusion:** "mostly by unbalancing", "only where … straddled" and the recommendation to keep censored MICs.
- **"Better than" claims withdrawn.** The AFT-over-multiclass and AFT-over-deposited-label claims are withdrawn in Section 3.5 ("An earlier statement that it was better … is withdrawn").
- **Other contrasts relabelled.** The hierarchical-classifier-minus-rule contrast is described as "one of many learner–rule contrasts examined, so we do not treat it as a finding". The CLSI 2020 +0.042 is labelled a "species-cluster interval, secondary".

What remains:
- Section 2.10 still says that F was fixed "to cover the statements in the Abstract and Conclusion". The Abstract, however, still states contrasts outside F: the independent-isolate AFT-minus-rule contrast (labelled "outside the correction family"), the T2 re-censoring result, and the pooled VME. The Conclusion likewise states the independent-isolate contrast.
- Section 3.5 still reports the post hoc VME excess with "Holm p = 0.002".
- Neither of your remedies has been adopted in full: we have not dropped the verdict language altogether, and we have not added every claim-bearing contrast to F.

*Where:* Abstract; Section 2.10; Sections 3.5, 3.6; Section 5. *Commit:* db2a72919. *Claimed status:* open.

## R40-3 (MAJOR)

> The only "supported" contrast (F7) is a simulation: 94% of families ≥50% right-censored vs 54% in real E9; residuals truncated; genus t-test on Monte Carlo output is a category error; sign-flip Holm gives 0.25; T2 showed no advantage.

**Response:** We now say each of these things in the manuscript. We have not changed the simulation itself.

What the manuscript now states:
- **Censoring regime.** Section 3.4 and the Abstract compare the simulated and real censoring regimes: "208 of the 221 simulated families (94%) had at least half of their carriers right-censored, against 83 of 155 real families (54%)".
- **Residuals.** Section 3.4 says the residuals were "resampled from exactly measured training MICs, which lie within the panel".
- **Oracle.** Section 3.4 describes the oracle as "the additive fit of the same design … which is the quantity the linear interval model estimates".
- **Meaning of the F7 p-value.** Section 2.10, Section 3.4 and Table 8 say that its p-value "describes the design rather than an effect in any population" and "is not used to support any recommendation".
- **Dependence on the test.** Section 2.10 and the Table 8 legend give the Holm results under each test: sign-flip gives no survivors, with a smallest adjusted p of 0.25.
- **T2 in the Abstract.** The Abstract now says "the interval likelihood's advantage was not reproduced on re-censored real MICs", and the Discussion gives +0.14 (CI −0.48 to +0.76).
- **Results by shift size.** Bias and the size of the gap are now reported by generating-shift band.

Not done:
- F7 remains in the Holm family "as registered".
- No shift distribution calibrated to the real right-censored shares.
- No Monte Carlo standard errors.
- No residuals that include off-panel dispersion.

These are therefore disclosed limitations, not fixes.

*Where:* Abstract; Section 2.10; Section 3.4 para 1; Section 4 para 3; Table 8 legend. *Evidence:* results/a7/r45_descriptives.json (W3regime, W3band, holm). *Commit:* db2a72919. *Claimed status:* limitation.

## R40-4 (MAJOR)

> Verdicts depend on the test; primary inference switched 3 times post hoc (D15); MDE at 80% power for F1 is 0.256; no power statement.

**Response:** Disclosed. Section 2.10 now says:
- **Dependence on the test:** "With Holm adjustment over the family, p was below 0.05 for F7 under the t-test, for F1, F2, F7 under the wild cluster bootstrap and for none under the exact sign-flip test (smallest adjusted p 0.25)."
- **Power:** "the smallest F1 effect detectable with 80% power is 0.256 bAcc at the first Holm step (α/8) and 0.157 without adjustment, against an observed 0.170; most contrasts are therefore reported as not established for lack of power rather than because an effect was excluded."
- **Post hoc switch:** the switch to the genus mean "was made after results had been seen (Deviation D15)", and the earlier species-cluster and registered task-level Wilcoxon analyses are "kept as secondary and are anti-conservative".

The Discussion limitations paragraph repeats the dependence on the test and the power statement. Table 8 shows the sign-flip and wild cluster bootstrap p-values next to the Holm-adjusted t-test p.

Not done:
- a single prespecified multilevel meta-analytic framework;
- minimum detectable effects for F2–F8 (only F1 is given);
- Holm-adjusted columns for each test in Table 8 (the adjusted values appear only in the text and the legend).

*Where:* Section 2.10; Section 4 (limitations); Table 8. *Evidence:* results/a7/r45_descriptives.json (holm, mde). *Commit:* db2a72919. *Claimed status:* limitation.

## R40-5 (MAJOR)

> Null results written as equivalence: F5 90% CI −0.003 to +0.033 exceeds the +0.02 margin ("did not change"); F4 90% CI +0.001 to +0.040 lies above zero yet called "neither better nor worse".

**Response:** Rephrased throughout; "did not change" and "neither better nor worse" no longer appear.
- **Abstract, F5:** "No difference was detected between an interval-censored (AFT) likelihood and collapsing … (+0.015, 90% CI −0.003 to +0.033, wider than the ±0.02 equivalence margin)".
- **Section 3.3, F5:** "the 90% interval, −0.003 to +0.033, crosses the +0.02 margin, so equivalence was not shown and gains of that size remain compatible with the data". The heading now reads "No difference … was detected".
- **Section 3.2, F4:** "the 90% interval (+0.001 to +0.040) lay just above zero but crossed the +0.02 margin, so neither a difference nor equivalence was shown".
- **Discussion para 1, F4:** "no difference was detected (+0.020; 90% CI +0.001 to +0.040, crossing the +0.02 margin)".
- **Section 2.10:** "Null results are not read as equivalence unless the 90% interval lies within the registered margin."

These 90% intervals are the genus-level TOST intervals you asked for.

*Where:* Abstract; Sections 2.10, 3.2, 3.3; Section 4 paras 1–2; Section 5. *Evidence:* results/a7/r45_descriptives.json (F90). *Commit:* db2a72919. *Claimed status:* fixed.

## R40-6 (MAJOR)

> Discard-penalty decomposition (size 26%, within-submitter 0.155, W1 shares, "mostly by unbalancing") uses the shared-config E2/S3 design that A7 found biased, and pre-correction truth; own-tuned penalty 0.154 vs 0.209, gap 0.055 = whole size share.

**Response:** We have not re-run the decomposition, but the manuscript now states its weakness at the start of the analysis. Section 3.2 para 2 opens: "The decomposition that follows (E2 and S3, amendments A3 and A4) fitted every arm with the configuration tuned for the AFT model on all records and used the superseded truth. With each arm tuned for its own data under the corrected truth, the penalty was 0.170 as a mean over tasks, against 0.209 with the shared configuration; the difference (0.039) is of the same order as the whole size component below (0.055), so the share attributed to size is not identified."

Other changes:
- The 26% is labelled "a point estimate from species-cluster analysis, without a genus-level interval".
- W1 is labelled "descriptive … no interval", and its Spearman correlations are labelled "task-level correlations without intervals".
- "Mostly by unbalancing" has been removed from the Abstract and the Conclusion.

A correction on one point: W1 is computed from the own-tuned (A7 "sym") cross-validation folds under the corrected truth, not from the shared-configuration E2 folds (scripts/a7_statistics.py reads results/a7/sym/*.csv). Section 3.2 describes it correctly.

Not done:
- E2/S3 re-run with own-tuned or nested configurations;
- an interval for the size share;
- intervals for the W1 shares.

Discussion para 1 still describes the category-balance pattern ("the penalty followed the size of that imbalance") without an interval.

*Where:* Section 3.2 para 2; Section 4 para 1; Abstract; Section 5. *Evidence:* results/a7/w1_discard_direction.csv; results/a7/statistics_a7.json (W1, W2_sym); results/a3/statistics_a3.json (E2). *Commit:* db2a72919. *Claimed status:* limitation.

## R40-7 (MODERATE)

> Section 2.4 says all results use the corrected truth, but Tables 3/5 and RQ2/RQ4 text are pre-correction; the rescore "v2" column differs from task_level_v2 in 44/53 tasks; Table 4 E1 is pre-correction and lacks the 40% scenarios.

**Response:** Partly fixed (a17f8ae3b, Deviation D17).

What was fixed:
- **Tables 3 and 5, Figures 4–5, and the RQ2/RQ4 text in Sections 3.3 and 3.5** now use the corrected truth with genus-level intervals. For example, AFT minus censored-as-exact regression is +0.023, CI +0.0003 to +0.045, 29/19/5 (tables/Table3_censoring.md, tables/Table5_comparators.md).
- **Rows that could not be moved** to the corrected truth are labelled "superseded (v2; D17)": the error-rate columns of Table 2, the stale RQ3 classifiers, and the A1 tasks.

What remains:
- **Section 2.4** still ends "all results below use the corrected definition", which is not true for the rows labelled under D17.
- **Table 4 E1 rows** still show the pre-correction species-cluster values (for example, right 25% is +0.063 [+0.014, +0.124]), while Section 3.3 quotes the corrected genus-level values from results/a7/w4_e1. The 40% scenarios quoted in the text are still not in Table 4.
- **The rescore "v2" column.** The difference between the bacc_t05_v2 column of results/a7/rescore_task_level.csv and results/task_level_v2.csv is not documented.

*Where:* Section 2.4; Sections 3.3, 3.5; Tables 2–5; PREREGISTRATION.md D17. *Evidence:* results/a7/main_v7.json; tables/Table4_amendment_A3.md. *Commit:* a17f8ae3b. *Claimed status:* open.

## R40-8 (MODERATE)

> The registered RQ2 rule was met via interval-aware EA, yet the Abstract says the registered censoring hypotheses were not supported; post hoc override not disclosed in the Abstract.

**Response:** Partly addressed in the body; the Abstract is unchanged.
- **Section 1:** names the unsupported hypothesis as "RQ2b, on balanced accuracy".
- **Section 2.11:** says "RQ2 (on bAcc)".
- **Section 3.3:** "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met in the registered analysis on the superseded truth; given the genus-level interval that includes zero and the opposite result on exact MICs, we do not read it as support".
- **Abstract:** still says "the registered hypotheses on the censored likelihood and on breakpoint editions were not supported", without the qualification. That is the post hoc override you describe.

*Where:* Abstract; Section 1 last para; Section 2.11; Section 3.3 para 4. *Claimed status:* open.

## R40-9 (MODERATE)

> Pseudoreplication: E9 CI and Wilcoxon over 155 families; E1 dose-response Spearman over 96 task-scenarios used to call E1-H1 "contradicted"; RQ1 audit CI resamples records.

**Response:** Not fixed.
- **E9.** The interval for the real-data shift is now labelled "species-cluster interval, secondary" (Section 3.4). However, Table 4's "tasks" column still gives family counts (155, 83, 46).
- **E1.** Section 3.3 still calls E1-H1 "contradicted" on Spearman p-values (0.003 to 0.020) computed over task–scenario combinations.
- **Audit.** The audit interval still resamples records ("records resampled; Deviation D9").

*Where:* Section 3.1; Section 3.3 para 2; Section 3.4 para 2; Table 4. *Claimed status:* open.

## R40-10 (MODERATE)

> The post hoc genus-mean estimand weights Staphylococcus (2 tasks, 1 locked lab) equally with Escherichia (20 tasks); single-submitter genera on the external set count as 1/6 of the evidence; task- and genus-weighted estimates diverge.

**Response:** Disclosed, not re-analysed.
- **Equal weighting and D15.** The Discussion limitations say that the genus-level approach "was adopted after results had been seen (Deviation D15), and it weights genera equally regardless of their numbers of tasks and test laboratories".
- **Single-submitter cells.** The Discussion also says that the external Campylobacter and Salmonella parts "each come from a single submitter …, as does the locked test of S. aureus".
- **Medians over tasks** are reported next to every genus mean (Section 2.10 and throughout), and Section 3.2 gives the task mean of the own-tuned penalty.

Not done:
- task-weighted, inverse-variance or leave-one-genus-out estimates next to each F contrast;
- a sensitivity analysis that excludes single-laboratory genera.

*Where:* Section 2.10; Section 4 (limitations); Table 8 (median column). *Claimed status:* limitation.

## R40-11 (MODERATE)

> "No learner shown to differ from the rule" hides direction: on independent locked isolates AFT−rule is −0.046 [−0.080, −0.011] and ≤0 in all 6 genera.

**Response:** The direction is now stated in the Abstract, in a Results heading, in the Discussion and in the Conclusion.
- **Abstract:** "On independent locked-test isolates the AFT model fell below an AMRFinderPlus rule in all six genera (−0.046, CI −0.080 to −0.011; outside the correction family), but matched it on related isolates (+0.001)".
- **Section 3.5 heading:** "Learners matched the AMRFinderPlus rule on isolates related to training but fell below it on independent isolates".
- **Section 3.5 body:** gives the paired independent-minus-related difference (−0.041, CI −0.067 to −0.015, p 0.012), the independent external value (−0.036) and the prevalence-threshold result.
- **Discussion para 4 and the Conclusion** repeat the direction.

The contrast is not in family F, and the text says so ("these subset and threshold analyses lie outside family F and are not adjusted for multiplicity").

*Where:* Abstract; Section 3.5; Section 4 paras 4, 6, 7; Section 5. *Evidence:* results/a7/r45_descriptives.json (rule); results/a7/statistics_a7.json (V1). *Commit:* db2a72919. *Claimed status:* fixed.

## R40-12 (MODERATE)

> S2 straddling subgroup: text says 32 tasks but the subgroup has 25; scenarios selectively reported (right 40% omitted); "gained only where straddling" implies an untested interaction.

**Response:** Partly addressed.
- **Abstract and Conclusion.** The word "only" has been removed from both.
- **Section 3.3.** The straddling gain is now called "not established", and the effect is described as "partly true by construction".

What remains:
- **Task count.** Section 3.3 still reads "(32 tasks in 5 genera with enough exact records) … the interval likelihood gained +0.119". The straddling estimate rests on 25 tasks (results/a7/w4_s2.json, indeterminate n_tasks = 25).
- **Scenarios.** Right 40% and two-sided 25% are still not reported.
- **Interaction.** The interaction between the straddling and non-straddling subgroups has not been estimated, and the Discussion still attributes the synthetic gain to straddling readings.

*Where:* Abstract; Section 3.3 para 2; Section 4 para 2. *Evidence:* results/a7/w4_s2.json; results/a7/w4_e1. *Claimed status:* open.

## R40-13 (MINOR)

> Acceptance-limit counts use VME/ME point estimates; report counts based on upper confidence bounds.

**Response:** Not done. Section 3.5 now labels the counts "(point estimates on the superseded truth)" but does not report counts based on upper confidence bounds and does not say that VME ≤ 1.5% cannot be demonstrated with so few resistant isolates.

*Where:* Section 3.5 para 2; Section 4 para 4. *Claimed status:* open.

## R40-14 (MINOR)

> Section 2.11 says D1–D14 but D15 exists.

**Response:** Fixed. Section 2.11 now reads "all deviations (D1–D17) are reproduced in the Supplementary Methods". The Supplementary Methods contain D15, D16 and D17 (Supplementary_Material.pdf; experiments/PREREGISTRATION.md lines 76–78).

*Where:* Section 2.11; Supplementary Methods. *Commit:* 8662c396d (range updated with D16), a17f8ae3b (D17). *Claimed status:* fixed.

## R40-15 (MINOR)

> Real-data E9 mean −2.78 has CI [−4.52, −2.13] with median −2.10 outside it; skew from 31 estimates >8 dilutions; use a robust estimator and task-level inference.

**Response:** Partly addressed.

Now in Section 3.4:
- the median (−2.10);
- the cause of the skew: "31 of the 155 interval estimates exceeded eight dilutions (largest 18.7)";
- a ridge-penalised comparison (−1.41, median −1.01);
- the label "species-cluster interval, secondary".

Not done:
- a trimmed or Huber estimator;
- a task- or genus-level interval;
- removing the interval whose bounds exclude the median.

*Where:* Section 3.4 para 2; Table 4 (E9 rows). *Claimed status:* open.
