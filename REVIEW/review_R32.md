# Review R32: statistician

**Manuscript:** "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (v3), Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy.

**Scope:** I followed REVIEW/kit/README.md. I read the manuscript, the tables, experiments/PREREGISTRATION.md (protocol, D1–D14, A1–A6) and the relevant scripts. I recomputed key numbers from results/statistics_v2.json, results/a3/statistics_a3.json, results/a4/statistics_a4.json, results/a5/statistics_a5.json, results/a6/statistics_a6.json, results/a3/rescore_task_level.csv, results/a4/rescore_task_level.csv, results/a3/e1/*.csv and results/raw_results_v2.csv. I ran no release evaluation and touched no test set beyond the stored, committed results. My recomputation scripts are in the scratchpad and are not part of the submission.

## Summary assessment

The registered core finding holds up under every check I ran. Discarding censored training records costs about 0.19 balanced accuracy (bAcc). The species-level t-interval is wide but excludes zero (0.033 to 0.254), and the effect survives the twin, independent-isolate, novel-genotype and broth-microdilution subsets. Most numbers in the text match the results files exactly: E2, S1, S1b, S2, S3, S4, E5, E9, A5 and A6 all match to the reported precision.

The problems are in the inference built around that finding. First, the main mechanistic headline (+0.143 when censored readings straddle the breakpoint) is largely built in by the synthetic design. Second, primary and secondary inference are switched selectively from claim to claim. Third, the species-cluster machinery with 4–7 clusters is miscalibrated in both directions. Fourth, the six amendments produced several hundred contrasts with no multiplicity control, from which the text quotes selected positives. None of these is fatal to the registered result, but the abstract and conclusion currently say more than the statistics support.

## Major issues

### R32-1 (MAJOR). The straddling-breakpoint gain is mostly a design artefact
- **Location:** Abstract ("+0.143; species-level p 0.062"), Section 3.3, Figure 3A, Conclusion, A4/S2.
- **Evidence:** In E1, a fold is "indeterminate" when the synthetic right limit U lies below the susceptible breakpoint. The training data are then all exact values ≤ U plus ">U" readings. The collapse maps ">U" to 2U ≤ S, so every collapsed training label is susceptible. The collapse model has no non-susceptible example and must behave as a constant predictor. The same holds mirror-wise for left censoring. I recomputed this from results/a3/e1/*.csv using the kS/U/L logic of scripts/a4_statistics.py:
  - In the 325 indeterminate fold-scenarios, collapse bAcc had a median of 0.500 and an interquartile range of 0.500–0.500.
  - 61% of these folds were exactly 0.5, and 69% were ≤ 0.52.
  - Discarding censored records and censored-as-exact regression were also at 0.500.
  - The interval model reached a median of 0.614.

  The +0.143 is therefore the interval model against a degenerate classifier, which the design guarantees. It does not show that the likelihood "helps" in any setting found in real data. In real data the median indeterminate share is 0.015% (S4 median 0.00015), and A5 could not test the gain at all.

  The claim that the gain occurs "only when" readings straddle is a comparison between strata. The strata also differ in tasks (25 vs 32) and in scenarios, and no interaction test is reported. Under the authors' own S5 rule the indeterminate gain is "supported at task level only" (sign-flip p 0.0625; species t-CI −0.009 to +0.321).
- **Why it matters:** This is the result that the title-level message and the practical recommendation rest on. Presented as an empirical discovery, it overstates what was learned.
- **Fix:**
  - Report collapse bAcc and majority-predictor bAcc in both strata (Table 4 and Figure 3A).
  - State plainly that in indeterminate folds the collapse has no positive training labels by construction.
  - Recast the S2 result as a demonstration of a known mechanical property, not evidence of a benefit.
  - Report the within-task stratum interaction (indeterminate − determinate) with species-level inference.
  - Remove "+0.143" from the Abstract or attach its CI and the "task level only" label.
- **New experiment:** No (re-analysis of committed E1 output).

### R32-2 (MAJOR). Primary and secondary inference are used selectively
- **Location:** Sections 3.3, 3.5 and 3.7, the Discussion, the Conclusion, and Tables 3, 5 and S6.
- **Evidence:** Section 2.10 says a difference is "supported only when [the species-cluster] interval excludes zero" and that Wilcoxon/Holm results are secondary and anti-conservative. The text does not apply this rule consistently:
  - **AFT vs deposited-label classifier.** Section 3.5 says the AFT model "was better than ... the classifier trained on deposited labels (+0.020, Holm p = 0.023)". The species-cluster CI is −0.005 to +0.050 (Table 5), so this is not supported.
  - **VME vs rule.** "its per-task VME exceeded the rule's by 0.052 (Holm p = 0.002)". The species-cluster CI is −0.009 to +0.110 (Table S6) and −0.010 to +0.111 (E4). The Discussion's "the learners' VME excess over the rule was no longer shown" implies the excess was shown at 0.5. Under the primary rule it never was.
  - **Exact EA on the locked test.** "with exact EA the difference was −0.146 (8/44 tasks; Holm p < 0.001)". The species-cluster CI is −0.252 to +0.006, and also −0.255 to +0.012 against the exactified AFT (Table 3). Yet the interval-EA gain (+0.030, CI −0.004 to +0.057) is set aside in the next sentence precisely because "the cluster interval ... includes zero". Same rule, opposite treatment.
  - **Hierarchical features.** Section 3.7 is headed "helped every learner", although all four locked-test species-cluster CIs include zero.
  - **"No learner beat the rule."** The Conclusion and Abstract say "No learner was shown to beat a corrected AMRFinderPlus rule". At the training-prevalence threshold the hierarchical binary classifier beat the rule: +0.028, CI +0.006 to +0.056, sign-flip p 0.047, labelled "supported" by S5 in statistics_a4.json. The Discussion reports this result, so the Conclusion contradicts the paper's own Results.
- **Why it matters:** Readers cannot tell which claims meet the paper's own evidential standard, and the switching runs in the direction of the narrative.
- **Fix:**
  - Apply one rule throughout. Call a difference "supported" only under the primary (cluster) inference, and report the Wilcoxon results in tables only.
  - Rewrite the sentences listed above. Where locked-test evidence for the exact-EA loss is weak, rely on the external-set and training-CV evidence (CI −0.285 to −0.057; S4 −0.154).
  - Qualify the Conclusion's statement about the rule.
- **New experiment:** No.

### R32-3 (MAJOR). Species-level inference with 4–7 clusters is miscalibrated in both directions
- **Location:** Section 2.10, every species-cluster CI, S5, Table 4.
- **Evidence:**
  1. **The bootstrap under-covers.** The percentile two-stage bootstrap with 7 clusters, two of which have only 2 tasks, is known to under-cover. A4 conceded this, but the bootstrap stayed primary. I simulated the actual cluster sizes (5, 3, 2, 20, 15, 6, 2 tasks), using normal species and task effects and 600 replicates of 2,000 resamples. Nominal 95% coverage was 0.977, 0.958, 0.922 and 0.892 as the ratio of between-species SD to within-species SD rose from 0 to 1. The species t-interval held 0.95–0.96. Observed ratios are in that range: discard penalty 0.12/0.14, reg-exact-minus-majority EA 0.13/0.22.
  2. **Several "supported" claims lose support under species t-intervals.** I recomputed these from the task-level CSVs:

     | Contrast | Bootstrap CI | Species t-CI |
     |---|---|---|
     | Hierarchical classifier − rule, training-prevalence threshold | +0.005 to +0.056 | −0.003 to +0.044 |
     | Hierarchical AFT − hierarchical classifier, training-prevalence threshold | −0.049 to −0.001 | −0.040 to +0.006 |
     | AFT − constant, exact EA, external set (text: "fell short of") | excludes 0 | −0.346 to +0.009 |
     | AFT − multiclass, bAcc | +0.003 to +0.068 | −0.038 to +0.125 (driven by S. aureus, 2 tasks, +0.24) |
     | E6 CLSI 2020, 4 species | supported | not reported |
     | S1b collapse attenuation | −4.52 to −2.13 | −5.95 to −0.74 |
     | A6 T2 collapse bias | −3.16 to −0.65 | −3.62 to +0.16 |

     For E6, with 4 species, a valid 95% interval cannot rest on a percentile bootstrap.
  3. **The sign-flip test has hard floors.** The exact sign-flip over k species means has a minimum two-sided p of 2/2^k: 0.0156 for 7 species, 0.031 for 6, 0.0625 for 5 and 0.125 for 4. With ≤5 species the S5 "supported" criterion cannot be met at all: the E7 multi-submitter analysis, the broth-microdilution subsets, E6 and A5. Reported values such as "p 0.031" and "p 0.016" simply mean that every species had the same sign. A species whose difference is exactly 0 (C. jejuni in several contrasts, apparently identical predictions) changes p without carrying any information. C. coli and C. jejuni share submitters (NARMS) and drug panels, so treating them as independent clusters is generous.
  4. **Some bounds sit within Monte Carlo error.** Several "supported" bounds lie within ±0.003 of zero: E3 reg-exact-hier lower bound 0.000; reg-exact lower bound 0.003; −0.001 upper bounds. My re-run with a different seed moved the reg-exact lower bound from 0.003 to 0.001.
- **Why it matters:** The verdict labels that structure the whole Results section are unreliable near the decision boundary. Most of the claims affected are secondary, but several feature in the Discussion.
- **Fix:**
  - Use species-level t-intervals, a wild cluster bootstrap, or a linear mixed model (species and task random effects, task-level SEs from the registered isolate bootstrap) as the primary inference.
  - State the sign-flip floors explicitly.
  - Report the Monte Carlo SE of the CI bounds and treat bounds within it as inconclusive.
  - Merge or justify the separate Campylobacter clusters.
  - Do not label 4–5-species contrasts as "supported".
- **New experiment:** No.

### R32-4 (MAJOR). Multiplicity and forking paths across amendments A1–A6 and D1–D14
- **Location:** Sections 2.10–2.12, 3.3–3.6, the Discussion, Table 4.
- **Evidence:**
  - **Volume of contrasts.** I counted 707 species-cluster contrasts with verdicts in the A3–A6 statistics files, 279 of them "supported". E1 alone has 243. This is on top of the v2 Holm families. About 300 test-set contrasts came from the re-scorings E3/E4/E6/E7/S7 (5 subsets × 2 thresholds × 7 contrasts × 2 sets for S7 alone).
  - **No multiplicity control.** The primary inference has no family-wise or false-discovery control. The Holm families apply only to the secondary Wilcoxon tests.
  - **How the amendments arose.** Section 2.11 states that A1, A3, A4 and A5 were triggered by failed internal novelty gates after RQ2b and RQ3 failed. A3 also replaced the registered primary inference (median, Wilcoxon/Holm) after the v2 test results were known.
  - **Positives quoted.** The text features selected positives from the large contrast sets:
    - the E1 best scenario (+0.109, two-sided 40%);
    - the hierarchical classifier at the training-prevalence threshold (+0.028), which the Discussion turns into "the operating point mattered as much as the learner";
    - E6 CLSI 2020 (+0.042, 4 species);
    - the independent-subset reversal.

    The many null or opposite contrasts beside them get far less space.
  - **Only one Abstract claim is confirmatory.** It is the RQ2 discard comparison. Everything else in the Abstract is post hoc relative to the original protocol.
- **Why it matters:** With this many correlated contrasts and data-dependent amendment choices, isolated "supported" results are expected by chance, and the reader cannot recover how many were looked at.
- **Fix:**
  - Add a contrast ledger to the Supplement: the number of contrasts per amendment, the number supported, and the number expected under the null.
  - Declare a short list of confirmatory claims and apply Holm or Benjamini–Hochberg control to the primary inference within each amendment family.
  - Label every Abstract sentence as registered/confirmatory or post hoc/exploratory.
  - Move operating-point and subset "wins" to descriptive status unless they survive adjustment.
- **New experiment:** No.

## Moderate issues

### R32-5 (MODERATE). The Abstract misstates nulls and equivalence
- **"Did not change balanced accuracy."** The Abstract says the likelihood "did not change balanced accuracy relative to collapsing (+0.019, CI −0.002 to +0.043)". The 90% CI is +0.001 to +0.039, so equivalence within ±0.02 is not shown, and the Discussion itself says "a difference neither shown nor excluded".
- **"Confirmed equivalence elsewhere."** The A5 equivalence (A5-H2) rests on 22 tasks in 3 species. Under the broader D14 eligibility (37 tasks, 5 species) the same comparison was inconclusive: 90% CI +0.0004 to +0.0216 (statistics_a5.json). The species-level t-interval with 3 species does fall within the margin, but the generalisation is fragile.
- **"Also on isolates independent of training."** The independent-isolate discard result (0.175) and the external-set discard result (0.178) are both "supported at task level only" under S5 (sign-flip p 0.0625). The Abstract does not say so.
- **The +0.143.** It appears without its CI and without the task-level-only label.
- **Fix:** Reword these sentences to match the registered labels. No new experiment.

### R32-6 (MODERATE). The registered effect size was replaced, and the registered decision rule inflates α
- **Effect size.** The protocol (§9) registered the median paired difference with a bootstrap CI plus a rank-biserial correlation. The text reports means. For the central RQ2b comparisons the medians are +0.002 and 0.000, against means of +0.019 and +0.012 (Tables 3 and 5), so a few tasks drive the mean (A. baumannii species mean +0.062).
- **Decision rule.** The registered RQ2 rule counts support on either bAcc or interval-aware EA. That doubles the chance of a false "met" without adjustment. Moreover, the interval-EA "Holm" family in statistics_v2.json has 6 members, not the registered 3.
- **Fix:** Report medians (or Hodges–Lehmann estimates) next to means in the text. State that the "formally met" verdict comes from an α-inflated rule. No new experiment.

### R32-7 (MODERATE). Hyperparameter-search variance is not propagated
- **Evidence:**
  - Seeds 0–9 vary only the refit. The median per-task seed SD of bAcc is 0.003–0.008 (raw_results_v2.csv), and the linear models and the rule have zero seed variance.
  - The 12-configuration random search is drawn once per method and task, seeded by name, and is never replicated.
  - S4 shows that the configuration choice alone moves the interval-minus-collapse contrast from +0.028 (AFT configuration) to +0.001 (collapse configuration). That swing exceeds the RQ2b effect.
  - All training-CV experiments (E1–E9, S1–S4, A5, A6) use seed 0 only.
- **Fix:** Repeat tuning with several search seeds on training CV for the RQ2b contrast and E1/S2. Report the between-search-seed variance and include it in the CIs. Do not re-evaluate on the test sets.
- **New experiment:** Yes (training data only).

### R32-8 (MODERATE). Unit of analysis and weighting
- **Unequal precision.** Tasks enter with equal weight despite very different precision. In the locked-test independent subset, tasks have 11–256 categorised isolates; 9 tasks have fewer than 10 non-susceptible and 6 fewer than 10 susceptible isolates.
- **Shared isolates.** Tasks within a species share isolates: the same E. coli isolate appears in up to 20 tasks.
- **Unit inconsistency.** E9 and S1 use the determinant family as the unit (155 and 221 families; Wilcoxon and win counts over families), which contradicts "the task was the unit of analysis" (Section 2.10). A6 does use tasks.
- **Estimand.** The point estimate is a task-weighted mean, with E. coli plus K. pneumoniae carrying 66% of the weight. The S5 analysis estimates a species-weighted mean. Examples: AFT − multiclass 0.027 vs 0.044; A6 T1 0.94 vs 0.84.
- **Fix:** Declare the estimand. Fit a hierarchical model with known within-task variances (the per-task isolate-bootstrap SEs already exist; Table S2). Aggregate E9 and S1 to the task level. No new experiment.

### R32-9 (MODERATE). No precision or power planning, and the margins are unjustified
- **Margins.** The ±0.02 bAcc and ±0.05 EA equivalence margins, and the 0.25-dilution margin in the A6 JSON, were fixed in A3, after the v2 results were seen. None is linked to clinical consequences (for example, extra VMEs per 1,000 isolates).
- **Precision.** The achievable species-level 95% half-width for bAcc contrasts is about 0.02–0.03, so "inconclusive" was the expected outcome for most contrasts. The observed RQ2b mean (+0.019) sits at the margin.
- **A5 feasibility.** A5's registered eligibility rule left 0 of 9 straddling cells testable. Those per-fold class counts are training-only and could have been checked before registration.
- **Fix:** Add a precision analysis (minimum detectable effect at the species level), justify the margins in clinical terms, and report the A5 feasibility failure as a design error, not only as a limitation. No new experiment.

### R32-10 (MODERATE). Test-set access accounting
- **Mixed units.** "2,730 task–method accesses" matches the 2,730 rows of results/test_access_log.csv, but the units are mixed. The 3 "A3 re-scoring" and 2 "A4 re-scoring" rows each cover all 53 tasks × 12–21 methods × both test sets.
- **Unlogged analyses.** Analyses of stored test predictions before A4 were not logged: the error analysis that motivated A1, the subgroup and per-submitter analyses, PH1/PH2.
- **Late subset definition.** The "independent" subset relies on an alias rule written during review after results were known.
- **Fix:** Report accesses in one unit (task × method × set evaluations), list each analysis that touched test predictions together with the decision it preceded, and report the number of test-set contrasts examined (about 300 or more). No new experiment.

## Minor issues

- **R32-11.** The registered E1-H1 ("advantage grows with f") has no stated verdict. The registered dose-response analysis in scripts/a3_statistics.py uses exact EA and has the opposite sign (ρ −0.24 to −0.30; the authors' own A3_DECISION calls it "SPLIT"). The text instead cites the best bAcc scenario (+0.109). State the E1-H1 and E1-H2 verdicts.
- **R32-12.** The claim that learner-versus-rule depends on leakage is argued from separate significance tests in the full and independent subsets. I computed the interaction on the same tasks (independent minus full, AFT − rule):
  - Locked test: −0.036 (cluster CI −0.058 to −0.015; species t −0.058 to −0.013). The claim holds here.
  - External set: −0.005 (−0.018 to +0.003).

  Report the interaction directly.
- **R32-13.** The RQ1 audit CI (2.7%–2.8%) resamples records and is, by the authors' own D9, invalid for clustered data. Cluster by submitter or drop the CI.
- **R32-14.** Counts are inconsistent:
  - Locked-test isolates: 7,924 in the text vs 7,926 in a3/a4 rescore_subsets.json, which is also the denominator of the 1,031 twins.
  - External isolates: 3,126 vs 3,135.
  - The "3,334 of the 7,924 ... and 3,126" denominators therefore do not match the code.

  In addition, ρ = 0.41 (S4) and ρ = −0.42 (E9) are given with task- or family-level p-values and no cluster-aware CI.
- **R32-15.** The Section 3.7 heading "helped every learner" should read "numerically improved every learner (not supported at species level)".

## Recomputation log (agreement with text)
- Discard penalty 0.187, CI 0.113–0.245, Holm p < 0.001, 46/53 tasks: matches statistics_v2.json. My bootstrap gave 0.111–0.244; the species t-interval is 0.033–0.254.
- AFT − collapse regression +0.019 (−0.002, +0.043), Holm 0.19: matches. Median +0.0016.
- E2 shares 26% (14–36%): matches. The size component is S5 "task level only" (sign-flip p 0.0625).
- S3 composition −0.001 (−0.011, +0.011), within-submitter 0.155, 0.094: match.
- S2 +0.143 (0.065, 0.243), p 0.0625; determinate −0.001; exact EA −0.075: match.
- S4 +0.028 / +0.001; −0.154 / −0.182; ρ 0.41: match.
- E5 −0.101 and −0.032, 24/53 tasks: match.
- E3 locked AFT −0.048; collapse regression +0.098 (0.003, 0.223); external −0.158 (−0.328, −0.020): match.
- E9/S1/S1b: all reported values match.
- A6 T1: +0.24 (0.11, 0.43), +0.61 (0.17, 1.22), gains 1.34/0.91, p 0.031: match. T2 −0.68, −1.41, +0.14: match.
- A5: 127 cells, 9 straddling, 0 eligible; H2 +0.002 (90% CI −0.006, +0.007); ρ 0.25 (−0.16, 0.72); D14 +0.087: match.
- Independent subset AFT − rule −0.056 (−0.097, −0.012), p 0.031; classifier − rule −0.073: match.
- Test accesses: 2,730 = log rows; the component sum matches.

## Check against real_reviewer_patterns.md (statistical items)
- **C3 (uncertainty):** CIs are reported everywhere, but they are miscalibrated (R32-3) and omit tuning variance (R32-7).
- **C4 (CV and tuning procedure):** documented. The amendment-driven changes to the primary inference raise a forking-paths concern (R32-4).
- **C6 (multiple testing):** not addressed for the primary inference (R32-4).
- **C2 / A2 (VME/ME and imbalance):** reported, but the VME claim against the rule rests on the secondary test (R32-2).
- **D2 (null model):** addressed (majority and constant predictors). This is a strength.
- **B1/B3 (leakage and site):** addressed through the independent, twin and per-submitter analyses. The interaction should be tested formally (R32-12).
- **G1–G3 (reproducibility):** good. Per-seed results, scripts and logs are committed, and every number I checked is reproducible.

## Why there is no FATAL issue
The registered, confirmatory comparison (discarding censored records) is large, consistent across subsets and test sets, and survives species-level t-intervals. The manuscript is also unusually candid about its own history. The four major issues concern how the post hoc results are presented and inferred. They can be fixed by re-analysis and rewriting, and the training-only tuning replication (R32-7) is cheap.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 3 |
| Reproducibility | 8 |
| Clarity | 4 |
| Journal fit | 6 |

## Recommendation
**Major revision.** This is close to a reject in the current form. The registered discard-censoring result is sound and publishable. The paper should be rebuilt around it, with these changes:
- The straddling "mechanism" recast as a design property (R32-1).
- One inference rule applied consistently (R32-2), using species-level methods that are valid for 4–7 clusters (R32-3).
- Multiplicity accounted for across the amendments (R32-4).
- The Abstract and Conclusion restricted to claims that meet those standards (R32-5).

**Issue counts:** FATAL 0, MAJOR 4, MODERATE 6, MINOR 5.
