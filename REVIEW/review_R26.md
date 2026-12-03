# Review R26 — competing researcher (tuning budget, metric definition, comparator coding, data choice, baselines)

Manuscript: "Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes" (v3, Frontiers in Microbiology).
Materials used: REVIEW/kit/manuscript.md, Tables 1–7 and S1–S8, experiments/PREREGISTRATION.md, src/bpdrift/*.py, run_all.py, scripts/a3_*.py, results/runs_v2/*/tuning.json, results/a3/*, results/test_access_log.csv, data/frozen/mic_long_v2.parquet, data/splits/*. No release/test-set evaluation was run. All my control analyses use training data only or committed results; scripts are in my scratchpad and are described with each issue so they can be re-run.

## Summary of claims
1. Public genome–MIC data are mostly censored (58% of records; median task 77%) and deposited categories partly disagree with current breakpoints.
2. Discarding censored training records costs 0.187 bAcc on the locked test; a size-matched control is said to show that "sample size explained 74% of this loss and the censored labels themselves 0.055".
3. An interval-censored likelihood (XGBoost AFT) does not change bAcc on real data relative to collapsing censored values (+0.019, CI −0.002 to +0.043); in controlled re-censoring it improves bAcc "under right and two-sided censoring (up to +0.109)" and lowers exact EA.
4. On exact test MICs no MIC model reliably beats the training mode; interval models are worse than it on later submissions (−0.158).
5. Collapsing censored MICs shrinks estimated determinant shifts by −2.8 log2 dilutions (−3.6 where most carriers are right-censored).
6. A corrected AMRFinderPlus class rule matches every learner on bAcc; at a training-prevalence threshold the hierarchical classifier beats the rule on the locked test.
7. Re-reading MIC predictions under a new edition does not outperform per-edition classifiers (one supported edition-tuned contrast, +0.042).

## Overall assessment
The manuscript has become a careful, heavily hedged negative-results paper, and many of its earlier problems are disclosed. But the headline mechanistic statements that are new in this version (claims 2, 3-controlled, 5) do not survive a check of how they were computed and coded:

- The size-matched decomposition (claim 2, abstract, Discussion, Conclusion) is inverted. The registered formula gives 26% for size; the code computes the complement and the Methods text was rewritten to match the code. The size-matched subsample has the same n as the exact-only set, so (size-matched − exact-only) is the effect of composition at fixed n, not of size. Size explains 0.055 of 0.209 (26%).
- The controlled re-censoring gain in bAcc (claim 3) comes entirely from the cross-validation folds where the synthetic panel limit fell on the wrong side of the CLSI breakpoint. In those folds the collapse comparator mislabels censored readings, putting them in the wrong category. In the other 900 fold×scenario cells the gain is +0.001. Censoring "heaviness" and "side" are proxies for that coding artefact.
- The determinant-shift contrast (claim 5) is driven by interval estimates of up to 18.7 log2 dilutions (a ~400,000-fold MIC shift). These are unpenalised Gaussian extrapolations beyond the panel. In a known-truth synthetic check I ran, the interval likelihood was less biased than the collapse but no more accurate (MAE 1.22 vs 1.36 and 1.42 vs 1.40 dilutions), and the gap between the two was 0.6–0.7 dilutions, not 3.6.
- The interval-vs-collapse comparison on real data is the size of hyperparameter-selection noise. The two arms never share a configuration (0 of 69 tasks). With a common configuration, the sign of the training-CV difference depends on whose configuration is used (+0.028 with the AFT's own, +0.001 with the collapse model's own).
- The rule comparator (claim 6) is a hand-coded mapping that was revised after the first test-set evaluation. The revision moved its test bAcc by +0.044 (Table S3), more than any learner–rule difference. Alternative defensible codings move its training bAcc by 0.036–0.045 on average and by up to 0.41 per task.
- The one supported portability contrast (claim 7) lets the MIC model use target-edition labels for hyperparameter selection while the comparator cannot.
- The species-cluster bootstrap with 4–7 clusters is anti-conservative. Several "supported" A3 verdicts lose significance under a species-level t interval.

Default stance: reject. The study is valuable as a data and benchmark resource, but three of its five headline messages need recomputation or re-attribution, and the paper cannot be accepted until that is done.

## Issues

### R26-1 — FATAL — E2 "share of the discard penalty explained by size" is inverted, and deviates from the registered formula
- Location: Abstract ("sample size explained 74% of this loss and the censored labels themselves 0.055"); Section 2.12 (E2 formula); Section 3.2 ("size accounted for 74% (64%–86%)"); Discussion paragraph 1; Conclusion ("mostly through the loss of training records"); Figure 3B legend.
- Evidence:
  - experiments/PREREGISTRATION.md line 94 registers "share of the discard penalty explained by size = (all − size-matched)/(all − exact-only)".
  - scripts/a3_statistics.py (E2 block) computes `share_size = 1 - s.a.mean()/s.b.mean()` with a = all − size_matched and b = all − exact_only, i.e. the complement of the registered quantity. Manuscript Section 2.12 restates the code's formula, not the registered one, and no deviation is declared.
  - Recomputed from results/a3/e2_task_level.csv (52 tasks): all − exact_only = 0.209, all − size_matched = 0.055, size_matched − exact_only = 0.154. Registered share = 0.055/0.209 = 0.26. Reported share = 0.737.
  - Logic: the size-matched subsample has exactly the exact-only n (median 197 vs 831 records), so size_matched − exact_only holds n fixed and measures composition. all − size_matched holds composition fixed and measures n. The paper's own Section 3.2 heading ("Censored records carry information beyond their number") and E1-H2 in the registration use the correct reading. The text under it reverses it.
  - The abstract also mixes bases: the 0.187 is a locked-test difference, while the 74%/0.055 come from training CV, whose total is 0.209.
- Why it matters: this is the headline mechanistic message of RQ2a and the first practical recommendation. The correct reading is that roughly three quarters of the discard penalty is not explained by sample size. See R26-2 for what that remainder actually reflects.
- Exact fix: compute the share with the registered formula (26%, with its species-cluster CI). Rewrite the Abstract, 3.2, Discussion and Conclusion. Restore the registered formula in 2.12, or declare a deviation. State the training-CV base (0.209) wherever the decomposition is quoted.
- Needs new experiment: no.

### R26-2 — MAJOR — The non-size part of the discard penalty is confounded with submitter and panel composition, not "information in censored labels"
- Location: Section 3.2; Table 4 (E2 rows); Discussion ("the remaining 0.055 reflects the selective removal of high MICs").
- Evidence: from data/frozen/mic_long_v2.parquet (training split, 53 tasks):
  - Exact records come from fewer submitters than all records (median 7 vs 10).
  - The single largest submitter supplies a median 54% of a task's exact records (max 96%).
  - The total-variation distance between the submitter mix of exact-only and all records exceeds 0.3 in 21 of 53 tasks (median 0.22).
  - Exact readings are on-scale MICs from labs whose panels resolved them, so exact-only training also changes the MIC range and the panel mix.
  - The class-matched subsample still beats exact-only by 0.098 (Table 4), so the remainder is not class balance. But it is not shown to be the censored labels either.
- Why it matters: "censored records carry information beyond their number" and "discarding them selects against high MICs" are causal attributions that the design cannot make. A size-matched random subsample changes lab, panel and MIC-range composition at the same time.
- Exact fix: add a size-matched subsample stratified by submitter, i.e. the same per-submitter counts as the exact-only set. Also add a within-submitter analysis restricted to submitters that contribute both exact and censored records. Report how much of the 0.154 remains.
- Needs new experiment: yes (training data only).

### R26-3 — MAJOR — The controlled re-censoring bAcc gain is a comparator-coding artefact: it occurs only when the synthetic panel limit lies on the wrong side of the breakpoint
- Location: Abstract ("improved susceptibility calls under right and two-sided censoring (up to +0.109)"); Section 3.3 paragraph 2; Figure 3A; Discussion paragraph 2; Recommendations ("helps susceptibility calls mainly under heavy right or two-sided censoring").
- Evidence:
  - Script `e1_bp.py` (scratchpad) reads results/a3/e1/*.csv, which store the per-fold synthetic limits U and L. It flags a fold as "crossing" when U < log2(S) or L > log2(S), using the CLSI 2026 S breakpoint from bpdrift.breakpoints.lookup. In a crossing fold, readings censored as ">2^U" straddle the breakpoint, and the collapse codes them as 2^(U+1) ≤ S, i.e. susceptible.
  - Interval − collapse bAcc, non-crossing cells (900 fold×scenario): mean +0.001 (median 0.000).
  - Interval − collapse bAcc, crossing cells (459): mean +0.172 (median +0.114). Right censoring at 10% already gives +0.216 when crossing, and −0.006 to +0.007 when not.
  - The "dose response" with censored fraction is the share of folds that cross: right 0.21/0.36/0.49 and both 0.28/0.52/0.71 at f = 0.1/0.25/0.4. The task-level Spearman between crossing share and the gain is 0.25–0.59.
  - On exact EA, the interval likelihood loses more in non-crossing cells (−0.079) than in crossing ones (−0.043).
  - On the real data, the median training task has ~0.04% indeterminate records (my computation; the paper says 0.1%). Real panels almost always bracket the breakpoint, i.e. the non-crossing regime, where the gain is zero.
- Why it matters: the paper's mechanistic message ("the likelihood helps categorical calls when censoring is heavy and on the right or both sides") misattributes the effect. The gain comes from the collapse comparator writing wrong category labels when a limit sits below the breakpoint. No practitioner would code such records as susceptible; they are indeterminate. Under realistic panels, the E1 result reduces to "no bAcc benefit, lower exact EA". The Discussion's "plausible reading, which the experiment does not test directly" is testable from the committed files, and it is the explanation.
- Exact fix: report E1 stratified by limit-vs-breakpoint position. Add a collapse comparator that treats breakpoint-straddling censored readings as indeterminate (drops them or codes them as NS). Rewrite the Abstract, 3.3, Discussion and Recommendation to say the likelihood matters when panel limits do not bracket the breakpoint. Give the prevalence of that situation in the real tasks (mean 3.5%, max 67% indeterminate per task).
- Needs new experiment: yes (small, training data only: the extra comparator).

### R26-4 — MAJOR — The interval-vs-collapse differences on real data are within hyperparameter-selection noise; the ablation is not paired
- Location: Section 2.8 ("Configuration sampling was seeded deterministically from the method and task names"); Section 3.3 paragraph 1; Table 3; Figure 4.
- Evidence:
  1. results/runs_v2/*/tuning.json: `aft_xgb` and `abl_aft_exactified` draw different random configurations (seed = crc32(method|species|drug)). They selected an identical configuration in 0 of 69 tasks.
  2. Within one method, the 12 configurations span a median 0.090 inner-CV bAcc (AFT) and 0.097 (exactified AFT). That is 5–8 times the reported effects (+0.012 to +0.019).
  3. Best-of-12 optimism (best − median config) is 0.042 for AFT vs 0.028 for censored-as-exact regression. The AFT has two extra hyperparameters (dist, scale) and benefits more from max-selection with the same 12 draws, so "the same budget" is not the same effective search.
  4. Paired control I ran (`paired_collapse.py`, training CV, same folds, seed 0, 53 tasks), interval − collapse bAcc:
     - with the AFT's tuned configuration for both arms: +0.028 (CI +0.007 to +0.049; 37/10);
     - with the exactified model's tuned configuration for both arms: +0.001 (CI −0.014 to +0.020; 18/30);
     - each with its own configuration: +0.015.
     Exact EA was −0.15 to −0.18 under every pairing, so that finding is robust.
- Why it matters: whether the interval likelihood "helps" bAcc on real data depends on which arm's selected hyperparameters are used. The registered RQ2 comparison confounds the likelihood with configuration luck. The current "neither difference nor equivalence" verdict may be right, but the point estimates (+0.012/+0.019, external +0.018) and the cited Holm p-values should not be read as likelihood effects. This also affects E1, which uses the AFT-tuned configuration for every arm (registered, but it favours the interval arm).
- Exact fix: re-run the RQ2 ablations as paired designs, with a common configuration grid evaluated for both arms and selection by nested CV. Alternatively, show test-set results at both arms' configurations. Report the between-configuration SD next to every between-method difference.
- Needs new experiment: yes.

### R26-5 — MAJOR — Determinant-shift "shrinkage" (E9) rests on non-identified Gaussian extrapolations, and the interval estimates are not validated against a known truth
- Location: Abstract ("−2.8 dilutions, and of −3.6 where most carriers were right-censored"); Section 3.4; Figure 3C; Table 4 (E9); Discussion paragraph 3; Conclusion.
- Evidence:
  - Distribution of the interval estimates (results/a3/e9_family_level.csv, 155 families): median +4.32, max 18.70 log2 dilutions. 31 families exceed +8 and 18 exceed +10. Examples: Salmonella tetracycline tet(B) 18.7 and tet(A) 17.5; K. pneumoniae ceftriaxone blaCTX-M 15.2; Salmonella ampicillin blaTEM 13.1. These are 10^4–10^5-fold MIC shifts.
  - scripts/a3_determinants.py fits them with LinearInterval(l2 = 1e-3), i.e. effectively unpenalised, with submitter fixed effects. When nearly all of a submitter's carriers are right-censored (rc up to 0.98), the slope is identified only by the normal tail.
  - The "collapse" estimate is bounded by construction, so "smaller in 143 of 155 families" is guaranteed, not a finding. The mean (−2.78) is pulled by these tails: median −2.10, and in the rc ≥ 0.5 stratum the median is −2.58 vs mean −3.59.
  - Known-truth check I ran (`e9_validate.py`, training data only, 30 tasks, 82 families). Shifts were fitted on exactly measured records (taken as truth), those records were right-censored synthetically at the 25%/40% quantile, and both treatments were refitted:
    - At 25%, rc ≥ 0.5: interval bias −0.78 (MAE 1.22); collapse bias −1.35 (MAE 1.36); interval − collapse +0.57.
    - At 40%: interval bias −0.67 (MAE 1.42); collapse bias −1.37 (MAE 1.40); interval − collapse +0.70.
    - Collapse does shrink, so the direction is supported. But the interval likelihood is not more accurate, and the gap is about a fifth of the reported 3.6.
- Why it matters: the paper's "clearest benefit of the censored likelihood" is presented as a measured bias of about three dilutions. Most of that magnitude is a by-construction bound on one side and model-dependent extrapolation on the other. The paper concedes the extrapolation in one sentence, but the Abstract and Conclusion quote the means as findings.
- Exact fix: report the known-truth validation. Report medians and the share of interval estimates beyond the panel range. Refit with a heavier-tailed or logistic error and with a weakly informative prior or penalty on the shift. Report shifts as lower bounds where rc > 0.5. Remove "by about three dilutions" from the Abstract and Conclusion unless it survives these checks.
- Needs new experiment: yes (training data only).

### R26-6 — MAJOR — The rule comparator's coding is a free, test-informed parameter, and its size exceeds every learner–rule difference
- Location: Section 2.7 (rule definition; "after review of the first analysis it no longer counts chromosomal determinants"); Section 3.5; Abstract ("A corrected AMRFinderPlus class rule matched every learner"); Table S3; src/bpdrift/rules.py (DRUG_KEYS, INTRINSIC_FAMILIES).
- Evidence:
  1. Table S3: the rule's locked-test bAcc moved from 0.845 (v1) to 0.889 (v2) after the A2 corrections, which were made after the v1 test results had been seen. The AFT stayed at 0.875/0.874. The sign of AFT − rule flipped (+0.030 to −0.015).
  2. Training-set sensitivity I ran (`rule_sens.py`, CLSI 2026, training split only, no fitting). Mean rule bAcc:
     - v2 coding: 0.874;
     - without the intrinsic exclusion: 0.838;
     - ignoring point mutations: 0.829;
     - per-task best of the three: 0.885.
     In 10 tasks (intrinsic) and 13 tasks (point mutations) the coding changes bAcc by more than 0.05, e.g. E. coli ampicillin 0.908 / 0.500 / 0.967 and K. pneumoniae ciprofloxacin 0.834 / 0.511 / 0.660.
  3. The drug→subclass keys (e.g. amoxicillin-clavulanate excludes BETA-LACTAM; trimethoprim-sulfamethoxazole keys on TRIMETHOPRIM only) are the authors' own choices with no registered source.
- Why it matters: "no learner beat the rule" is a statement about one hand-coded comparator whose coding choices are worth ±0.04 bAcc and were revised with knowledge of test results. A different defensible coding could put the rule above or below every learner. The claim that the corrections "reduced rather than created the advantages of the censoring model" is true for RQ2 but false for RQ4: they created the rule's lead.
- Exact fix:
  - Pre-specify a rule from an external source, e.g. AMRFinderPlus/NCBI subclass-to-drug or ResFinder phenotype tables, applied without author edits.
  - Report the rule under v1, v2 and that external coding.
  - Give the rule a "tuning budget" on training data: choose the coding per task by training bAcc, as for the learners.
  - State in the Abstract that the rule was revised after the first test evaluation.
- Needs new experiment: yes (test evaluation of the alternative rule codings, which needs no fitting).

### R26-7 — MAJOR — RQ3/E6: the "portable" MIC model was tuned on target-edition labels
- Location: Section 3.6 ("When they were tuned on their own training edition instead (Table 4), the AFT model beat the CLSI 2020 classifier by +0.042"); Table 4 (E6); src/bpdrift/experiment.py (tune(): all non-E6 methods use PRIMARY_EDITION = CLSI 2026).
- Evidence:
  - In E6, the stale classifier (binary_clsi2020_ed) is tuned on CLSI 2020 bAcc. The AFT it is compared with was tuned on CLSI 2026 bAcc, the target edition under which both are scored. The re-read model therefore had access to target-edition categories during model selection, which a genuinely edition-agnostic MIC model would not.
  - The same asymmetry applies to "EUCAST 2026 → CLSI 2026".
  - The supported +0.042 rests on 11 tasks in 4 species. Its species means are 0.007, 0.053, 0.046 and 0.050 (species-level t CI +0.005 to +0.073, p = 0.036). It was not confirmed on the external set.
- Why it matters: the only supported RQ3 contrast is biased towards the AFT by its tuning target. The registered RQ3 analysis has the reverse problem: the stale classifier was tuned on the target edition. Neither analysis is a clean portability test.
- Exact fix: tune the AFT on source-edition bAcc (or on validation likelihood, which is edition-free) and re-read under the target edition. Report RQ3 with both arms blind to the target edition.
- Needs new experiment: yes.

### R26-8 — MODERATE — The AFT's "supported" RQ4 wins are against comparators weakened by their coding, and one rests on a single species
- Location: Section 3.5 ("better than the multiclass MIC model (+0.027, Holm p = 0.017) and the classifier trained on deposited labels (+0.020)"); Table 5; src/bpdrift/models.py MultiClass.
- Evidence:
  - (a) MultiClass treats every observed string, including panel-specific censored readings such as "≤0.25" and "≤0.5", as an unordered class. It ignores the ordinal structure, so it is weak by construction.
  - (b) Bug: `MultiClass.predict().p_ns(bS, bR, standard)` uses only bS, so under EUCAST its positive class is MIC > S instead of MIC > R, unlike every other model (PredBundle.p_ns). The multiclass EUCAST secondary metrics are therefore computed against the wrong breakpoint.
  - (c) The deposited-label classifier is trained on labels from mixed editions and standards and scored against CLSI 2026 truth, so it loses by label mismatch.
  - (d) Species means of AFT − multiclass on the locked test (results/a3/rescore_task_level.csv): six species between 0.000 and 0.031, one at 0.242. Species-level t CI −0.038 to +0.125.
- Why it matters: these are the only RQ4 contrasts the AFT wins, and they reflect comparator design rather than the censored likelihood.
- Exact fix: use an ordinal or cumulative-link multiclass on dilution steps. Fix the EUCAST p_ns of MultiClass and re-score (class probabilities are not stored, so a refit is needed). Describe the deposited-label classifier as a label-noise comparator. Report leave-one-species-out for these contrasts in the text.
- Needs new experiment: yes (refit of multiclass for EUCAST metrics).

### R26-9 — MODERATE — The species-cluster bootstrap with 4–7 clusters is anti-conservative; several "supported" verdicts do not survive a species-level test
- Location: Section 2.10; Table 4 verdicts; Sections 3.3, 3.5, 3.6.
- Evidence: a percentile cluster bootstrap with G = 7 (or 4) clusters under-covers. A species-level t interval (G − 1 df) on the per-species means of committed task results (results/a3/rescore_task_level.csv) gives:
  - E4 hierarchical classifier − rule (prevalence threshold, locked): +0.028, t CI −0.003 to +0.044 (p = 0.07), reported as "supported";
  - E4 hierarchical AFT − hierarchical classifier: −0.019, t CI −0.040 to +0.006 (p = 0.13), reported as "supported";
  - E3 AFT − majority exact EA (external): −0.158, t CI −0.346 to +0.009 (p = 0.06), reported as "supported" and quoted in the Abstract;
  - E3 censored-as-exact − majority (locked): t CI +0.003 to +0.237 (borderline);
  - E6 (4 species): see R26-7.
- Why it matters: the Abstract quotes the external −0.158 as a demonstrated deficit, and Section 3.5 reports a hierarchical-classifier advantage over the rule. Both are fragile to the inferential choice made for clustered data.
- Exact fix: report species-level t (or wild cluster bootstrap / randomisation over species) and leave-one-species-out alongside the bootstrap. Call a contrast supported only if both agree. Rephrase the Abstract sentence on −0.158.
- Needs new experiment: no.

### R26-10 — MODERATE — The exact-EA metric and the constant baseline are coded in a way that favours models trained on on-scale values
- Location: Section 2.9 (Exact EA); Section 3.3 paragraph 4; Abstract ("no MIC model reliably beat predicting the training mode"); src/bpdrift/models.py MajorityStep.
- Evidence:
  - Exact EA is computed only on test records whose panel resolved the MIC (median 22%). The constant baseline takes its mode from the exact training records only (MajorityStep.fit), i.e. from the same selected on-scale population.
  - The AFT is fitted to predict the latent MIC of all isolates, and its scale was tuned on bAcc (E5).
  - Conditioning on "on-scale" is information the AFT never receives, so the comparison mixes predictive skill with selection.
  - Interval-aware EA has the opposite bias, crediting any prediction beyond a limit. The registered decision rule accepted either metric, which is a metric-multiplicity problem the paper acknowledges only partly.
- Why it matters: "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model" rests on a metric whose definition decides the ranking (−0.146 vs +0.030).
- Exact fix:
  - Add a censoring-consistent EA that scores each model on test records whose panel range covers its prediction ±1 step, or truncates predictions at the record's panel limits before scoring exact EA.
  - Give the constant the mode of an interval-censored fit on all training records.
  - Report exact EA by submitter panel width.
  - Present both EA definitions as descriptive only.
- Needs new experiment: no (re-scoring of stored predictions).

### R26-11 — MODERATE — E1 reporting: nominal censoring fractions mislabel realised ones, and "right censoring" rests on one supported cell
- Location: Abstract; Section 3.3 paragraph 2; Figure 3A; Table 4.
- Evidence (results/a3/e1_contrasts.csv):
  - Realised censored fractions differ from the nominal ones: both-sides 10% → 0.271; both-sides 40% → 0.585; right 40% → 0.382; right 10% → 0.081.
  - Right censoring bAcc: +0.035 at 10% (inconclusive), +0.063 at 25% (supported), +0.078 at 40% (CI −0.002 to +0.200, inconclusive). The Abstract nevertheless says "improved susceptibility calls under right and two-sided censoring".
  - "Exact EA was lower ... in eight of nine scenarios": all nine means are negative; eight have CIs excluding zero.
- Why it matters: this overstates the evidence for the right-censoring benefit and obscures that "40% two-sided" is ~59% censored. It also compounds R26-3.
- Exact fix: label scenarios by realised fraction, report all nine cells per metric in the text, and restate the Abstract.
- Needs new experiment: no.

### R26-12 — MODERATE — E5 "likelihood-minded analyst" comparison uses scales outside the registered search space, with all other hyperparameters fixed at bAcc-tuned values
- Location: Section 3.3 paragraph 3; Table 4 (E5); Table S1 (scale ∈ {0.5, 1, 1.5}); scripts/a3_traincv.py (SCALES = 0.25…2.0).
- Evidence:
  - The NLL-selected σ = 2 (24 of 53 tasks) is outside the tuned space. Exact EA at σ = 2 is 0.41, against 0.47 at 1.5 (results/a3/statistics_a3.json, E5 by_scale).
  - The other eight hyperparameters stay at their bAcc-tuned values, so this is not what a likelihood-tuned analysis would select.
- Why it matters: the −0.101 exact-EA penalty attributed to likelihood-based selection is partly the extension of the grid and the mixing of selection criteria.
- Exact fix: re-tune all AFT hyperparameters on validation NLL within the registered space (plus the extension, reported separately), and report exact EA and bAcc.
- Needs new experiment: yes (training data only).

### R26-13 — MODERATE — The operating-point analysis (E4) favours learners over a rule that cannot be re-thresholded, and stacks two test-informed choices
- Location: Section 3.5 paragraph 2; Discussion paragraph 4 ("at a training-prevalence threshold the hierarchical classifier beat the rule on the locked test with fewer major errors").
- Evidence:
  - The rule's output is binary, so E4 moves every learner to a bAcc-friendlier threshold while the rule stays at its single operating point.
  - The hierarchical representation was designed from the first run's test errors (Section 2.6), and A3 itself was motivated by reviews of test results (PREREGISTRATION line 90).
  - The contrast fails the species-level test (R26-9) and is not seen on the external set.
- Why it matters: the Discussion presents this as evidence that "the operating point mattered as much as the learner". It is the least protected contrast in the paper.
- Exact fix: move it to the post hoc/test-informed section. Compare against a rule variant with an equivalent degree of freedom, e.g. a count-of-determinants threshold chosen on training data.
- Needs new experiment: no (the rule variant can be scored from stored genotypes, but that is a test access and must be logged).

### R26-14 — MODERATE — No human verification has taken place
- Location: Generative AI statement.
- Evidence: "Until this sentence is completed by the authors, no human verification has taken place."
- Why it matters: Frontiers requires authors to take responsibility for content. Combined with R26-1 (a reported quantity that is the complement of the registered one), this is not a formality.
- Exact fix: complete the statement after a human check of every headline number against the registered definitions.
- Needs new experiment: no.

### R26-15 — MINOR — Linear interval regression did not evaluate all five penalties, despite Methods and the registration
- Location: Section 2.8 ("five penalty values for linear interval regression"); PREREGISTRATION §6 ("5 L2 values (all evaluated)"); src/bpdrift/experiment.py sample_configs (12 draws with replacement).
- Evidence: in results/runs_v2/*__linear_interval/tuning.json, all five values were evaluated in only 46 of 69 tasks; 4 values in 20, 3 in 2, 2 in 1.
- Exact fix: evaluate the full grid, or correct the text.
- Needs new experiment: no (text) / yes (if re-run).

### R26-16 — MINOR — The censored-as-exact regression's probabilities use the in-sample residual SD
- Location: src/bpdrift/models.py RegExact.fit (`self.sd = std(y − predict(X))` on training data).
- Evidence: in-sample residuals of a boosted model underestimate the predictive spread. This makes RegExact over-confident, which affects ECE (Table 2) and the E4 prevalence-threshold comparison for this comparator.
- Exact fix: estimate the SD from out-of-fold residuals.
- Needs new experiment: yes (minor refit).

### R26-17 — MINOR — The "median 0.1% indeterminate" statistic hides the tasks where censoring treatment matters
- Location: Discussion paragraph 2.
- Evidence: training split, CLSI 2026 (my computation): median 0.04%, mean 3.5%, max 67% of a task's records indeterminate.
- Exact fix: report the distribution, and relate the per-task interval-vs-collapse gain to the indeterminate share (the E1 stratification in R26-3 implies this is the relevant covariate).
- Needs new experiment: no.

### R26-18 — MINOR — E7 "twins" are defined partly by the outcome
- Location: Section 2.12 E7; Section 3.8.
- Evidence: scripts/a3_rescore.py `twins()` requires identical species, genotype and full antibiogram. Requiring identical phenotypes removes only test isolates whose outcomes already match, a criterion that depends on the label. With genotype-only features, the leakage-relevant quantity is genotype identity plus lineage, which the SNP-cluster-disjoint analysis covers better.
- Exact fix: describe E7 as a duplicate-deposit check, and rely on the cluster-disjoint subset as the leakage control.
- Needs new experiment: no.

## Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring/breakpoint handling | Partly met | Versioned breakpoints and interval coding are explicit. But the comparator coding of breakpoint-straddling censored readings drives E1 (R26-3), and the multiclass EUCAST threshold is wrong (R26-8). |
| A2 class imbalance / R recall | Met | bAcc, VME and ME are reported; VME is high for all methods. |
| A3 reference heterogeneity across labs | Partly met | Platform is reported but not modelled. Exact-only data are submitter-concentrated (R26-2). |
| A4 per-class sample sizes | Partly met | Table 1 is per species; per-task R/S counts are only in the supplement. |
| B1 lineage structure | Partly met | SNP-cluster-disjoint subset and one-per-cluster E9 refit. SHAP shows lineage markers. |
| B2 leakage/duplicates | Partly met | Twins check is outcome-defined (R26-18). 64% BioProject overlap is disclosed. |
| B3 site confounding | Partly met | Per-submitter spread reported (S7). |
| C1 external validation | Met (with caveats) | Temporal set, but both test sets were seen before v2. |
| C2 metrics beyond accuracy | Met | Exact vs interval EA definitions decide rankings (R26-10). |
| C3 uncertainty | Partly met | CIs are present, but the cluster bootstrap is anti-conservative with 4–7 clusters (R26-9). |
| C4 split/CV/tuning documentation | Partly met | Documented. Unpaired random configs (R26-4); linear grid not exhaustive (R26-15); E5 off-grid (R26-12). |
| C5 overfitting p ≫ n | Met | Few features; regularised. |
| C6 multiple testing | Partly met | Holm within families, but the "either metric" decision rule for RQ2b is a multiplicity. |
| D1 rule baseline | Met but fragile | The rule is test-informed and coding-sensitive (R26-6). |
| D2 trivial/prevalence null | Met | Majority/constant included; its coding favours on-scale models (R26-10). |
| D3 prior methods | Partly met | No head-to-head with published MIC predictors (e.g. Nguyen et al. pipelines) or ResFinder. |
| E1 representativeness | Partly met | Acknowledged surveillance dominance. |
| E2 sampling bias | Partly met | Acknowledged, not probed beyond submitter spread. |
| E3 temporal drift | Partly met | The external set is defined by submission date, not collection date. |
| F1 interpretability | Met | SHAP on hierarchical AFT. |
| F2 overstated mechanism | Not met | E2 decomposition inverted (R26-1); E1 attribution wrong (R26-3); E9 magnitude (R26-5). |
| F3 strain markers | Partly met | Lineage markers flagged in SHAP. |
| G1 data deposited | Met (pending DOI) | Repository and Zenodo placeholders. |
| G2 tool versions | Met | AMRFinderPlus DB and package versions given. |
| G3 environment | Met | requirements.txt, Makefile. |
| H1 TRIPOD-style reporting | Partly met | Data flow is clear; there is no TRIPOD checklist. |
| H2 clinical overstatement | Met | Appropriately cautious about clinical use. |
| H3 literature/novelty | Partly met | Novelty rests on the A3 mechanistic claims, which are the parts that fail here. |
| H4 clarity | Partly met | Dense; amendment history dominates. The Methods E2 formula contradicts the registration. |
| H5 figures | Not assessed in detail | Figure 3B inherits the inverted decomposition. |

## Scores (1–10)
- Novelty: 4. The size-matched and re-censoring designs are new, but their mechanistic readings do not hold as stated.
- Rigour: 3. An inverted registered quantity, an unpaired ablation, a test-informed rule coding, and a re-censoring design whose comparator mislabels data.
- Statistics: 4. Paired task-level design and cluster bootstrap are good ideas, but anti-conservative with 4–7 clusters, and the E2 share is computed as the complement.
- Reproducibility: 8. Code, data and per-seed outputs are committed; I could recompute every check above.
- Clarity: 5. Well written, but the amendment history crowds the message, and Methods contradicts the registration on E2.
- Journal fit: 6. Appropriate for Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy) once the claims are corrected.

## Recommendation
Reject (resubmission possible after re-analysis).

Issue counts: FATAL 1 (R26-1); MAJOR 6 (R26-2 to R26-7); MODERATE 7 (R26-8 to R26-14); MINOR 4 (R26-15 to R26-18). Total 18.

Scripts used for the new control analyses (training data or committed results only, no test access): scratchpad `e1_bp.py` (E1 by limit vs breakpoint), `paired_collapse.py` (common-configuration interval vs collapse in training CV), `rule_sens.py` (rule coding sensitivity on training data), `e9_validate.py` (known-truth synthetic censoring for determinant shifts), plus inline pandas recomputations of results/a3/e2_task_level.csv, results/runs_v2/*/tuning.json and results/a3/rescore_task_level.csv.
