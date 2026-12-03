# Review R40: statistical review of manuscript v7, "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis"

Reviewer role: statistician. My focus was units of analysis and genus-level inference, CIs, tests and their assumptions, the Holm family F compared with experiments/PREREGISTRATION.md (A1–A7, D1–D15), effect sizes, power, post hoc labelling, and whether text numbers match the committed results.

Following REVIEW/kit/README.md, I read only the kit, the code and data, experiments/PREREGISTRATION.md and results/. I did not read STATE/, benchmark/, other reviews, responses or issues files, and I ran no test-set evaluation. All recomputations below use committed results files: results/a7/rescore_task_level.csv, results/a7/w3_family_level.csv, results/a7/statistics_a7.json, results/a7/w4_s2.json, results/a3/statistics_a3.json, results/task_level_v2.csv and data/splits/isolate_splits.csv. The scratch script is at /tmp/claude-0/-home-user-f-2/3a669fb6-7540-59e5-a509-0f7e43efe864/scratchpad/rc.py.

## 1. Summary of claims

1. Discarding censored training MICs lowers locked-test bAcc by 0.170 (mean of genus means; t-CI 0.056–0.285; Holm p 0.087) and external bAcc by 0.153. These effects are "not established" after correction.
2. Size explains about 26% of the discard penalty. Most of the rest comes from exact-only training sets that lose one category, often susceptible "≤ x" readings.
3. The interval likelihood "did not change" bAcc relative to collapse (+0.015, CI −0.008 to +0.038), and it lowered exact EA. Its gain under synthetic re-censoring is confined to breakpoint-straddling readings.
4. On exact MICs, no MIC model reliably beats the training mode.
5. In a simulation not drawn from a fitted model, collapse understates determinant shifts (bias −2.44 dilutions) and the interval likelihood does not (+0.10). The absolute-error advantage of 1.46 dilutions (Holm p 0.010) is the only contrast in family F that is "supported".
6. No learner was shown to differ from an AMRFinderPlus rule.
7. Inference treats the genus (k = 6) as the independent unit, with Holm correction over a family F of eight contrasts that "support statements in the Abstract and Conclusion".

## 2. Overall assessment

The authors are commendably candid about the study's history, and the numbers in results/ are mostly reproducible. I recomputed F1, F2, F3, F6, F7 and F8, the F7 signed biases, and the Holm adjustment from the task-level and family-level files. All matched Table 8 to three decimals (Section 5).

The statistical framework that now carries the paper is still unsound in ways the earlier rounds missed:

- **Genera are not independent.** The same laboratories supply locked-test isolates in three to four genera: CDC, FDA-CFSAN, FDA-CVM, and "all FDA centres" once they are merged by the authors' own A7 alias rule. The t-test over six genus means therefore rests on an independence assumption that the split file contradicts (R40-1).
- **Family F does not do its job.** Its membership was chosen after most results were known. It is defined as "contrasts that support statements in the Abstract and Conclusion", yet at least four claims in the Abstract and Conclusion lie outside it. The text also makes superiority statements with the task-level inference that the paper itself calls anti-conservative (R40-2, R40-11).
- **The only "supported" result comes from a simulation.** Its regime censors far more severely than the real data: 94% of families have at least half their carriers right-censored, against 54% in the real E9 data. Its "significance" depends on which of three test procedures is used. Applying a genus-level t-test to Monte Carlo output is a category error (R40-3).
- **The verdicts depend on the test procedure.** The framework was switched after results were seen (D15, the third change of primary inference). With Holm adjustment, only F7 survives under the t-test, F1, F2 and F7 all survive under the wild cluster bootstrap, and nothing survives under sign-flip. Power is close to nil: detecting a 0.17 bAcc effect at 80% power would need about 0.26 (R40-4).
- **Null results are written as equivalence.** "Did not change" (F5) and "neither better nor worse" (F4) are absence-of-evidence statements that the genus-level 90% intervals do not support as equivalence (R40-5).
- **The mechanism decomposition uses a configuration the authors have already called biased.** The decomposition of the discard penalty (size about 26%, "mostly by unbalancing the training categories") still comes from the shared-configuration E2/S3 design that A7 itself identified as handicapping the exact-only arm (R40-6).
- **Truth versions are mixed.** Section 2.4 states that all results use the corrected truth, but Tables 3–5 and the RQ2/RQ4 text are pre-correction values. The "v2" column of the A7 re-scoring file does not reproduce the original v2 values (R40-7).
- **The registered RQ2 outcome is misreported.** The registered decision rule for RQ2 (Section 10 of the protocol) was in fact met through interval-aware EA, but the Abstract says the registered censoring hypothesis was not supported (R40-8).

Because the paper describes itself as exploratory, none of this makes it fraudulent. But its central inferential apparatus (genus as the independent unit, Holm over F, and the "supported" versus "not established" verdicts) does not mean what the text says it means. The paper's single positive finding is a property of a simulation design chosen by the authors. As submitted, the statistics do not support the four recommendations in the Discussion and Conclusion. I recommend rejection in its current form.

## 3. Issues

### R40-1 — MAJOR — Genera are not independent units: laboratories are shared across genera
- **Location:** Methods 2.10 ("amendment A7 made the genus the independent unit"); Abstract ("Inference treats genera as the independent units"); Table 8; PREREGISTRATION A7/W0.
- **Evidence:** In data/splits/isolate_splits.csv, 12 of 50 locked-test submitter groups contribute isolates to more than one genus, and these groups hold 76.8% of locked-test isolates. Examples:
  - CDC: Campylobacter 134, Escherichia 561, Salmonella 1,099 (and Pseudomonas 128).
  - FDA-CFSAN: Acinetobacter 2, Campylobacter 32, Escherichia 801, Klebsiella 43.
  - FDA-CVM: Klebsiella 91, Salmonella 2,655.
  - "FDA (unspecified centre)": Campylobacter 182, Escherichia 76.

  The A7 alias rule merges all FDA centres, so a single FDA "institution" spans Campylobacter, Escherichia, Klebsiella and Salmonella. Laboratory-level factors such as panel, platform, testing standard and deposition practice are exactly what drives censoring (Section 3.1). The genus means of F1–F6 and F8 therefore share error components. The Methods also state that submitter groups are partner laboratories of the same surveillance programmes.

  Sensitivity check: if the four genera linked through CDC/FDA are merged into one cluster (three clusters in total), F1 has p 0.12 and F4 has p 0.34, and the t-test no longer has the degrees of freedom on which the inference rests.
- **Why it matters:** The t-interval with 5 degrees of freedom, the sign-flip test and the wild cluster bootstrap all assume independent clusters. With cross-genus laboratory effects, the intervals are too narrow and the p-values too small. The paper's statement that the genus is "the independent unit" is factually wrong.
- **Fix:** Model the cross-classified structure explicitly. For example, fit a linear mixed model of task-level differences with crossed random effects for genus and test laboratory, or one at the level of isolate-level predictions with laboratory and task effects. Alternatively, define clusters as connected components of the genus–laboratory bipartite graph and state honestly how few independent clusters remain. Report the cross-genus laboratory table in the Supplement. Rewrite the Abstract and Methods so that they do not call genera independent.
- **New experiment:** No (re-analysis of stored predictions).

### R40-2 — MAJOR — Family F is defined post hoc, does not cover the claims it is meant to cover, and gives illusory multiplicity control
- **Location:** Methods 2.10; PREREGISTRATION A7/W0; Abstract; Conclusion; Sections 3.2–3.8.
- **Evidence:**
  - **When F was fixed.** W0 fixes F as "the contrasts that support claims in Abstract or Conclusion". A7 was registered after the v1, v2, A3, A4, A5 and A6 results for F1–F6 and F8 had been seen, at species-cluster and task level. Only F7 (the W3 simulation) was unseen.
  - **Claims in the Abstract and Conclusion outside F.** They carry no inference or none that is family-controlled:
    - (a) "under synthetic re-censoring it gained only where censored readings straddled the breakpoint". This is S2 (post hoc), w4_s2.json: indeterminate +0.119 [−0.013, 0.251], 25 tasks.
    - (b) "the loss came mostly from exact-only sets that lost one category" and the Conclusion's "mostly by unbalancing the training categories". This is W1, a descriptive split with no interval at all (statistics_a7.json W1).
    - (c) "it was not reproduced when real exact MICs were censored synthetically". This is A6/T2, species-cluster inference.
    - (d) The recommendation "Censored MICs should be kept in training sets", which rests on F1 and F2. Both are labelled "not established".
  - **Scale of uncorrected inference.** The paper reports well over 100 intervals and p-values (Tables 3–7, S2–S7, Sections 3.3–3.8). Several superiority or direction statements outside F are worded as findings:
    - AFT "was better than" multiclass (+0.027, Holm p 0.017) and the deposited-label classifier (+0.020, Holm p 0.023). The species-cluster CI for the latter is [−0.005, +0.050], and the leave-one-species-out maximum p is 0.163 (Table 5).
    - VME excess +0.052, Holm p 0.002 (post hoc).
    - CLSI 2020 +0.042 with CI excluding zero.
    - Hierarchical classifier minus rule +0.028 with CI excluding zero.
- **Why it matters:** Holm controls the familywise error only over a family fixed before the data are seen. Choosing members because they appear in an Abstract written after seeing results defeats that purpose, and leaving claim-bearing contrasts out of F breaks the authors' own W0 rule. Readers will take "Holm over eight contrasts" as error control for the paper. It is not.
- **Fix:** Either (i) drop confirmatory language entirely and report all estimates as descriptive, with intervals and no "supported" verdicts, or (ii) put every contrast that supports a sentence in the Abstract, Discussion or Conclusion into F, including (a)–(d) and every "better than" in Section 3.5, and re-run Holm. State explicitly that F was fixed after the results of seven of its eight members were known. Remove "was better than" in Section 3.5 unless the contrast is in F.
- **New experiment:** No.

### R40-3 — MAJOR — The only "supported" contrast (F7) is a simulation whose regime the authors chose, and genus-level hypothesis testing on Monte Carlo output is not meaningful
- **Location:** Abstract ("the only contrast that survived correction"); Section 3.4 paragraph 1; Conclusion; Table 8 F7; PREREGISTRATION A7/W3.
- **Evidence:**
  - **Censoring severity.** W3 draws family shifts from {0,…,10} dilutions, uniform with mean 5, on top of the median exact MIC of non-carriers. In results/a7/w3_family_level.csv, 208 of 221 families (94%) have at least half their carriers right-censored, and the median right-censored share among carriers is 0.80. In the real data (results/a4/e9_real_family_level.csv), 83 of 155 families (54%) have at least half their carriers right-censored, and the median share is 0.54. The simulation therefore puts collapse in its worst case by design.
  - **Residuals.** These are resampled from exactly measured training MICs, which are by definition within the panel (22% of records in the median task). Such residuals are truncated and light-tailed, which is closer to the interval model's assumption than the true residual distribution.
  - **The oracle** is an additive fit of the same design matrix that the interval estimator uses.
  - **Test dependence.**
    - The F7 genus p-value (t-test, p 0.0013) reflects heterogeneity between the real task designs, not sampling uncertainty about any population.
    - Under the exact sign-flip test the minimum attainable p is 0.031. Holm-adjusted over F, that gives 0.25 for every contrast, including F7, so F7 is "supported" only under the parametric t-test.
    - When the authors censored real exact MICs synthetically (A6/T2), the advantage disappeared: +0.14, CI −0.48 to +0.76.
- **Why it matters:** The paper's single positive conclusion, which appears in the Abstract and Conclusion and frames the recommendation to read collapsed shifts as "lower bounds", is close to a restatement of a known property of substitution estimators under heavy right-censoring. It is evaluated in a regime that does not match the data, and its "significance" is an artefact of placing Monte Carlo output in a hypothesis-test family.
- **Fix:**
  - Remove F7 from the Holm family. Report simulations with Monte Carlo standard errors and as a function of the censoring regime.
  - Calibrate the shift distribution so that the carriers' right-censored shares match the real E9 distribution, for example by drawing shifts from the empirical distribution of ridge or exact-only estimates.
  - Report bias and absolute error by right-censored-share bin.
  - Use residuals that include off-panel dispersion, for example a censored-data residual estimate.
  - Rewrite the Abstract so that the real-data result (T2: no advantage) carries equal weight.
- **New experiment:** Yes (training data only, simulation re-run).

### R40-4 — MAJOR — The verdicts depend on the test, the framework was switched post hoc three times, and there is no power or severity statement
- **Location:** Methods 2.10; Table 8; D15; A3 (species-cluster primary); Section 9 of the protocol (task-level Wilcoxon primary).
- **Evidence:**
  - **Three test procedures, three sets of verdicts.** Holm adjustment of the Table 8 p-values (statsmodels multipletests) gives:
    - genus t-test: only F7 below 0.05 (0.010);
    - wild cluster bootstrap: F7 0.0008, F1 0.015 and F2 0.028, so three contrasts are supported;
    - sign-flip: none (all at least 0.25).
  - **Three changes of primary inference:** registered task-level Wilcoxon with median effect (§9); species-cluster bootstrap (A3); genus t with mean-of-genus-means effect (A7/D15, "after results had been seen").
  - **Power.** I estimated the SD of the genus means from the Table 8 intervals: 0.109 for F1, 0.022 for F5 and 0.023 for F4. For 80% power at the first Holm step (α/8, two-sided, df 5, noncentral t), the minimum detectable effects are 0.256 bAcc for F1, 0.052 for F5 and 0.055 for F4. Even at unadjusted α = 0.05 they are 0.157, 0.032 and 0.034.
  - **Leave-one-genus-out.** F1 stays below 0.04 in every drop (Campylobacter drop: p 0.0065), so the "not established" verdict for F1 comes from the Holm × k = 6 design and not from fragility of the effect.
- **Why it matters:** A procedure under which a 0.17 bAcc penalty, positive in 46 of 53 tasks and in all six genera, has under 50% power is not informative. The paper's binary language of "supported" versus "not established" conveys a precision about the evidence that the design cannot deliver. Because the switch was made after results were seen, the choice of procedure is itself a researcher degree of freedom.
- **Fix:**
  - Prespecify a single estimation framework for the next version, preferably a hierarchical (multilevel) meta-analysis that uses within-task sampling variances (per-task isolate bootstrap CIs already exist in results/task_ci_v2.csv, as registered in protocol §9), with random effects for genus and test laboratory (see R40-1).
  - Report effect sizes with intervals and drop verdict words.
  - Add a power or minimum-detectable-effect table for every F contrast.
  - Report all three procedures side by side in Table 8, with the Holm-adjusted value for each.
- **New experiment:** No.

### R40-5 — MAJOR — Non-significance is reported as equivalence ("did not change", "neither better nor worse")
- **Location:** Abstract ("An interval-censored likelihood did not change balanced accuracy"); Conclusion ("did not change susceptibility calls"); Discussion paragraph 1 ("neither better nor worse (+0.020)"); Section 3.3 heading.
- **Evidence:**
  - **F5** (statistics_a7.json W2_sym): +0.0148, 95% t-CI [−0.008, +0.038]. The 90% genus t-CI, which I recomputed, is [−0.003, +0.033]. Its upper bound exceeds the registered ±0.02 bAcc equivalence margin (A3), so equivalence is not shown. The minimum detectable effect is about 0.05 (R40-4).
  - **F4** (AFT minus refitted CLSI 2026 classifier): +0.020, 90% t-CI [+0.001, +0.040]. The interval lies entirely above zero and its upper limit exceeds +0.02. The laboratory-clustered interval is [+0.001, +0.047] (statistics_a7.json V3_labboot). "Neither better nor worse" is therefore contrary to the one-sided evidence.
- **Why it matters:** These are the two practical take-home statements. Absence of evidence with a minimum detectable effect of about 0.05 cannot support "did not change".
- **Fix:** Run genus-level TOST against the registered margins and report the 90% intervals. Rephrase as "no difference was detected; differences up to +0.03 (F5) and +0.04 (F4) are compatible with the data". Do not describe F4 as "neither better nor worse".
- **New experiment:** No.

### R40-6 — MAJOR — The discard-penalty decomposition and the "category balance" mechanism come from the shared-configuration design that A7 itself found biased, and from pre-correction truth
- **Location:** Abstract ("the loss came mostly from exact-only sets that lost one category"); Section 3.2 paragraph 2; Conclusion ("mostly by unbalancing the training categories"); Table 4 E2; Figure 3B.
- **Evidence:**
  - **Shared configuration (results/a3/statistics_a3.json E2).** E2 used one configuration tuned for the all-records arm. Penalty 0.209; all minus size-matched 0.055; size-matched minus exact-only 0.154; share explained by size 0.263.
  - **Own-tuned configuration (A7/W2_sym).** With each arm tuned for its own data, the penalty is 0.154 (genus CI 0.071–0.236), about 0.055 lower. That is the same magnitude as the entire "size" component. The S3 per-submitter subsamples and the size/class-matched arms were never re-run with own-tuned configurations or under the corrected truth.
  - **W1.** The breakdown by direction ("loses_S" 50%, near-single-class 26%, "loses_NS" 25%) re-analyses the same shared-configuration folds (results/a7/w1_discard_direction.csv). It has no interval and is "share of total positive penalty", so tasks with a negative penalty are excluded.
  - **Spearman values.** ρ = 0.42 (|Δ NS share|) versus 0.19 (signed) are given without CIs, and are computed over tasks, against the paper's own genus-level standard.
- **Why it matters:** A7 replaced the shared configuration for E2/S4 because it handicaps the exact-only arm. That fix was applied to the headline contrast but not to the decomposition, which is still quoted in the Abstract and Conclusion as the mechanism. The size share is not identified: it could be anywhere from about 0% to 26%.
- **Fix:** Re-run E2/S3 (size-matched, submitter-matched and class-matched subsamples) with own-tuned and nested configurations under the corrected truth. Give the size share a genus-level interval (delta method or Fieller for the ratio). Attach intervals to the W1 shares. Remove "mostly by unbalancing" from the Abstract and Conclusion unless the re-run supports it.
- **New experiment:** Yes (training-set cross-validation only).

### R40-7 — MODERATE — Pre-correction and corrected values are mixed although Section 2.4 says "all results below use the corrected definition"; the re-scoring file does not reproduce v2
- **Location:** Section 2.4 (last sentence); Section 3.3 paragraph 1 (+0.019, 30/19, Holm 0.19; +0.012); Section 3.5 (+0.027, +0.020, −0.015, rule bAcc 0.889); Tables 3 and 5; Table 4 E1 rows.
- **Evidence:**
  - **Original v2 values.** Tables 3 and 5 match results/task_level_v2.csv (CLSI 2026, locked, main) exactly: AFT − reg_exact +0.0194, 30/19; AFT − exactified +0.0119, 24/22; rule −0.0154; multiclass +0.0274; deposited +0.0203.
  - **Corrected-truth values.** From results/a7/rescore_task_level.csv (bacc_t05_v7) the same contrasts are +0.0229 (29/19), +0.0145 (28/16), −0.0122, +0.0306 and +0.0245.
  - **The "v2" column does not reproduce v2.** The rescore file's own bacc_t05_v2 column gives AFT − reg_exact +0.0227, not +0.0194. AFT bAcc differs from task_level_v2.csv in 44 of 53 tasks, by up to 0.0196 (E. coli piperacillin–tazobactam). The difference is not documented. It is probably the A7 data QC (amoxicillin–clavulanate, trimethoprim–sulfamethoxazole), seed aggregation, or both.
  - **Table 4 E1.** The rows show the pre-correction species-cluster values (right 25%: +0.063 [+0.014, +0.124]), while the text reports the corrected genus values (+0.056 [−0.013, +0.124]) and cites Table 4. The 40% scenarios quoted in the text (+0.106) are not in Table 4.
- **Why it matters:** The registered primary RQ2 and RQ4 contrasts appear only under the superseded truth, which contradicts Section 2.4. Readers cannot tell which numbers are current, and the A7 "v2" column suggests something else changed besides the truth definition.
- **Fix:**
  - Regenerate Tables 3–5, S2 and S6 and the Section 3.3/3.5 text from the corrected-truth files, or label every pre-correction value explicitly.
  - Document what makes the rescore file's v2 column differ from task_level_v2.csv.
  - Add the 40% E1 scenarios to Table 4.
- **New experiment:** No.

### R40-8 — MODERATE — The registered RQ2 decision rule was met, but the Abstract says the registered censoring hypothesis was not supported
- **Location:** Abstract ("the registered hypotheses on the censored likelihood and on breakpoint editions were not supported"); Introduction paragraph 5; Section 3.3 paragraph 4 ("RQ2b was formally met"); PREREGISTRATION §10.
- **Evidence:** §10 says: "RQ2 supported if AFT beats reg_exact_xgb and abl_aft_exactified (Holm-adjusted p < 0.05, positive median difference) on the primary metric **or** on interval-aware EA." Table 3 (locked test, interval-aware EA) shows Holm p 0.002 with median +0.019 against reg_exact, and Holm p 0.002 with median +0.012 against exactified. The rule is satisfied.
- **Why it matters:** The authors may have good reasons to discount interval-aware EA: the cluster CI includes zero, and the measure is lenient by construction. But the registered outcome is a matter of record. Reporting it as "not supported" in the Abstract is a post hoc override of the registered decision rule, the mirror image of outcome switching.
- **Fix:** In the Abstract and Section 2.11, state that "the registered RQ2 criterion was met through interval-aware EA but not on the primary metric; we judge this uninformative because …". Restrict "not supported" to RQ2 on bAcc and to RQ3.
- **New experiment:** No.

### R40-9 — MODERATE — Pseudoreplication in the secondary inference still reported in the text
- **Location:** Section 3.4 paragraph 2 (−2.78, CI −4.52 to −2.13); Table 4 E9 rows ("tasks" = 155, 83, 46); Section 3.3 paragraph 2 (E1-H1 "contradicted", ρ −0.24 to −0.30, p 0.003–0.020); Section 3.1 (2.8%, CI 2.7–2.8%).
- **Evidence:**
  - **E9.** results/a3/statistics_a3.json E9 reports n_tasks = 155 and wilcoxon_p = 2.5e−24 over families. Families within a task share isolates and submitters, and the 155 families come from 46 tasks. Table 4's "tasks" column shows family counts.
  - **E1 dose–response.** n = 96 (32 tasks × 3 fractions), with Spearman p computed as if independent. The registered E1-H1 is then declared "contradicted" on these p-values.
  - **RQ1 audit CI.** This resamples records (D9) rather than isolates or submitters, as the protocol registered.
- **Why it matters:** These intervals and p-values are anti-conservative by an unknown factor and contradict the paper's own unit-of-inference rule.
- **Fix:** Aggregate to the task (or genus) level before testing, or use cluster-robust or permutation inference at the genus level. Relabel the Table 4 "tasks" column as "families (tasks)". Bootstrap the audit over submitters.
- **New experiment:** No.

### R40-10 — MODERATE — The genus-mean estimand was adopted post hoc and weights a 2-task genus equally with a 20-task genus; single-laboratory genera enter as genus-level evidence
- **Location:** Methods 2.10; D15; Table 8; Discussion limitations.
- **Evidence:**
  - Tasks per genus on the locked test: Escherichia 20, Klebsiella 15, Salmonella 6, Acinetobacter 5, Campylobacter 5, Staphylococcus 2. Each gets weight 1/6.
  - Staphylococcus has one locked-test laboratory (statistics_a7.json V3_labboot n_labs: 1). On the external set, Campylobacter and Salmonella each have one submitter. One laboratory's result therefore enters the t-test as one-sixth of the evidence. For F2, Campylobacter's external genus mean is 0.000 and comes from that single submitter.
  - Task-weighted versus genus-weighted estimates differ noticeably: F6 −0.143 against −0.083, F8 −0.206 against −0.243, F3 −0.012 against −0.002.
- **Why it matters:** The estimand and its weighting were chosen after results were seen (D15). The genus mean answers a question ("average genus") that no reader asked. It also mixes between-laboratory and between-genus variation.
- **Fix:** Report task-weighted, genus-weighted and inverse-variance-weighted (multilevel) estimates side by side, with leave-one-genus-out results. Flag single-laboratory genera, and give a sensitivity analysis that excludes them from external-set contrasts.
- **New experiment:** No.

### R40-11 — MODERATE — "No learner was shown to differ from an AMRFinderPlus rule" hides the direction on the least-leaky estimand
- **Location:** Abstract; Section 3.5 title and last paragraph; Conclusion.
- **Evidence:**
  - **Independent locked-test isolates** (948 isolates, statistics_a7.json V1 "locked_test|independent|aft_rule|t05|v7"): AFT minus rule −0.046 [−0.080, −0.011], t p 0.020. The genus means are all ≤ 0: Acinetobacter −0.042, Campylobacter −0.060, Escherichia −0.093, Klebsiella −0.059, Salmonella −0.019, Staphylococcus −0.000.
  - **Independent external isolates:** −0.036 [−0.102, +0.029].
  - **Full sets:** on the full locked test F3 is −0.002, but the authors themselves say the full locked test "resembles internal validation" (64% share a BioProject and 52% share a SNP cluster with training).
- **Why it matters:** The contrast that is least affected by leakage favours the rule in every genus. Placing that contrast outside F and stating only "not shown to differ" is selective. Readers in this field (see real_reviewer_patterns.md D1/B1) will want the direction stated.
- **Fix:** Prespecify the independent-isolate contrast as the primary learner-versus-rule estimand, or include it in F. State its direction and interval in the Abstract.
- **New experiment:** No.

### R40-12 — MODERATE — S2 "straddling" subgroup: post hoc split and inconsistent reporting
- **Location:** Section 3.3 paragraph 2; Abstract ("gained only where censored readings straddled the breakpoint").
- **Evidence:** w4_s2.json: the indeterminate subgroup has n_tasks = 25 (k = 5) and +0.119 [−0.013, +0.251], p 0.067, but the text says "32 tasks in 5 genera". The determinate subgroup has 32 tasks.

  Within the all-folds results, the text reports right 25% (+0.056) and two-sided 40% (+0.106) and omits right 40% (+0.075 [−0.080, +0.230]) and two-sided 25% (+0.053).

  The word "only" in the Abstract implies a contrast between subgroups (straddling versus non-straddling) that was never tested. The interaction was not estimated, and the straddling effect is itself "not established".
- **Why it matters:** The Abstract states a post hoc mechanism with a confidence the data do not support.
- **Fix:** Give the correct task counts. Report all nine scenarios in Table 4. Estimate and test the subgroup interaction at the genus level. Soften "only".
- **New experiment:** No.

### R40-13 — MINOR — Acceptance-limit counts rest on point estimates
- **Location:** Section 3.5 last paragraph ("Only 5 of 53 tasks met … VME ≤ 1.5% and ME ≤ 3%").
- **Evidence:** Per-task VME is estimated from small resistant counts. For VME ≤ 1.5% to be shown with 95% confidence, roughly 200 or more resistant isolates with zero or one error are needed. Most tasks have far fewer resistant isolates in the locked test (task_level_v2.csv, n_R).
- **Fix:** Report the number of tasks whose upper 95% (Clopper–Pearson or Wilson) bound meets each limit.
- **New experiment:** No.

### R40-14 — MINOR — The deviation range is misstated
- **Location:** Section 2.11 ("all deviations (D1–D14) are reproduced in the Supplementary Methods").
- **Evidence:** D15 exists (PREREGISTRATION line 76; Supplement) and is cited in Section 2.10.
- **Fix:** Change to "D1–D15".
- **New experiment:** No.

### R40-15 — MINOR — Real-data E9 interval asymmetry and median outside the CI are not explained
- **Location:** Section 3.4 paragraph 2.
- **Evidence:** Mean −2.78 with 95% CI [−4.52, −2.13]. The median, −2.10, lies outside the interval. This is a percentile bootstrap with 7 species clusters over families (see R40-9) and is driven by 31 estimates above 8 dilutions (maximum 18.7).
- **Fix:** Report a trimmed or Huber mean, or Winsorise at the panel range, and drop the CI or recompute it at task or genus level.
- **New experiment:** No.

## 4. Checklist against real_reviewer_patterns.md

| Pattern | Status | Comment |
|---|---|---|
| A1 censoring / breakpoint editions | Addressed | Explicit intervals, edition handling, A7 truth fix; but see R40-7 on mixed truth versions in the text and tables |
| A2 class imbalance / minority recall | Partly | VME and ME are reported, and bAcc is the primary metric; the per-task acceptance counts lack CIs (R40-13) |
| A3 phenotype heterogeneity | Partly | Platform shares reported but "method was not modelled"; the external set confounds the testing standard (66% EUCAST against 7%) |
| A4 per-class sample sizes in the main text | Partly | Table 1 gives counts; per-task resistant counts are only in the Supplement |
| B1 lineage structure | Partly | SNP-cluster-disjoint and one-per-cluster sensitivity analyses; 52% of locked-test isolates share a SNP cluster with training; SHAP shows lineage/co-resistance features |
| B2 leakage / duplicates | Partly | Genotype–antibiogram twins removed in a sensitivity analysis (13%); only 948 locked-test isolates are fully independent; the least-leaky contrast favours the rule (R40-11) |
| B3 site confounding | **Not resolved** | Laboratories are shared across genera, which invalidates genus independence (R40-1) |
| C1 external validation | Partly | External set exists but is confounded (standard, country, single submitters per genus); explicitly not a temporal test |
| C2 metrics beyond accuracy | Addressed | bAcc, VME/ME, ECE, two EA forms |
| C3 uncertainty | Partly | CIs everywhere, but the cluster unit is invalid (R40-1), there is pseudoreplication (R40-9), and there is no power statement (R40-4) |
| C4 split / CV / tuning documented | Addressed, with caveats | Documented, but the configuration asymmetry persists in the E2/S3 decomposition (R40-6) |
| C5 p ≫ n overfitting | Minor concern | Determinant features number in the tens to hundreds against at least 500 records; not a main issue |
| C6 multiple testing | **Not resolved** | Family F is post hoc and incomplete (R40-2) |
| D1 rule baseline | Addressed | AMRFinderPlus rule, but test-informed (revised after first results) |
| D2 trivial null | Addressed | Majority/modal baseline included; MIC models do not beat it on exact EA |
| D3 prior-method comparison | Partly | Nguyen-style multiclass, Lipworth-style linear interval; no head-to-head with published tools on the same data |
| E1 representativeness | Acknowledged | USA 78% (86% of training); limitations stated |
| E2 sampling bias | Acknowledged | Surveillance-programme dominance stated |
| E3 temporal drift | Acknowledged, not tested | The external set is explicitly not a drift test |
| F1 interpretability | Partly | SHAP drug-relevance shares; the planned comparison with published effects was not done (D6) |
| F2 overstated mechanism | **Not resolved** | "Mostly by unbalancing the training categories" (R40-6) and "only where straddling" (R40-12) overstate post hoc, interval-free analyses |
| F3 strain markers | Partly | 42% median drug-relevant SHAP share without the rule column; count of determinants ranks highly |
| G1 data deposited | Partly | Repository and Zenodo DOI placeholders unfilled |
| G2 tool / DB versions pinned | Addressed | AMRFinderPlus DB, AMR package commit, library versions given; six DB versions across splits acknowledged |
| G3 environment | Not assessed in depth | Versions listed |
| H1 TRIPOD-style reporting | Partly | Data flow present; the reader still faces a very long amendment history |
| H2 clinical claims | Mostly proportionate | Exploratory framing; "Censored MICs should be kept" is stronger than F1/F2 support (R40-2) |
| H3 literature | Addressed | — |
| H4 clarity / jargon | Weak | Dense; A1–A7, D1–D15, E1–E9, S1–S8, T1–T2, V1–V3, W0–W4 codes make the paper hard to follow |
| H5 figures | Not a statistical focus | — |

## 5. Numbers I recomputed from committed results

| Quantity | Text / Table 8 | Recomputed | Source |
|---|---|---|---|
| F1 discard penalty, locked (mean of genus means, t-CI, p) | 0.170 [0.056, 0.285], t p (unadj.) 0.012 | 0.1705 [0.0557, 0.2853], p 0.0124; task mean 0.1893, median 0.1653 | rescore_task_level.csv bacc_t05_v7 |
| F2 discard penalty, external | 0.153 [0.035, 0.272] | 0.1534 [0.0348, 0.2720], p 0.0209 | same |
| F3 AFT − rule, locked | −0.002 [−0.030, +0.026] | −0.0019 [−0.0298, +0.0260], p 0.867 | same |
| F6 interval − collapse exact EA, locked | −0.083 [−0.228, +0.061] | −0.0834 [−0.2276, +0.0608], p 0.197 | same, ea_exact_v7 |
| F8 AFT − constant exact EA, external | −0.243 [−0.446, −0.040] | −0.2432 [−0.4465, −0.0400], p 0.0276 | same |
| F7 abs-error advantage (≥ 50% right-censored, 208 families, 50 tasks) | 1.458 [0.883, 2.033] | 1.4581 [0.8829, 2.0332], p 0.0013 | w3_family_level.csv |
| F7 signed bias, interval / collapse | +0.10 [−0.54, +0.75] / −2.44 [−3.25, −1.64] | +0.103 [−0.539, +0.746] / −2.443 [−3.246, −1.640] | same |
| Holm over F (t-test) | as in Table 8 | Reproduced (F7 0.010, F1 0.087, F2 0.125, F8 0.138, F4 0.346, F5/F6 0.477, F3 0.867) | — |
| Holm over F (WCB p) | not reported | F7 0.0008, F1 0.015, F2 0.028, F8 0.157, others > 0.35 | Table 8 WCB column |
| Holm over F (sign-flip p) | not reported | all ≥ 0.25 | Table 8 sign-flip column |
| RQ2 AFT − reg_exact (Table 3) | +0.019, 30/19 | +0.0194, 30/19 under the original v2 truth; +0.0229, 29/19 under the corrected truth | task_level_v2.csv; rescore v7 |
| Test-access total | 2,838 | 2,838 rows | test_access_log.csv |
| Errors within ±1 dilution of breakpoint | 72% | 749/1,045 = 71.7% | error_analysis_aft_xgb_v2.json |
| Families with ≥ 50% right-censored carriers | not compared in the text | simulation 208/221 (94%); real 83/155 (54%) | w3 / e9_real family files |

## 6. Scores (1–10)

- Novelty: 4
- Rigour: 3
- Statistics: 3
- Reproducibility: 7
- Clarity: 4
- Journal fit: 5

## 7. Recommendation

**Reject** in its current form. A resubmission would need: (i) an inferential model that respects laboratories shared across genera; (ii) a family fixed and complete with respect to every claim; (iii) a simulation calibrated to the observed censoring regime and removed from hypothesis testing; (iv) the discard-penalty decomposition re-run with own-tuned configurations under the corrected truth; and (v) consistent corrected-truth numbers throughout.
