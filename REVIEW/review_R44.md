# Review R44 (final rejector), manuscript v7
"Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis". Target: Frontiers in Microbiology (Antimicrobials, Resistance and Chemotherapy).

## Summary of claims
NCBI antibiograms were linked to AMRFinderPlus genotypes (30,444 isolates; 417,895 MICs, 58% censored). The paper compares ways of handling censored MICs across 53 species–drug tasks (7 species, 6 genera), with a locked test of held-out submitters and an external set of 2025+ submissions. Claims:
1. Discarding censored training records lowers bAcc by 0.170 (locked) and 0.153 (external), but Holm p is 0.087 and 0.125, so the result is "not established". Most of the loss comes from shifted category balance, not sample size.
2. An interval-censored likelihood gives the same bAcc as collapsing censored values (+0.015) and gives worse exact essential agreement (EA). On exact MICs, no model reliably beats predicting the training-mode MIC.
3. In a simulation whose truth is not drawn from a fitted model, collapsing censored values understates determinant shifts (−2.4 dilutions) and the interval likelihood is close to unbiased (+0.1). The difference in absolute error (1.46 dilutions, Holm p 0.010) is the only supported contrast. It did not reproduce on real exact MICs that were censored synthetically.
4. No learner differs from the AMRFinderPlus rule. Re-reading MIC predictions under each breakpoint edition gives no advantage over keeping one classifier per edition. Hierarchical features are post hoc and failed confirmation.
5. The paper recommends keeping censored MICs, reading collapsed or exact-only determinant effects as lower bounds, and reporting both EA forms next to a constant baseline.

## The single strongest reason to reject (with evidence)
**The paper has no established empirical finding. Its one "supported" result is a simulation whose effect size the authors' own design choices determine. Yet the Abstract, Discussion and Conclusion turn this into practical recommendations.**

Evidence:
- **Table 8 / results/a7/statistics_a7.json.** Seven of the eight registered contrasts (F1–F6, F8) are "not established". This includes every real-data contrast behind the title question: the discard penalty F1 and F2, interval vs collapse F5 and F6, and learner vs rule F3 and F4.
- **The only supported contrast, F7, is simulation W3** (scripts/a7_e9_sim.py). Family shifts are drawn as `rng.integers(0, 11)`, i.e. 0–10 dilutions, with no clipping to the panel. As the paper says, this pushes 208 of 221 families to having most carriers above the panel.
  - I re-read results/a7/w3/*.csv. In 1,901 of 4,420 family–replicates (43%), **every** carrier is right-censored. There the interval estimate is identified only through co-occurrence and the ridge penalty (l2 = 1e-3 in `LinearInterval`, L-BFGS maxiter 500).
  - In that stratum, the interval estimator's error falls steadily with the size of the true (oracle) shift: +1.90, +1.22, +0.90, 0.00 and −0.83 dilutions for oracle shifts ≤2, 2–4, 4–6, 6–8 and >8. That is the signature of estimates pulled toward a fixed value, not of unbiasedness.
  - The headline "bias +0.10" is therefore partly an average of cancelling errors, and it depends on the chosen 0–10 range being centred where the penalised extrapolation lands.
- **The collapse rule caps any right-censored reading at 2× the limit.** Its understatement grows almost mechanically with how far the simulated shifts exceed the panel: collapse error −0.54, −2.66, −3.85, −5.08 and −6.31 across the same oracle strata. The size of F7 (1.46 dilutions) is a function of the simulated shift range, not an empirical quantity.
- **Testing a simulation contrast with a t-test over six genus means is not a meaningful hypothesis test.** The p-value depends on design and replicate count chosen by the investigators. My recomputation from results/a7/w3_family_level.csv reproduces the reported value (F7 = 1.458; unadjusted p = 0.0013; ×8 Holm gives 0.010).
- **On real exact MICs censored synthetically (A6 T2), the interval likelihood's advantage was not shown** (+0.14, CI −0.48 to +0.76). Both estimators understated the reference shifts.
- **Despite this, the Abstract states as advice:** "Censored MICs should be kept in training sets, and determinant effects estimated from collapsed or exact-only MICs should be read as lower bounds". Discussion §4 gives "three suggestions". The first rests on F1/F2 (not established), measured against a comparator nobody uses. The second rests on F7 (above). The third rests on a descriptive EA disagreement.

The paper's honesty (the hedge "these are hypotheses for confirmation") does not turn a set of unestablished or design-determined results into a publishable contribution for an applied microbiology journal. Remedy: confirm F1 and F7 on an independent collection where real MICs extend beyond the usual panels (e.g. extended-range CRyPTIC-like plates or reference-lab MICs). That requires new data.

## Overall assessment
This is a very carefully hedged and transparent re-analysis, and the reporting of deviations is exemplary. But after seven amendments, 44 review rounds and 2,838 test-set accesses, the result is a manuscript in which:
- the registered hypotheses (RQ2b on bAcc, RQ3) failed;
- the replacement analyses were designed after failure;
- the inference framework (genus-level, F1–F8 Holm family) was chosen after results were seen (D15);
- nothing on real data survives correction.

The practical message ("don't throw away 78% of your data") is close to self-evident. The realistic comparator, a classifier trained on all categories, shows no difference. The main tables and figures still display numbers under a categorical truth the authors call erroneous. The Generative AI statement says no human has verified the content. I recommend rejection.

## Issues

### R44-1 — FATAL — No established real-data finding; the sole supported contrast is design-determined
- **Location:** Abstract; §3.4; §4; §5; Table 8 F7; scripts/a7_e9_sim.py.
- **Evidence:** See above. Recomputed F7 = 1.458 (p_unadj 0.0013). 43% of family–replicates have 100% right-censored carriers. The interval error trend by oracle size runs from +1.90 to −0.83 (Python over results/a7/w3/*.csv).
- **Why it matters:** The conclusions and recommendations have no confirmatory support. The simulation advantage scales with the assumed shift range.
- **Fix:**
  - Remove the prescriptive recommendations from the Abstract and Conclusion, or confirm them on independent data.
  - Report W3 stratified by censoring share and oracle size, and run it with shift ranges of 0–3, 0–6 and 0–10.
  - Report sensitivity to l2.
  - Stop attaching p-values and Holm "support" to simulation contrasts.
- **Needs new experiment:** y.

### R44-2 — MAJOR — Most displayed numbers use the superseded truth and anti-conservative inference
- **Location:** Figures 4–6 legends; Tables 2–7, S2, S4; §3.3 ("Holm p = 0.002", "Holm p < 0.001"), §3.5 ("Holm p = 0.017", "0.023", VME Holm p = 0.002), §3.7.
- **Evidence:** Figure legends state that the intervals "use the categorical truth before the amendment-A7 correction; they are descriptive only". Only Table 8 is corrected.
- **Why it matters:** Readers see headline Holm p-values the authors themselves disown. Text and figures mix two truths and three inference frameworks.
- **Fix:** Regenerate every main table and figure under the corrected truth with the genus-level framework, and move superseded analyses to the supplement.
- **Needs new experiment:** n (re-scoring only).

### R44-3 — MAJOR — The learner-vs-rule null is driven by a leaky test set; on independent isolates the rule leads in every genus
- **Location:** §2.5, §3.5, §3.8, §4.
- **Evidence:** results/a7/statistics_a7.json, `locked_test|independent|aft_rule|t05|v7`. Genus means are −0.042, −0.060, −0.093, −0.059, −0.019 and −0.000; CI −0.080 to −0.011; p 0.020. The same contrast is −0.002 on the full locked test, where 66% of isolates come from a training institution and 52% share a SNP cluster.
- **Why it matters:** This is the clearest real-data signal in the paper. It suggests learners exploit institution or lineage structure. Excluding it from family F and calling the result "no difference" understates it.
- **Fix:**
  - Make the independent subset a co-primary evaluation.
  - Report the per-task n (about 21 isolates per task) and its instability.
  - State plainly that learners did not generalise better than the rule.
- **Needs new experiment:** n.

### R44-4 — MAJOR — Post hoc inference framework and self-administered registration
- **Location:** §2.10 (D15), §2.11, §2.12.
- **Evidence:**
  - The switch from task medians to genus means was made after results (D15).
  - The F1–F8 family was defined at A7.
  - A1–A7 were registered within five days in the authors' own repository, by the same AI agent that ran the analyses and the simulated reviews.
  - The A3 analyses that now "carry the title" were added after RQ2/RQ3 failed.
- **Why it matters:** Commit timestamps in a repository the agent controls are not independent registration. Every p-value is exploratory.
- **Fix:** Drop confirmatory language ("supported", Holm verdicts) entirely and present everything as descriptive, or re-register externally (OSF) and test on new data.
- **Needs new experiment:** n.

### R44-5 — MAJOR — Strawman headline comparison and limited novelty
- **Location:** Abstract; §3.2; §4 paragraph 1; Introduction.
- **Evidence:** The exact-only arm keeps a median 22% of records and is often nearly single-class (8 tasks). The authors concede that "no one would deploy" it. The realistic comparator differs by +0.020 (F4, not established).
- **Why it matters:** That discarding censored data biases MIC analyses is known (Hammel 2003, cited). Interval regression for determinant effects exists (Lipworth 2025; CRyPTIC). Censored-likelihood comparisons on K. pneumoniae exist (Shuaibu 2026; Batisti Biffignandi 2024). What remains new is a cross-species audit with null results.
- **Fix:** Reframe as a negative/benchmark report and lead with the comparison against all-category classifiers.
- **Needs new experiment:** n.

### R44-6 — MAJOR — Incomplete and unaccountable submission
- **Location:** Back matter.
- **Evidence:**
  - "Until this sentence is completed by the authors, no human verification has taken place".
  - "[AUTHORS: insert exact model name]", "[REPOSITORY URL]", "[Zenodo DOI]", "[CRediT roles…]", "[Funding…]".
- **Why it matters:** Frontiers requires accountable human authors and accessible data. The data availability statement is currently unfulfillable.
- **Fix:** Complete all of these fields, deposit to Zenodo, and have the human authors verify the content.
- **Needs new experiment:** n.

### R44-7 — MAJOR — Fragile few-cluster inference with unexplained equal genus weighting
- **Location:** §2.10; Table 8.
- **Evidence:**
  - Staphylococcus (2 tasks) and Escherichia (20 tasks) get equal weight.
  - The E1/S2 analyses have 5 genera (4 df).
  - The Webb wild-cluster bootstrap with 6 clusters gives p 0.002 for F1 against a sign-flip floor of 0.031 and t-test p 0.012. With 6 clusters the WCB has very few distinct draws and is unreliable.
- **Why it matters:** Verdicts hinge on 6 data points. A mean of unequal-size, heterogeneous genus means is not obviously the estimand of interest.
- **Fix:**
  - Justify the estimand.
  - Report task-weighted and genus-weighted results side by side.
  - Drop the WCB p-values or show their discreteness.
  - Consider a random-effects meta-analysis over genera with a Hartung–Knapp adjustment.
- **Needs new experiment:** n.

### R44-8 — MODERATE — W3 estimator weakly identified; reported bias averages cancelling errors
- **Location:** §3.4; src/bpdrift/models.py `LinearInterval`; scripts/a7_e9_sim.py.
- **Evidence:** In fully right-censored replicates, interval error by oracle stratum is +1.90 / +1.22 / +0.90 / 0.00 / −0.83. Correlation of the interval estimate with the oracle is 0.54 there, against 0.90 in partially censored families. Mean absolute error in fully censored replicates is 1.9 dilutions.
- **Why it matters:** "Close to the complete-data estimate" is true only on average. Individual estimates there are poor.
- **Fix:** Show the error by stratum. Exclude, or separately report, families with ≥95% of carriers censored in every replicate.
- **Needs new experiment:** y (re-run of the simulation).

### R44-9 — MODERATE — Class counts and per-task error rates missing from the main text
- **Location:** Table 1; Table 2; §3.5.
- **Evidence:** Table 1 gives per-species isolate counts only, with no per-task R/S/censored counts. VME/ME are pooled or medians only. Only 5/53 tasks meet acceptance limits, but per-task VME CIs are absent.
- **Why it matters:** Patterns A2 and A4: resistant-class recall under imbalance is a clinical safety issue.
- **Fix:** Add a main-text per-task table with n_R, n_S, % censored, and VME/ME with CIs for AFT and the rule.
- **Needs new experiment:** n.

### R44-10 — MODERATE — Method, platform and catalogue-version confounding not modelled
- **Location:** §2.2; §4.
- **Evidence:**
  - Platforms are 46% Sensititre, 12% Vitek, 11% Phoenix and 31% unknown.
  - There are 6 AMRFinderPlus database versions, and they differ between splits.
  - The external set is 66% EUCAST, against 7% in training.
- **Why it matters:** The external "validation" mostly measures a change of method and standard, not generalisation over time (patterns A3, E3).
- **Fix:** Re-genotype with one database version. Stratify or adjust results by platform and standard.
- **Needs new experiment:** y.

### R44-11 — MODERATE — Human clinical breakpoints applied to non-human isolates
- **Location:** §2.4; §3.8; §4.
- **Evidence:** Acknowledged in the Limitations. The non-human subgroup has a higher bAcc (0.930).
- **Why it matters:** Labels for animal, food and environmental isolates should use ECOFFs. This also inflates apparent accuracy.
- **Fix:** Run an ECOFF-based sensitivity analysis, or restrict to human clinical isolates for the categorical analyses.
- **Needs new experiment:** y.

### R44-12 — MODERATE — Lineage structure diagnosed but not used in the primary split
- **Location:** §2.5; §3.8.
- **Evidence:**
  - Without the rule indicator, the median share of top-10 SHAP mass on drug-relevant determinants is 42%.
  - The determinant count is among the top 10 features in 45 tasks.
  - 52% of locked-test isolates share a SNP cluster with training isolates.
- **Why it matters:** Pattern B1. The cluster-disjoint re-scoring is a post hoc subset, not a lineage-blocked design.
- **Fix:** Use a SNP-cluster-blocked split as the primary evaluation.
- **Needs new experiment:** y.

### R44-13 — MODERATE — Length and readability
- **Location:** Whole manuscript, especially §3.3.
- **Evidence:**
  - About 11,000 words of main text and 8 main tables.
  - Paragraphs interleave registered, post hoc, pre- and post-correction, species-cluster and genus-level estimates. §3.3 alone contains over 30 numerical estimates.
- **Why it matters:** Pattern H4. A Frontiers reader cannot extract the evidence.
- **Fix:** Cut to the corrected primary analyses and move the study history and superseded estimates to the supplement.
- **Needs new experiment:** n.

### R44-14 — MINOR — Inconsistent counts
- **Location:** §3.2, §3.4, Table 4.
- **Evidence:** The E2 control reports 52 tasks, against 53 elsewhere. The SNP-cluster Spearman 0.92 is computed "over all 221 estimable families", but the real-data analysis has 155 families.
- **Fix:** Explain the denominators.
- **Needs new experiment:** n.

### R44-15 — MINOR — Simulated LLM reviews described as part of the methods
- **Location:** §2.11, §2.13.
- **Why it matters:** These reviews are irrelevant to the science and confuse provenance.
- **Fix:** Move them to a provenance note in the supplement.
- **Needs new experiment:** n.

### R44-16 — MINOR — Figure 3 title vs panel content
- **Location:** Figure 3 legend.
- **Evidence:** Panel C shows real-data differences relative to interval estimates that are "not identified", while its title quotes the simulation bias.
- **Fix:** Separate the simulation and real-data panels.
- **Needs new experiment:** n.

## Checklist against real_reviewer_patterns.md
| Pattern | Status | Comment |
|---|---|---|
| A1 censoring / breakpoint edition | Addressed | Strong; editions are versioned. |
| A2 class imbalance / VME | Partial | Pooled VME only; per-task VME CIs missing (R44-9). |
| A3 phenotype heterogeneity | Partial | Platforms not modelled (R44-10). |
| A4 per-class counts in main text | Not met | R44-9. |
| B1 lineage | Partial | Diagnosed; no lineage-blocked primary split (R44-12). |
| B2 leakage / duplicates | Partial | 66% same-institution test isolates; independent subset favours the rule (R44-3). |
| B3 site confounding | Partial | Held-out submitters are not independent. |
| C1 external validation | Partial | External set confounded by method and standard (R44-10). |
| C2 metrics | Mostly met | bAcc, VME, ME, ECE, two EA forms. |
| C3 uncertainty | Met, but fragile | 6-cluster intervals (R44-7). |
| C4 split / CV / tuning | Met | |
| C5 overfitting | Not an issue | Low-dimensional features. |
| C6 multiple testing | Met formally | The family itself was defined post hoc (R44-4). |
| D1 rule baseline | Met | The rule is test-informed. |
| D2 null baseline | Met | Constant predictor. |
| D3 prior methods | Partial | No head-to-head comparison with published MIC predictors (Nguyen, Gerada). |
| E1 / E2 representativeness, sampling bias | Partial | USA-dominated. |
| E3 temporal drift | Not tested | Admitted. |
| F1 feature biology | Partial | SHAP shows non-specific features. |
| F2 overstated claims | Not met | Recommendations exceed the evidence (R44-1). |
| F3 strain markers | Partial | |
| G1 data deposit | Not met | URL and DOI are placeholders (R44-6). |
| G2 / G3 versions | Met | Except mixed AMRFinderPlus database versions. |
| H1 TRIPOD-style reporting | Partial | |
| H2 clinical claims | Mostly cautious | |
| H3 novelty | Weak | R44-5. |
| H4 clarity | Poor | R44-13. |
| H5 figures | Acceptable | Superseded truth shown (R44-2). |

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 5 |
| Statistics | 4 |
| Reproducibility | 6 (code complete; deposit missing) |
| Clarity | 3 |
| Journal fit | 4 |

## Recommendation
**Reject.**

| Severity | Count |
|---|---|
| FATAL | 1 |
| MAJOR | 6 |
| MODERATE | 6 |
| MINOR | 3 |
| **Total** | **16** |
