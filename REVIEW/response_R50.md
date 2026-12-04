# Response to Reviewer R50 (competitor controls)

Manuscript version answered: the state at commit 1ee337b3d (cycle-5 author-mode commits 8d3200667 to 1ee337b3d, including Amendment A8, registered in 75a85a664 and run and reported in 1ee337b3d). Quotations come from manuscript/rendered/manuscript.md, which carries the real numbers; placeholders are in manuscript/source/manuscript.md. The only new analysis for this round is Amendment A8 (training data only; results/a8/statistics_a8.json). No test-set data were accessed for this response.

Claimed status (for the independent verifier; the authors do not close issues): fixed 3, limitation 8, open 5.

## R50-1 (FATAL)

> Generative AI statement says no human verification has taken place; Data Availability gives [REPOSITORY URL]/[Zenodo DOI] placeholders; author contributions and funding are templates

**Response:** These are human-only items and are unchanged. manuscript/build/matter.json (back matter) still contains "[AUTHORS: insert exact model name and version]", "[date] 2026", "Until this sentence is completed by the authors, no human verification has taken place.", "[REPOSITORY URL]", "[Zenodo DOI]" and the CRediT and Funding templates. The authors, affiliations and correspondence in the front matter are also placeholders.

*Where:* manuscript/build/matter.json (front, back). *Claimed status:* open (HUMAN).

## R50-2 (MAJOR)

> AFT-rule parity is set by species-blind, untuned, test-informed rule keys ... need literature species-aware rule (ResFinder/PointFinder or NARMS keys), training-tuned rule and leave-task-out influence

**Response:** Partly addressed by Amendment A8/C1 (registered in experiments/PREREGISTRATION.md, "Amendment A8 (2026-12-04)", before it was run; training folds only). Sec 3.5 now reports: "In amendment A8, registered after review, a rule whose coding was chosen within each training fold (with or without point mutations) or pruned of determinants whose training carriers were mostly susceptible scored a mean cross-validated bAcc of 0.837 and 0.835 against 0.829 for the registered coding, and the AFT model minus these rules was +0.002 (CI −0.033 to +0.037) and +0.001 (CI −0.032 to +0.035), so tuning the rule on training data did not change the comparison." The values match results/a8/statistics_a8.json (aft_minus_rule_chosen g 0.0023, wins/losses 25/28; aft_minus_rule_pruned g 0.0015). Sec 3.5 also reports how the rule depends on its coding (0.874 / 0.838 / 0.829 on training) and that the rule was "revised after the first test results". Sec 2.12 and Sec 4 call it "a test-informed comparator".

The following were not done:
- (a) a literature-based, species-aware rule (ResFinder/PointFinder or NARMS keys). Sec 4 lists "comparison with published tools such as ResFinder or k-mer MIC models" among the controls that were not run.
- (b) a leave-task-out influence analysis, and the AFT-minus-rule estimate without the amoxicillin–clavulanate tasks. Neither is reported. Only the Salmonella gentamicin/cefoxitin sensitivity in Sec 2.4 exists ("AFT model minus the rule +0.000 instead of −0.002").
- The A8 protocol says the results go into a "Table S9", but that table does not exist. The Supplementary Material statement in matter.json still lists "Tables S1–S8" and "amendments A1–A7".

*Where:* Sec 3.5 para 2 (end); Sec 4 limitations; experiments/PREREGISTRATION.md Amendment A8. *Evidence:* results/a8/statistics_a8.json; scripts/a8_controls.py; commits 75a85a664 and 1ee337b3d. *Claimed status:* limitation.

## R50-3 (MAJOR)

> Independent-isolate deficit vs rule (−0.046) confounded by learner vocabulary, DB-version drift and count feature ... stratify by out-of-vocabulary carriage, hierarchical AFT, catalogue-subclass feature without count, pre-revision rule

**Response:** None of the requested analyses were run. The confounding is disclosed:
- Sec 4 names the missing control: "a split of independent isolates by whether they carry determinants absent from the training vocabulary".
- Sec 3.5 states that the independent subset is a different testing domain, including its genotyping version: "12% against 53% were genotyped with the most common AMRFinderPlus database version ... so independence of training cannot be separated from laboratory, country, testing standard and genotyping version".
- Sec 4 states: "features that count determinants partly encode the pipeline".
- The Abstract reports the −0.046 as "outside the correction family" and adds: "this gap cannot be attributed to independence alone".

No hierarchical-AFT, no-count-feature or pre-revision-rule result is reported on the independent subset.

*Where:* Abstract; Sec 3.5 para 2; Sec 4 limitations. *Evidence:* results/a7/c5_independent_strata.json. *Claimed status:* limitation.

## R50-4 (MAJOR)

> CLSI 2026 classifier unweighted, scored at 0.5, trained on determinate records only ... refit with scale_pos_weight, inner-CV threshold for both models, equal-record training

**Response:** The refit was not run. The issue is disclosed in four places:
- Sec 2.8: "Binary classifiers were unweighted and, like all probabilistic methods, scored at a threshold of 0.5 in the registered analysis; a threshold at the training-set prevalence ... was added later as a sensitivity analysis".
- Sec 3.2 reports the threshold reversal: "at the training-prevalence threshold the difference was −0.035 (CI −0.076 to +0.006)". Sec 3.5 adds: "non-inferior ... at the registered threshold ... but not at the training-prevalence threshold".
- Sec 4 lists "binary classifiers with class weights and a threshold chosen in inner cross-validation" among the controls not run.
- Sec 4 discloses the determinate-only training: "up to 67% for Escherichia coli with levofloxacin".

The correlation between the gain and class imbalance (ρ 0.43) is not reported, and there is no equal-record training arm.

*Where:* Sec 2.8; Sec 3.2 para 2; Sec 3.5 para 1; Sec 4 limitations. *Evidence:* results/a7/statistics_a7.json; experiments/PREREGISTRATION.md A8 "Not run". *Claimed status:* limitation.

## R50-5 (MAJOR)

> Constant baselines degenerate or arbitrary: two-value rule-stratified modal step beats interval AFT exact EA in 36/53 CV tasks (0.696 vs 0.576); rule-extreme predictor ...; add to Table 4 and F8

**Response:** Fixed for the rule-stratified baseline, which Amendment A8/C2 ran on training folds and Sec 3.3 now reports: "A stronger constant (amendment A8), which predicted for each isolate the modal exactly measured training MIC among training isolates with the same rule call, reached a cross-validated exact EA of 0.684 against 0.576 for the AFT model (AFT minus baseline −0.074, CI −0.180 to +0.032; 36 of 53 tasks lost), whereas the AFT model was ahead on interval-aware EA (+0.134, CI +0.021 to +0.247)." This matches results/a8/statistics_a8.json (callmode_ea_exact 0.684, aft_ea_exact 0.576, losses 36). Sec 2.9 now states the reward for extreme predictions: "any prediction beyond a censoring limit agrees with a censored reading". Sec 3.3 closes: "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model."

The following were not done:
- The baseline is not in Table 4 and not in the F8 family. It is a CV result and F8 is a test-set contrast.
- The rule-extreme predictor was not run.
- The sensitivity of interval-aware EA to how the constant is defined (0.46 to 0.57) is not reported.
- The text calls the A8 baseline a "constant", but it takes two values.

*Where:* Sec 3.3 para 3; Sec 2.9. *Evidence:* results/a8/statistics_a8.json; results/a8/fold_level.csv. *Claimed status:* fixed (partial; see list above).

## R50-6 (MAJOR)

> Headline discard penalty (0.17) is against a strawman arm and largely produced by category-balance loss and near-single-class folds; rerun with category-reweighted exact-only arm, all-records prevalence threshold, tasks with ≥30 per class per fold

**Response:** The reruns were not done. The reviewer's interpretation is now in the text:
- Sec 3.2 para 2: "An exact-only model is not, however, a realistic alternative for categorical calls", followed by the comparison with the CLSI 2026 classifier (+0.020, CI −0.004 to +0.045).
- Sec 3.2 para 3: "the penalty is largely a change in category balance ... In 8 tasks the exact-only set was nearly single-class ... carrying 26% ... In 22 of 53 tasks at least one exact-only training fold held fewer than ten records of one category, and a model trained on one category scores a bAcc of one half by construction, so much of the penalty may reflect the loss of determinate category labels".
- The Abstract pairs the 0.17 with "against a classifier trained on the categories of all isolates, no difference was established". Sec 4 makes the same point: "The comparator that matters in practice is not an exact-only model".
- Sec 4 lists "an exact-only arm reweighted to the category balance of all records" as not run.

*Where:* Abstract; Sec 3.2 paras 2–3; Sec 4 paras 1 and 5. *Evidence:* results/a7/w1_discard_direction.csv. *Claimed status:* limitation.

## R50-7 (MAJOR)

> Training-CV contrasts evaluate configurations selected on the same 5 folds; MIC models tuned on bAcc; need fully nested 12×5 tuning and MIC arms retuned on exact EA and interval NLL

**Response:** Full nesting was not run. What exists:
- A reduced nested sensitivity analysis, Sec 2.11 "with nested tuning (4 configurations, 2 inner folds) as a sensitivity analysis". Sec 3.3 reports it: "Nested tuning gave the same directions (bAcc +0.011, CI −0.002 to +0.024; exact EA −0.267, CI −0.415 to −0.118), with an exact-EA cost about twice as large".
- Tuning on bAcc is disclosed in Sec 3.3: "Part of the exact-MIC loss comes from the scale σ, which was tuned on bAcc ... exact EA fell from 0.62 at σ = 0.5 to 0.41 at σ = 2".
- Sec 4 lists "fully nested tuning with exact EA or likelihood as the selection criterion" among the controls not run.

The manuscript does not state in general terms that the non-nested CV contrasts (F5, the CV discard penalty of 0.154 and the rule CV comparisons) are optimistic.

*Where:* Sec 2.11; Sec 3.3 paras 1 and 3; Sec 4 limitations. *Evidence:* results/a7/nested; results/a7/sym. *Claimed status:* limitation.

## MODERATE and MINOR

- **R50-8 (MODERATE), limitation.** Task-weighted estimates were added: Table 8 has a task_weighted_mean column, and Sec 2.10 reads "With tasks weighted equally instead, F3 was −0.012 rather than −0.002 and F6 −0.143 rather than −0.083". The Staphylococcus degeneracy is disclosed in Sec 2.10. The leave-one-genus-out and censoring-restricted estimates were not done.
- **R50-9 (MODERATE), open.** Neither the full-panel-submitter restriction nor the label-shift correction was done. Only E. coli–cefotaxime is described (Sec 3.6, 93% NS).
- **R50-10 (MODERATE), open.** The framing of portability is unchanged. Sec 3.6 still leads with classifiers trained on the source edition. The retrained classifiers appear only descriptively (Figure 6, blue).
- **R50-11 (MODERATE), limitation.** No calibrated simulation rerun. Sec 3.4 and the Abstract disclose that the simulated regime is not realistic ("94% of simulated families ... against 54% of real families") and that the size of the bias on real data is unknown.
- **R50-12 (MODERATE), open.** The lineage-only null and the drug-relevant-only learners were not run.
- **R50-13 (MODERATE), fixed (partial).** VME/ME and acceptance counts were re-scored under the corrected truth in Sec 3.5: rule VME 8.2% vs AFT 10.9%, ME 6.2% vs 2.0%; acceptance 4/53 AFT, 3 classifier, 7 rule (results/a7/c5_safety_v7.json). A training-prevalence re-threshold is also reported. The matched-ME VME analysis was not run (Deviation D11).
- **R50-14 (MODERATE), fixed.** Sec 2.9 states that interval-aware EA counts any prediction beyond a censoring limit as agreeing. The Abstract calls it "a metric that favours predictions near panel limits". Sec 3.3 reports it beside the A8 rule-call baseline and does "not read this as support for the censored likelihood".
- **R50-15 (MINOR), open.** No TRIPOD+AI checklist, no per-task S/I/R and censored counts in the main text, no MCC/F1.
- **R50-16 (MINOR), limitation.** No head-to-head with released tools. Sec 4 lists it as not run.
