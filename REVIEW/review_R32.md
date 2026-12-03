# Review R32 — Statistician

Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (REVIEW/kit/manuscript.md, v3), Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy.

Reviewer role: statistician (units of analysis, clustering, seeds, CIs, test choice, multiplicity, effect sizes, power, forking paths, consistency with experiments/PREREGISTRATION.md). I followed REVIEW/kit/README.md access rules. I did not read STATE/, benchmark/, NEGATIVE_RESULTS.md, earlier reviews, responses or issue files. All numbers below were checked against committed results files or recomputed by me from them; scratch scripts are in /tmp/claude-0/r32/. I ran no test-set evaluation and wrote nothing to results/.

## 1. Summary of claims

1. Public NCBI genome–MIC data are mostly censored (58% of 417,895 records) and deposited categories disagree with 2026 re-interpretation in 2.8% of calls.
2. Discarding censored training records lowers locked-test bAcc by 0.187 (species-cluster CI 0.113–0.245). The authors say this also holds on external and "independent" isolates. In training CV, sample size explains 26% of the loss, laboratory mix explains none, and the rest comes from within-laboratory selection.
3. On real data an interval-censored likelihood does not change bAcc relative to collapse (+0.019, CI −0.002 to +0.043). Under synthetic re-censoring it helps only when censored readings straddle the breakpoint (+0.143). A registered test on real editions "confirmed equivalence elsewhere" but could not test the gain.
4. The likelihood lowers exact essential agreement, and no MIC model reliably beats the training mode on exact MICs.
5. In simulations, collapse understates determinant shifts by about two dilutions. The interval likelihood is more accurate there but biased under misspecification, and its advantage is not shown on re-censored real MICs.
6. No learner beats a corrected AMRFinderPlus rule, and the rule is better on "fully independent" isolates (−0.056).

The registered hypotheses RQ2 (bAcc) and RQ3 failed. The paper is open that the analyses carrying the title (A3–A6) were added afterwards. Its transparency is above average and the bookkeeping is good: every number I spot-checked matched the JSON/CSV outputs, and the test-access log totals 2,730 rows as stated. The problems are in the inference, not the bookkeeping.

## 2. Verification performed

- Abstract and Results numbers against results/statistics_v2.json, results/a3/statistics_a3.json, results/a4/statistics_a4.json, results/a5/statistics_a5.json and results/a6/statistics_a6.json. All quoted values matched: 0.187 [0.113, 0.245]; +0.019 [−0.002, 0.043]; +0.143 [0.065, 0.243] with p 0.0625; −0.001 [−0.011, 0.011]; 0.155 [0.109, 0.197]; −2.78 [−4.52, −2.13]; T1 +0.24/+0.61; T2 −0.68/−1.41; A5 +0.002 (90% CI −0.006 to 0.007); −0.056 [−0.097, −0.012]; and others.
- results/test_access_log.csv: 2,730 rows, and the reason counts match Section 2.11.
- Code read: scripts/a3_statistics.py (cluster_boot, compare), scripts/a4_statistics.py (species_level, S2), scripts/a3_traincv.py (E1/E2/E5 configuration reuse), src/bpdrift/experiment.py (inner_folds, tune).
- My own analyses: species means and weighting sensitivity (cov.py, indep.py); a coverage simulation of the two-stage percentile bootstrap with the real task-per-species structure (cov2.py); per-species test-submitter composition from data/splits/isolate_splits.csv and results/per_submitter_v2.csv; counts of contrasts across all statistics files.

## 3. Issues

### R32-1 (MAJOR) — The held-out-submitter design is weaker than described, and inference ignores test-submitter clustering
**Location:** 2.2, 2.5, 2.10, 3.2–3.5, Abstract ("testing on held-out submitters").
**Evidence:**
- **Name normalisation is incomplete.** In data/splits/isolate_splits.csv, the K. pneumoniae locked test contains 93 isolates from "j craig venter institute" while "jcvi" (the same institution) is a K. pneumoniae training group. The same pattern holds for FDA centres: Salmonella test is 2,655/3,937 FDA-CVM, with FDA-CFSAN and "FDA (unspecified centre)" in training; C. coli test is 182 "FDA (unspecified centre)" plus 32 FDA-CFSAN, with FDA-CVM in training. NARMS groups also fall on both sides. The authors' own alias rule (S7) merges these, so they know. Yet every primary analysis still uses the un-merged split and calls it "held-out submitters".
- **Some species have one test laboratory.** The locked test of S. aureus is a single submitter (Queensland Health, 262/262). A. baumannii is 85% JCVI (188/221). Across all tasks only 18 test submitters are scorable (results/per_submitter_v2.csv), and CDC and FDA-CFSAN contribute test isolates to 3–4 species each.
- **Clustering is crossed, not nested.** Submitter and species are crossed. The species-cluster bootstrap (scripts/a3_statistics.py `cluster_boot`) treats tasks within a species as exchangeable, and treats species as independent although they share test laboratories. Laboratory variance is large: the median within-task range of AFT bAcc across test submitters is 0.114, with a maximum of 0.519 (recomputed). The paper itself says it is larger than the method differences, but none of it enters the CIs.

**Why it matters:** The "held-out laboratory" generalisation claim has an effective sample size of a few laboratories per species, and in at least one species the "held-out" laboratory is the same institution as a training laboratory. The CIs are too narrow for any claim about new laboratories.

**Fix:**
1. Fit a crossed random-effects model (task-level difference ~ 1 + (1|species) + (1|test submitter)), or use a two-way cluster bootstrap over species and test submitters, for the primary contrasts.
2. Make the alias-merged "independent" subset the primary generalisation analysis.
3. Report the number of independent test laboratories per species in Table 1.
4. Stop describing the locked test as held-out laboratories for species with one test submitter.

**New experiment:** yes. At minimum a logged re-scoring by test submitter. A properly normalised re-split would be a new test evaluation and must be labelled as such.

### R32-2 (MAJOR) — No multiplicity control in the primary inference; headline secondary claims are selected from many tests
**Location:** 2.10, 2.12, 3.5, Discussion para 4, Conclusion.
**Evidence:**
- The registered protocol (Section 9) set α = 0.05 after Holm. Amendment A3, written after the v2 results, made unadjusted species-cluster CIs the primary inference. No family-wise or FDR control applies to them.
- I counted 435 cluster-bootstrap contrasts in statistics_a3.json, 235 in statistics_a4.json, 34 in statistics_a6.json and 3 in A5, plus 148 v2 comparisons.
- In S7 there are 80 learner-versus-rule bAcc contrasts (4 learners × 5 subsets × 2 test sets × 2 thresholds). Exactly 5 are "supported": the 4 "rule better" contrasts, all in locked_test|independent, and binary_harmonised_hier at tprev on locked_test|all.
- Both "findings" that the paper builds on ("rule better on fully independent isolates", Section 3.5 heading and Conclusion; "hierarchical classifier beat the rule at the training-prevalence threshold", Discussion) are drawn from this family. Neither replicates on the external set (independent: −0.003; tprev: +0.030, inconclusive).
- With 80 tests at a nominal 5%, and CIs that undercover (R32-8), about 4–6 "supported" results are expected under the global null.

**Why it matters:** These are textbook forking-path selections. They are presented as conclusions, one of them in a section heading and in the Conclusion.

**Fix:** Pre-specify families: RQ2/RQ4 on the main test sets, then each S7 subset family. Apply Holm or Benjamini–Hochberg to the cluster-bootstrap p-values (or Bonferroni-adjusted CIs) within each family. State how many contrasts were run and how many passed. Downgrade both claims to "exploratory, not replicated on the external set" and remove the rule claim from the Conclusion.
**New experiment:** no.

### R32-3 (MAJOR) — The inferential rule is applied selectively, depending on which result it gives
**Location:** Abstract; 3.3 para 4; 3.5 para 1; 3.8 para 3.
**Evidence:**
- **Exact EA, locked test.** AFT − censored-as-exact is −0.146, with species-cluster 95% CI **−0.252 to +0.006** (results/statistics_v2.json RQ2EA_locked_test). By the paper's own primary rule this is not supported. The text gives it only as "8/44 tasks; Holm p < 0.001" and builds on it ("the same model is less accurate on exactly measured MICs ... on held-out laboratories", Discussion). Two lines earlier, the interval-EA gain (+0.030, CI −0.004 to +0.057, Holm p = 0.002) is discounted *because* its cluster CI includes zero.
- **Deposited-label classifier.** AFT is "better" (+0.020, Holm p = 0.023), but its cluster CI is −0.005 to +0.050.
- **Abstract, "also on isolates independent of training in laboratory, project and lineage".** The S5 verdict for that contrast is "supported at task level only" (sign-flip p 0.0625; statistics_a4.json S7 locked_test|independent). The same holds for the external set (0.178, p 0.0625), human-only (p 0.0625) and broth-microdilution-only (5 species, p 0.0625). A4/S5 states that the text calls a contrast "supported" only if both criteria hold, for every Abstract contrast.

**Why it matters:** A pre-declared decision rule is valuable only if it is applied the same way in both directions.

**Fix:** Use the cluster CI (and S5 where declared) for every claim, in both directions. Rewrite the exact-EA locked-test statement as "lower in 44/52 tasks; species-cluster CI −0.252 to +0.006, not supported; supported on the external set". Drop "better" for the deposited classifier. Qualify the "independent isolates" clause in the Abstract as "task level only".
**New experiment:** no.

### R32-4 (MAJOR) — Training-CV experiments reuse configurations tuned on the same folds (winner's curse), which favours the arms that carry the claims
**Location:** 2.12 (E1, E2, E5, S3, S4); 3.2; 3.3.
**Evidence:**
- scripts/a3_traincv.py sets `pa = best(task, "aft_xgb")` for every arm of E1, E2 and E5. That configuration is the best of 12, selected by mean bAcc on `E.inner_folds(tr, 5)`, which is the same deterministic GroupKFold used again to evaluate E2/E5 (src/bpdrift/experiment.py lines 140–156).
- **E2/S3:** the "all records" arm is scored on the folds that selected its configuration, so it carries selection optimism. The exact-only and subsample arms run with a configuration tuned for a different n and composition. This inflates the 0.209 penalty and biases the 26% / 74% split.
- **S4 makes the size of this bias visible.** With the configuration tuned for the interval arm, interval − collapse = +0.028 (CI 0.006–0.049). With the configuration tuned for the collapse arm, it is +0.001. The sign of the "pattern consistent with" the mechanism is what selection optimism predicts. The config-swap swing (0.027) is as large as most method differences in the paper.
- **E5:** "NLL-selected − bAcc-tuned scale" on bAcc (−0.032) compares against a scale chosen *by bAcc on the same folds*. A difference in favour of the tuned scale is guaranteed, not a finding.
- **E1:** both treatments use the interval-tuned configuration, including σ, which E5 shows drives exact EA and bAcc.

**Why it matters:** The decomposition (Abstract, Discussion, Conclusion) and the mechanism experiments are presented as clean controlled comparisons. They are not.

**Fix:** Nested tuning: tune each arm (all, exact-only, each subsample type, interval, collapse) inside each outer fold, on inner folds that exclude the outer validation fold. Report the S4-style symmetric estimate (mean over both configurations) as the main real-data interval-vs-collapse effect. Remove the E5 bAcc contrast or recompute it in nested CV.
**New experiment:** yes (training data only).

### R32-5 (MAJOR) — A5: "equivalence confirmed" rests on 3 species, and the sensitivity analysis that contradicts it is not reported
**Location:** Abstract ("confirmed equivalence elsewhere"); 3.3 para 3; Conclusion ("the null side was confirmed"); Supplementary.
**Evidence** (results/a5/statistics_a5.json):
- **The registered H2 is fragile.** The eligibility rule left 22 tasks from 3 species (E. coli, K. pneumoniae, Salmonella), 40 cells. A percentile bootstrap that resamples 3 clusters has only 10 distinct species compositions; its 90% CI is not meaningful as an equivalence test.
- **The relaxation contradicts it.** Under the exploratory relaxation (D14), which has 37 tasks and 5 species and was added by the authors, H2 is **not** equivalent: mean +0.0086, 90% CI **+0.0004 to +0.0216** (upper bound beyond the ±0.02 margin, lower bound above 0). H3 becomes supported: ρ = 0.33, CI 0.07–0.75.
- **Selective reporting.** The manuscript reports only the relaxation's straddling-cell result (+0.087, 3 E. coli tasks). The Supplement reproduces D14 but not these two results.
- **Foreseeable power failure.** The design required ≥10 validation records per class in *every* submitter-grouped fold. With laboratory-grouped folds and minority shares near 5%, this should have been checked on cell counts before registration. No power or feasibility analysis was registered.
- The Discussion says the test "failed for lack of eligible cells rather than because the effect was absent". Untestable does not support presence any more than absence.

**Fix:**
1. Report the D14 H2 and H3 results next to the +0.087.
2. Replace "confirmed equivalence elsewhere" with "equivalent within ±0.02 in 22 tasks from 3 species; not equivalent when eligibility was relaxed (37 tasks, 5 species)".
3. Use a species-level t-interval or a random-effects TOST for 3–5 clusters.
4. Drop the "rather than because the effect was absent" clause.

**New experiment:** no.

### R32-6 (MODERATE) — The outcome of registered hypothesis E1-H1 is not reported
**Location:** 2.12 E1; 3.3.
**Evidence:**
- A3 registered E1-H1: "the interval likelihood's advantage over (b) grows with f and is larger for right than left censoring". The registered metrics include exact EA, MAE and bAcc.
- The registered dose-response analysis implemented in scripts/a3_statistics.py (Spearman of the exact-EA gain against realised censored fraction) went the **opposite** way on all sides: ρ = −0.24 (both), −0.30 (left), −0.29 (right), all p < 0.02 (statistics_a3.json E1.dose_response).
- results/A3_DECISION.md calls the outcome "SPLIT". The manuscript never names E1-H1 or its verdict; it presents only the favourable bAcc pieces.

**Fix:** State E1-H1 and its split verdict explicitly in 3.3 and Table 4, including the registered dose-response statistic.
**New experiment:** no.

### R32-7 (MAJOR) — The breakpoint-straddling "mechanism" is post hoc, partly tautological, below the paper's own evidence bar and unconfirmed, yet it heads Section 3.3 and drives a recommendation
**Location:** 3.3 heading and paras 2–3; Discussion para 2; practical recommendation 2; Abstract.
**Evidence:**
- **Post hoc.** S2 was registered in A4, after E1 had been run and inspected; A5's "Why" calls the mechanism "found post hoc on synthetic censoring".
- **Below the paper's own evidence bar.** The indeterminate-stratum gain is +0.143 (CI 0.065–0.243), but the species-level t-interval is −0.009 to +0.321 and the sign-flip p is 0.0625 (6 species; statistics_a4.json S2.indeterminate). By S5 this is "supported at task level only".
- **Different task sets in the two strata.** The strata contain different tasks (25 indeterminate vs 32 determinate) and different mixes of scenarios. Which tasks fall into the indeterminate stratum depends on where each task's resistant tail sits relative to the breakpoint, so task characteristics are confounded with the stratum.
- **Partly tautological.** With collapse coded as ">x → 2x" and 2x ≤ breakpoint, the collapse arm is *given* wrong susceptible labels for every such record by construction. The comparison shows that this specific coding mislabels, not that a censored likelihood is needed; ">x → a value above the breakpoint" or a simple indeterminate-exclusion rule would avoid the error.
- **Unconfirmed.** A5 could not test it (R32-5).

**Fix:**
1. Retitle 3.3 to describe the comparison rather than assert a mechanism.
2. Label S2 as exploratory throughout.
3. Add a "collapse with indeterminate records excluded" or "collapse above breakpoint" comparator in E1, so that the benefit attributable to the likelihood, as opposed to the coding, can be seen.
4. Make recommendation 2 conditional on future confirmation.

**New experiment:** optional, training data only (the additional comparator).

### R32-8 (MODERATE) — The species-level inference tools are poorly calibrated for 7 unbalanced clusters
**Location:** 2.10; S5 rule; scripts/a3_statistics.py `cluster_boot`; scripts/a4_statistics.py `species_level`.
**Evidence:**
- **Bootstrap undercoverage.** Tasks per species are 20, 15, 6, 5, 3, 2, 2. I simulated the two-stage percentile bootstrap with this structure under a true null, using between-species SD 0.02–0.10 and within SD 0.03–0.14. Coverage of the nominal 95% interval was 0.90–0.92 (/tmp/claude-0/r32/cov2.py; 500 replicates each). A4 itself lists "species-cluster percentile bootstrap with 4–7 clusters may under-cover" as a reason for the amendment, but the fix (S5) is applied only to Abstract/Conclusion contrasts.
- **Discrete sign-flip p.** The exact sign-flip test has a floor of 2/2^k: 0.0156 for 7 species, 0.031 for 6, **0.0625 for 5**, 0.125 for 4. Any contrast over 5 or fewer species (bmd_only, multi-submitter E7, E6 with 4 species) can never be "supported", whatever the data.
- **Zero-effect species cost resolution.** A species with an exactly zero difference halves the resolution. C. jejuni has drop-censored difference 0.000 (Campylobacter is rarely censored), which is why several drop-censored contrasts stop at p = 0.0625.
- **Verdicts contradict the reported t-intervals.** Several "supported" verdicts conflict with the species-level t-interval printed beside them. For example, S7 E4all locked tprev aft_xgb − linear_interval_hier is "supported" with t-CI −0.105 to +0.004, and S2 indeterminate with t-CI −0.009 to +0.321.

**Fix:** Use a random-effects meta-analysis over species with a Hartung–Knapp–Sidik–Jonkman or small-sample t correction (or a wild cluster bootstrap) as the primary inference. Report the species-weighted estimate next to the task-weighted one. State which contrasts are structurally untestable by the sign-flip rule.
**New experiment:** no.

### R32-9 (MODERATE) — The estimand was changed after results and is dominated by two species and by tiny tasks
**Location:** 2.10; 3.2; 3.5.
**Evidence:**
- **Registered effect size.** Section 9 registered the median paired difference. A3, written after the v1/v2 results, switched to the mean. For RQ2 the median is +0.0016 against a mean of +0.019; for the drop penalty the median is 0.154 against a mean of 0.187.
- **Two species dominate.** E. coli and K. pneumoniae supply 35 of 53 tasks. The mean of species means for the drop penalty is ≈0.144, against the task-weighted 0.187. Per-species values: A. baumannii 0.324, C. coli 0.022, C. jejuni 0.000, E. coli 0.187, K. pneumoniae 0.211, Salmonella 0.206, S. aureus 0.058.
- **Small tasks drive the rule result.** On the locked "independent" subset, 14 of 47 tasks have fewer than 10 isolates of one class (median 76 categorised isolates). The rule advantage is −0.056 unweighted, −0.033 weighted by categorised isolates, and −0.044 after excluding the 14 sparse tasks; the median is −0.016 (/tmp/claude-0/r32/indep.py).

**Fix:** Declare the estimand: a task-weighted population of species–drug pairs, or a species-weighted one. Report both, plus the registered median. For subset analyses, use isolate-weighted or precision-weighted estimates, or a minimum per-class count.
**New experiment:** no.

### R32-10 (MODERATE) — The determinant-shift inference uses the wrong unit and leans on simulations whose truth comes from the estimator under test
**Location:** 3.4; Abstract; Conclusion.
**Evidence:**
- **Wrong unit.** E9/S1b contrasts use determinant family as the unit (n = 155 real, 221 simulated) in a species-then-family bootstrap, which ignores that families in a task share isolates and submitters. A6 registered the *task* as the unit for the same contrasts. The two parts of Section 3.4 therefore use different units.
- **Uncertainty not carried over.** The per-family submitter bootstrap (200 resamples) is not propagated into the across-family CI.
- **Mean dominated by unidentified estimates.** The real-data mean (−2.78) depends on 31 interval estimates above 8 dilutions (maximum 18.7); the CI is very asymmetric (−4.52 to −2.13).
- **Circular truth.** "About two dilutions" comes from S1/T1, where β_true is itself a (ridge) interval-model fit with modal panel limits. The only design-agnostic check, T2 on re-censored real exact MICs, gives a collapse bias of −1.41 whose species-level t-interval includes 0 (−3.62 to +0.16, statistics_a6.json T2/right25/rc_ge_50), and no interval advantage (+0.14, CI −0.48 to +0.76).

**Fix:** Use the task as the unit throughout 3.4. Report medians as primary for the real-data contrast. Give the T2 result equal standing with S1/T1 in the Abstract ("≈1.4 dilutions on re-censored real MICs; not shown at species level").
**New experiment:** no.

### R32-11 (MODERATE) — A cascade of forking paths: the title rests on post hoc analyses
**Location:** Title, Abstract, 2.11, Conclusion; PREREGISTRATION.md A1–A6.
**Evidence:**
- **Six amendments.** A1, A3, A4 and A5 were triggered at least partly by a failed internal "benchmark gate" on novelty (PREREGISTRATION.md A3/A4/A5 "Why"), after RQ2 (bAcc) and RQ3 failed. Each added analyses conditional on earlier results.
- **What remains confirmatory.** Of the three title claims, only "susceptibility calls" (the drop penalty) is a registered RQ2 ablation. "Determinant effects" (A3/E9, A4/S1, A6) and "not exact-MIC prediction" (A3/E3) are post hoc. The test sets were evaluated 2,730 times.
- **Disclosure.** The paper discloses all this, to its credit, but the title and Abstract still state the post hoc results as established findings.

**Fix:** Retitle to signal a corrected exploratory re-analysis. Put a one-line "registered vs post hoc" label on every Abstract sentence. Report the A3–A6 results as hypothesis-generating.
**New experiment:** no. Confirmation would need a fresh data source.

### R32-12 (MODERATE) — The discard-penalty decomposition is over-interpreted
**Location:** 3.2 para 2; Discussion para 1 ("74% came from losing, within each laboratory, the isolates whose MICs lay beyond the panel"); Conclusion ("laboratory mix for none").
**Evidence:**
- **Order dependence.** The S3 decomposition (size 0.055, composition −0.001, within-submitter 0.155; statistics_a4.json S3) is sequential. Size is removed first and then composition. No alternative order or Shapley-type average is reported.
- **The remainder is not one mechanism.** The within-submitter remainder still contains class balance: 0.094 remains after per-submitter class matching, so about 0.06 of the 0.155 is class ratio. It also contains the change of label type from interval to exact. Attributing all of it to "isolates whose MICs lay beyond the panel" is an interpretation, not a measured quantity.
- **"Laboratory mix none" holds only for bAcc.** On interval EA, the composition term is −0.0104 (CI −0.024 to −0.001, sign-flip p 0.016), which is "supported".
- **The size share is weaker than its wording.** The size component itself (0.055) is "supported at task level only" (p 0.0625).

**Fix:** Report the decomposition under both orders. State the class-balance part separately. Restrict "laboratory mix none" to bAcc. Qualify the size share as task-level.
**New experiment:** no (all subsample arms exist; a second ordering needs a composition-first subsample, training data only).

### R32-13 (MINOR) — The RQ1 audit CI is reported despite D9
3.1 reports "2.8% (95% CI 2.7%–2.8%, records resampled; Deviation D9)". D9 admits this understates uncertainty. Replace it with an isolate- or submitter-cluster bootstrap (training/descriptive data, no test access), or drop the CI. No experiment.

### R32-14 (MINOR) — The independent-subset counts are ambiguous
"3,334 of the 7,924 locked-test and 3,126 external isolates" (3.5). results/a4/rescore_subsets.json gives 3,334 pooled over both sets, against denominators of 7,926 and 3,135 (pre-QC). Report the per-set counts, the per-task class counts, and use consistent denominators. No experiment.

### R32-15 (MINOR) — Wording error
3.3 para 2 says "Averaged over scenarios", but +0.109, +0.063 and +0.002 are single-scenario estimates (both 40%, right 25%, left 25%; results/a3/e1_contrasts.csv). No experiment.

### R32-16 (MINOR) — The non-inferiority estimand changed without a deviation entry
The protocol registered a one-sided 97.5% bootstrap CI of the *median*, Holm-adjusted. The manuscript uses a species-cluster CI of the *mean* (−0.002 to +0.032). Non-inferiority also fails at the training-prevalence threshold (−0.032, CI −0.085 to +0.001). The registered median version (lower bound 0.000) should be reported, and the operating point named as part of the claim. No experiment.

### R32-17 (MINOR) — Smaller points
- The RQ4 Holm family includes the trivially significant majority comparator, which slightly relaxes the adjustment for the others.
- SHAP summaries come from seed 0 only; stability across seeds is not shown (real_reviewer_patterns C3).
- There is no head-to-head comparison with externally published tools or models on these data (pattern D3); all comparators are the authors' reimplementations.
- Seed-to-seed SD of task bAcc is small (median 0.004 for aft_xgb), so seeds are not a concern, but tuning-sample variance is (see R32-4) and is not quantified.

No experiment.

## 4. Check against real_reviewer_patterns.md (statistical items)

| Pattern | Verdict | Notes |
|---|---|---|
| A1 (censoring and breakpoints) | Addressed | |
| B1 (lineage leakage) | Partly | Main split leaks institutions via name variants (R32-1) |
| C1 (external validation) | Partly | Few independent test labs per species (R32-1) |
| C2 (metrics) | Adequate | VME/ME, ECE, bAcc |
| C3 (uncertainty) | CIs present but undercover | Laboratory variance not propagated (R32-1, R32-8) |
| C4 (CV/tuning) | Specified | Tuning reuse biases the training-CV experiments (R32-4) |
| C6 (multiple testing) | Not addressed | For the primary inference or the 155-family determinant analysis (R32-2) |
| D1 (rule baseline) | Present | Test-informed rule coding is disclosed |
| D2 (null model) | Present (E3) | |
| D3 (published tools) | Missing | R32-17 |
| H (claims) | Overstated | Title and Abstract overstate post hoc results (R32-11) |

## 5. Why the count of MAJOR+MODERATE issues is high

There are 6 MAJOR and 6 MODERATE issues. Most do not change the direction of the one robust result: discarding censored records hurts. That result is, as the authors note, not new (Hammel et al., 2003). What these issues show is that almost every *novel* claim (the straddling mechanism, the 26/74 decomposition, A5 equivalence, the rule's advantage on independent isolates, the two-dilution bias) is either post hoc, biased by configuration reuse, below the paper's own species-level bar, or selected from many uncorrected tests.

## 6. Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 3 |
| Reproducibility | 7 (code, seeds, logs and per-seed results are committed and numbers match) |
| Clarity | 4 (dense, heavily caveated, hard to tell registered from post hoc results) |
| Journal fit | 6 |

## 7. Recommendation

**Reject** (resubmission possible as a clearly exploratory re-analysis). The robust result is not new. The new results do not survive the authors' own inferential rules once those rules are applied consistently, with multiplicity control, nested tuning and test-laboratory clustering. Fixing R32-1 and R32-4 needs new computation, and R32-1 may need a re-split that would be another test-set evaluation.
