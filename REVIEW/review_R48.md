# Review R48: statistics (manuscript v9)

Reviewer focus: units of analysis, seeds, intervals, choice of test and its assumptions, multiplicity, effect sizes, power, forking paths, agreement with the registered protocol and its amendments, and whether the numbers in the text match the committed results. I read REVIEW/kit (manuscript.md, supplementary.md, tables), experiments/PREREGISTRATION.md, scripts/genus_inference.py, scripts/a7_statistics.py, scripts/make_tables.py, and recomputed from results/a7/statistics_a7.json, results/a7/rescore_task_level.csv, results/a7/{sym,nested}/*.csv, results/a7/r45_descriptives.json, results/a7/w4_s2.json, results/manuscript_values.json and the stored per-seed predictions/metrics in results/runs_v2. I did not run any test-set evaluation.

## Summary of the statistical position

The paper reports one Holm "pass" (F7), which is a property of a simulation the authors designed, and no real-data contrast that survives its own rule. Most point estimates I recomputed agree with the results files (F1–F8 means, t-intervals and Holm p, the MDE numbers, the W1 shares, the W3 bands, the nested and symmetric CV contrasts, and the 90% intervals for F4 and F5). The problems are not transcription errors. They are in (i) how the sensitivity tests are coded, (ii) which claims are allowed to escape the correction family, (iii) the weighting the post hoc estimand gives to genera with almost no data, and (iv) the handling of seeds and folds. Several of these work in the direction of the narrative. Taken together, the abstract still carries two substantive real-data claims, "the likelihood lowered exact-MIC agreement" and "the learner fell below the rule on independent isolates". Neither is supported by the inferential standard the paper sets for itself.

## Findings

### R48-1 (FATAL): the design cannot confirm or refute the effects it now discusses, and the remaining substantive claims are unconfirmed post hoc subset results
- Inference rests on k = 6 genus means. With Holm over 8 contrasts, the minimum detectable effect at 80% power is 0.256 bAcc at step 1 and 0.249 at step 2. I recomputed both with a noncentral t, using the F1 genus SD of 0.109. The real-data contrasts of interest (AFT vs rule, AFT vs classifier, likelihood vs collapse) are of order 0.01–0.05. The exact sign-flip test, the most assumption-free test the paper uses, cannot reach a Holm-adjusted p below 0.25 by construction (2/64 × 8).
- Both test sets have been evaluated repeatedly: 2,846 logged task–method accesses (results/test_access_log.csv has 2,847 lines), plus unlogged re-scorings. The comparator rule and the hierarchical features were revised after the test results were seen. The family, the estimand (D15) and the genus clustering were all fixed after results were seen.
- results/manuscript_values.json alone holds 1,626 p-values and 1,034 interval bounds; 37% of the p-values are below 0.05.
- The result is a paper whose confirmatory machinery cannot establish anything at the effect sizes it discusses, and whose abstract-level real-data statements (R48-3, R48-4) come from unadjusted post hoc subsets of twice-seen test sets. The authors call these "hypotheses for confirmation". That is honest, but it leaves no established real-data result for a research article. Only new, independent data, or a held-out cohort never evaluated, can fix this.

### R48-2 (MAJOR): the "null-imposed" wild cluster bootstrap is coded with unrestricted residuals; correctly restricted, nothing passes Holm, the simulation contrast included
scripts/genus_inference.py builds the bootstrap from `u = g.values - mean` and compares |t\*| with |t_obs|. The comment and the protocol (W0) call this null-imposed, but centring at the estimate is the unrestricted (WCU) bootstrap. With few clusters, WCU is known to over-reject (MacKinnon and Webb). Under H0: μ = 0 in an intercept-only model, the restricted residuals are the genus means themselves. I enumerated all 6^6 Webb draws exactly:

| contrast | t-test p | reported WCB p (WCU) | WCU, exact enumeration | WCR, restricted |
|---|---|---|---|---|
| F1 discard, locked | 0.0124 | 0.0021 | 0.0021 | 0.0134 |
| F2 discard, external | 0.0209 | 0.0047 | 0.0055 | 0.0226 |
| F7 simulation | 0.0013 | <0.001 | 0.0000 | 0.0075 |
| F8 constant, external | 0.0276 | 0.0314 | 0.0317 | 0.0319 |
| F5 trainCV bAcc | 0.159 | 0.124 | 0.127 | 0.067 |

Holm-adjusted WCR p-values: F7 0.060, F1 0.094, F2 0.136, F8 0.160, and the rest higher. The sentence in Section 2.10 ("p was below 0.05 … for the simulation contrast and both discard contrasts under the wild cluster bootstrap") is therefore an artefact of the coding. With a correct restricted bootstrap no contrast passes, and F7 "passes" only under the parametric t-test. The text, Table 8 (wild_cluster_bootstrap_p column), results/A7_DECISION.md and r45_descriptives.json["holm"]["wcb"] all need correcting. The abstract's "only the simulation contrast passed" should say "under the t-test only".

### R48-3 (MAJOR): abstract and Discussion claims lie outside the correction family that is said to "cover the statements in the Abstract and Conclusion"
- Section 2.10 says the family F1–F8 covers the Abstract and Conclusion. Yet the Abstract states "the likelihood lowered agreement with exactly measured MICs", and the Discussion repeats it as fact.
- The family contrast for exactly this statement is F6 (locked test, interval − collapse, exact EA): −0.083, CI −0.228 to +0.061, Holm p 0.477, "not established".
- The supporting number in Section 3.3, −0.139 (CI −0.223 to −0.054), is the training-CV W2_sym contrast. It is not in the family and is unadjusted (t p 0.008). The external value (−0.171, p 0.019) is also unadjusted.
- By the paper's own rule the statement should read "not established on the locked test; lower in training CV and on the external set (unadjusted)". The same applies to the independent-subset rule result in the Abstract (R48-4), which is at least flagged "outside the correction family".
- A correction family that excludes the statements it was built to protect does not control error for those statements.

### R48-4 (MAJOR): the "independent isolates" deficit against the rule is a forked, fragile subset result, and its exact sign-flip p rests on a genus mean of −8 × 10⁻⁶
- **Forking.** The "independent" subset uses the extended alias rule introduced in amendment A7, after results were seen. statistics_a7.json holds 66 V1 contrasts at the corrected truth: 2 evaluation sets × 3 subsets × (4 bAcc contrasts × 2 thresholds + 3 EA contrasts). The −0.046 headline is one of them. On the larger independent external subset (2,290 isolates) the same contrast is −0.036 (CI −0.102 to +0.029), with Escherichia (+0.042) and Campylobacter (+0.020) in the opposite direction.
- **Size.** Per-task independent locked subsets range from 10 to 256 isolates, median 61 (rescore_task_level.csv). E. coli ceftazidime has 10, cefotaxime 11 and aztreonam 13, and these tasks enter the genus means with full weight.
- **Sign-flip p.** The "6 of 6 genera" and the "exact sign-flip p 0.031, the smallest attainable" depend on Staphylococcus = −8.06 × 10⁻⁶. That value is the average of +0.0020 (clindamycin, 0.5907 vs 0.5887) and −0.0020 (gentamicin, 0.9960 vs 0.9980), each a single-isolate-level difference. If this genus is treated as the tie it plainly is, the exact sign-flip p is 4/64 = 0.0625. The Discussion itself says "five of six genera … level with it in the sixth", which contradicts the "6 of 6" in Section 3.5.
- **Comparator.** The comparator rule was recoded after the first test results (Sections 2.7 and 3.5). A comparator tuned on the test set will look better on the hardest, most independent part of that test set.
- The paired independent-minus-related interaction (−0.041, p 0.012) is also post hoc. Its own sign-flip p is 0.0625 (r45_descriptives.json["rule"]["interaction"]["sf"]), which is not reported.

### R48-5 (MAJOR): the post hoc estimand (mean of genus means) gives full weight to genera that carry almost no information, and the conclusions are sensitive to it
- The registered effect size was the median over tasks (Section 9 of the protocol). It was replaced after results by the unweighted mean of six genus means (D15). Genera carry 2 to 20 tasks, and some carry almost no data on a metric.
- **Exact EA, Staphylococcus.** S. aureus clindamycin has no exactly measured locked-test MIC. S. aureus gentamicin has 2 (256 locked-test records, `lo == hi` in 2; results/runs_v2/Staphylococcus_aureus__gentamicin__aft_xgb/*/seed_0/predictions.parquet). Its exact EA is 0.5 for AFT and the collapse, and 1.0 for the constant. That one task therefore supplies 1/6 of F6 (value 0.0) and 1/6 of the locked-test F8 analogue (value −0.5).
- **Campylobacter.** Campylobacter tasks sit at bAcc ≈ 0.98–1.00 for every method, so this genus contributes ≈ 0 to most contrasts while inflating the between-genus SD.
- **Sensitivity of the estimand.** Task-weighted means differ materially from the genus means: F3 (AFT − rule) −0.012 vs −0.002; F6 −0.143 vs −0.083; F1 0.189 vs 0.170. The abstract's "matching it" (AFT vs rule) is partly a product of giving Salmonella's +0.046 (6 tasks) the same weight as Escherichia's −0.033 (20 tasks).
- **Request.** A precision-weighted analysis (for example a mixed model with genus and task random effects and task-level sampling variances from the isolate bootstrap). Alternatively, report the estimand both ways for every F contrast, and exclude genus–metric cells with fewer than about 30 evaluable records.

### R48-6 (MODERATE): power and MDE statements are post hoc and partly incorrect
- The MDE is computed from the observed SD of the contrast it is used to interpret (post hoc power).
- "An effect of this size was below the minimum detectable effect" (Section 3.2) is true only against the Holm MDE. The observed 0.170 exceeds the unadjusted MDE (0.157), and F1 sits at Holm step 2 (MDE 0.249), not step 1 (0.256).
- "Most contrasts are reported as not established for lack of power" is wrong for F3–F5. Their genus SDs are 0.027, 0.024 and 0.022, giving unadjusted MDEs of 0.038, 0.034 and 0.032. Their 95% intervals (for example F3 −0.030 to +0.026) are informative: they exclude effects beyond about ±0.03–0.045.
- Report per-contrast MDEs, and state which effect sizes each interval rules out. Do not use a single power statement borrowed from F1.

### R48-7 (MODERATE): seed and tuning variability is not propagated, the Methods misdescribe the seed aggregation, and Table S2 points fall outside their own CIs
- Methods 2.8 say "metrics were averaged over seeds". The corrected analyses do something else. scripts/a7_rescore.py line 73 and score_preds in a7_statistics.py average the 10 seeds' probabilities and score that 10-model ensemble once.
- Table S2 (make_tables.s2_pertask) gives mean-of-seed metrics on the superseded truth (task_level_v2.csv), but takes its CIs from task_ci_v2.csv, which comes from ensemble predictions. As a result the AFT point lies outside its own 95% CI in 2 tasks: S. aureus gentamicin 0.946 vs CI 0.990–1.000, and Salmonella amoxicillin–clavulanate 0.821 vs 0.872–0.913.
- Per-seed variability is large. For S. aureus gentamicin the seeds' locked-test bAcc ranges from 0.853 to 0.996 (runs_v2 metrics.json).
- Ensembling 10 refits favours stochastic learners against the deterministic rule. On the same truth, the per-task ensemble gain for AFT is up to 0.071, and the genus-level AFT − rule moves from −0.0077 (S2 values) to −0.002 (ensemble).
- Configuration sampling is seeded by method name, so each method draws different random configurations. The paper itself shows that the choice of configuration moved the likelihood gain from +0.028 to +0.001. Neither tuning noise nor seed noise enters any interval.

### R48-8 (MODERATE): training-CV contrasts average folds of wildly different size without weights
- The submitter-grouped folds are highly unbalanced. In results/a7/sym, 43 of 259 folds have fewer than 30 validation records. 54 fold-level exact-EA values rest on fewer than 10 exact records, and 20 on 2 or fewer. Example: A. baumannii amikacin folds 2–4 validate on 4, 2 and 1 records, and the 1-record fold scores exact EA 0 or 1.
- Task metrics are unweighted fold means (a7_statistics.py, W2 block).
- Weighting folds by validation size changes F5 from +0.015 (CI −0.008 to +0.038) to +0.020 (CI −0.023 to +0.063). That moves the point to the equivalence margin and roughly doubles the interval, so the "gains of that size remain compatible" statement becomes considerably weaker. Exact EA changes from −0.139 to −0.172.
- The protocol should have pooled validation predictions across folds, or weighted by fold size.

### R48-9 (MODERATE): comparator inconsistency in the threshold sensitivity and the lab bootstrap
- In Section 3.2, AFT minus the CLSI 2026 classifier at the registered threshold (F4, +0.020) uses the classifier refitted on corrected labels (V2, runs_a7).
- The training-prevalence result in the same sentence (−0.035, CI −0.076 to +0.006) comes from V1, which re-scores the pre-refit classifier in runs_v2. The two are different comparators: V1 gives +0.0188 at threshold 0.5, against V2's +0.0204. So the claim "non-inferior at the registered threshold but not at the training-prevalence threshold" (Section 3.5) compares two different models.
- The lab-clustered bootstrap (V3_labboot) also uses the pre-refit classifier. Its F4 interval (+0.0007 to +0.047) excludes zero and is not reported, although the F1 interval from the same run is.

### R48-10 (MODERATE): numbers in the text do not match the table they cite, and three inference frameworks are mixed
- Section 3.3 gives the re-censoring results with "(Figure 3A, Table 4)": right censoring at 25%, +0.056 (CI −0.013 to +0.124), with "no interval excluded zero". Table 4 gives +0.063 [+0.014, +0.124] for the same contrast, an interval that excludes zero. The text values come from W4S2 (corrected truth, genus t). The table is the A3 species-cluster bootstrap on the superseded truth.
- Table 4 (species-cluster bootstrap), Table 6 and Section 3.6 ("species-level interval, 4 species"), and the Wilcoxon results kept in the Supplement use different units and tests from the genus-t framework that is said to govern every statement.
- Each table needs to state its unit of inference and truth version, and the cited numbers must match the cited table.

### R48-11 (MODERATE): the abstract misstates the outcome of the registered decision rule, and the registered analysis has been replaced item by item
- The protocol's RQ2 counted as supported if the AFT beat both collapse comparators on bAcc **or** interval-aware EA. Section 3.3 concedes that this rule was "formally met in the original analysis". In v1, RQ3 was also supported for EUCAST 2026 → CLSI 2026 (protocol A1 "What was seen").
- The Abstract nevertheless says the registered hypotheses "were not supported". The Introduction qualifies this "on balanced accuracy"; the Abstract does not.
- Every element of Section 9 of the protocol has since been replaced: Wilcoxon → genus t, median → mean of genus means, bootstrap over tasks → t-interval, rank-biserial dropped (D10). The non-inferiority test was registered as a one-sided 97.5% bootstrap CI of the median, but is now judged with a 90% genus t-interval, which is the less stringent level. The conclusion survives at 97.5% (lower bound −0.004), but the deviation should be stated.
- A table comparing registered and reported analyses side by side is needed.

### R48-12 (MODERATE): the correction family was assembled after results, with the evaluation set chosen per contrast
- The family was fixed after all but F7 had been seen (Section 2.10). It mixes evaluation sets per contrast: F6 on the locked test (p 0.197), but F8 on the external set (p 0.028; the locked-test analogue is −0.074, p 0.59). F5 is training CV.
- F7 cannot fail. Including it changes no adjusted p-value of the real contrasts (Holm at step 2 multiplies by 7 either way), but it lets the paper say a family member "passed".
- Either pre-specify the evaluation set by rule, apply the same contrasts to both sets, or report the family on both sets.

### R48-13 (MINOR): genus-t assumptions and the lab bootstrap
- With 6 clusters, the t-interval relies on approximately normal, equal-variance genus means. The genus means are based on 2 to 20 tasks and are visibly heteroscedastic.
- The two-stage laboratory bootstrap is described as "similar". In fact it is narrower (0.081–0.243 vs 0.056–0.285), which is what one expects when 6 clusters are resampled. It is degenerate for Staphylococcus on the locked test (1 laboratory) and for Campylobacter and Salmonella on the external set (1 laboratory each).

### R48-14 (MINOR): error rates and acceptance counts have no uncertainty and stay on the superseded truth
- Pooled VME (AFT 0.077 vs rule 0.036) and ME, and the "5 vs 8 tasks meeting acceptance limits", are given without intervals and on the superseded truth (Table 2). This is pattern C3 (every metric needs an interval) and A2 (resistant-class recall) of real_reviewer_patterns.md.
- The per-task isolate-bootstrap CI is given only for AFT, and its aggregation does not match (R48-7).
- VME is the clinically decisive metric. It can be re-scored from stored predictions without new test access.

### R48-15 (MINOR): the simulation contrast conditions on a post-treatment variable
- F7 restricts to families with at least 50% of carriers right-censored, a share that depends on the drawn shift. This selects large shifts, so the contrast is inflated by construction. The bands show a gap of 0.27 dilutions for shifts up to 4, against 2.60 for 6 or more.
- The headline 1.46 should be presented as design-conditional, and the shift-banded results should be given equal prominence.

### R48-16 (MINOR): task-level correlations treated as independent; determinant associations uncorrected
- Spearman ρ values (0.42, 0.19, −0.29/−0.30/−0.24, 0.01 with p = 0.95, 0.22) are computed over correlated tasks within the same genera, without clustering. They are given with p-values or without intervals.
- The 155 determinant-family shift estimates come with bootstrap intervals but no multiplicity statement (pattern C6). The paper does not make per-family claims, but this should be said.

## Checks that passed
I reproduced the following from the committed results files:
- F1–F8 means, t-intervals, t p and Holm p (Table 8).
- MDE 0.157 and 0.256.
- F4 and F5 90% intervals (+0.001 to +0.040; −0.003 to +0.033).
- Independent-subset and interaction values (−0.046 and −0.041), related +0.001, and external values (−0.036, −0.042).
- W1 shares (24/8/21 tasks; 50/26/25%; ρ 0.42 and 0.19), and "22 of 53 tasks" (w1small).
- W3 bias and band values (−2.44, +0.10, −3.40; +0.17, −0.71; 0.27 and 2.60).
- W2 symmetric and nested values (−0.139, −0.267, +0.011, −0.130, 0.154).
- Lab bootstrap 0.081–0.243.
- 2,846 accesses.
- The cross-genus laboratory overlap (12 of 50 groups, 77%).

## Recommendation
**Reject.** These are statistical grounds, and I do not doubt the authors' candour, which is unusual and welcome. They are the following.
- After the correction the paper itself defines, no real-data contrast is established. The one "supported" contrast is a simulation property. Once the wild cluster bootstrap is implemented as the protocol describes (restricted residuals), not even that contrast passes Holm under two of the three tests.
- With six genera, the design's minimum detectable effect (about 0.25 bAcc) is five to ten times the effects the paper discusses. The design therefore cannot confirm or refute them.
- The two substantive real-data statements that remain in the Abstract lie outside the correction family, contradicting Section 2.10. One rests on a training-CV contrast whose family counterpart is null. The other rests on an amendment-defined subset of a twice-seen test set, with a comparator recoded after test results and an exact p-value that hinges on a genus mean of −8 × 10⁻⁶.
- Seed handling, fold weighting and genus weighting each move key numbers by amounts comparable to the effects discussed, and none of these sources of variance enters an interval.

A resubmission would need an independent confirmation cohort (or a held-out set never evaluated), a correctly specified and precision-weighted inference, and an Abstract limited to contrasts that survive it.
