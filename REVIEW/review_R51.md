# Review R51: associate editor (manuscript v9)

Journal and section: Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy.
Manuscript: "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis".

Materials read: REVIEW/kit/manuscript.md, supplementary.md, all main and supplementary tables, Figures 3 and 4, experiments/PREREGISTRATION.md (protocol, deviations D1–D18), src/bpdrift/experiment.py, metrics.py and models.py (scoring code), and committed results (results/a7/statistics_a7.json, r45_descriptives.json, main_v7_task_level.csv, rescore_task_level.csv). I ran analyses only on committed per-task results, with no new test-set evaluation. I checked the manuscript against every pattern in REVIEW/real_reviewer_patterns.md.

## Summary of the submission

The authors linked about 30,000 NCBI isolates with antibiograms to AMRFinderPlus genotypes, giving 53 species–drug tasks. They compared three ways of handling censored MICs in training: an interval likelihood (XGBoost AFT), collapsing censored values to exact numbers, and discarding them. They also compared learners against a catalogue rule. The study began as a registered benchmark. Both test sets were evaluated many times (2,846 logged accesses) before errors were corrected. The estimand, the unit of inference (genus, n = 6) and the Holm family of eight contrasts were fixed after results were known. After correction, no real-data contrast is "established". The authors therefore present every finding as a hypothesis.

The authors are very candid about this history, but candour does not supply missing evidence. I asked the question set by the section: would this survive review here, and do the conclusions follow from the evidence? My answer to both is no, for the reasons below. Several of these points were missed or tolerated in earlier rounds.

## FATAL issues

**R51-1. No human author has taken responsibility for the work, and the back matter is a template.** Author Contributions, Funding, the repository URL, the Zenodo DOI and the AI model name are all placeholders. The Generative AI Statement says so explicitly: "Until this sentence is completed by the authors, no human verification has taken place." Section 2.13 states that an autonomous agent "selected the journal and the topic" and wrote the code, statistics and text. Frontiers policy, like COPE and ICMJE, requires accountable human authors who have verified the work, and an AI system cannot be an author. As submitted, this is a desk rejection irrespective of the science. The data-availability statement also gives no working link (pattern G1).

**R51-2. No untouched confirmation, so every conclusion rests on reused, test-informed data.** The following facts are all taken from the authors' own text:
- The locked and external sets were evaluated before the errors were corrected, with 2,846 task–method accesses in total.
- Some re-scorings were logged only retrospectively (D16), and some were not logged at all before amendment A4.
- The rule comparator was recoded after the first test results were seen.
- The hierarchical features were designed from test-set errors.
- The analyses that "carry the title" (re-censoring, discard controls, simulations) were added after the registered hypotheses failed.
- Seven amendments were made within five days, four of them partly to satisfy "an internal benchmark of the manuscript against recent articles in the target journal" on novelty (S1).
- The genus estimand, the inference unit and the Holm family were chosen after the results were seen (D15; Section 2.10).

The authors respond by calling everything a hypothesis. That is honest, but the result is a paper whose real-data conclusions are all "not established" and whose test sets can no longer confirm anything. The authors themselves mention a pending independent confirmation (e.g. EBI/BV-BRC isolates, or NCBI isolates deposited after the 29 November 2026 freeze). A frozen, pre-specified evaluation on such data is the minimum needed before this journal could publish directional practice recommendations (Discussion, final paragraph).

## MAJOR issues

**R51-3. The abstract misreports the registered outcome and calls a post hoc family "registered".**
- The protocol (PREREGISTRATION §10) declares RQ2 supported if the AFT model beats both collapse comparators, after Holm correction, on bAcc *or* on interval-aware EA, using task-level Wilcoxon tests.
- I applied this registered analysis to the committed corrected-truth results (results/a7/main_v7_task_level.csv). For interval-aware EA, the AFT model beat censored-as-exact regression by a mean of +0.042 (Wilcoxon p = 0.0002) and beat the AFT model on collapsed values by +0.037 (p = 0.0009). Both survive Holm correction over three comparisons, so RQ2 is formally met on the corrected truth.
- The manuscript acknowledges this only for the superseded truth (Section 3.3). The Abstract and Introduction say instead that the registered likelihood hypothesis "was not supported".
- The authors' reasons for discounting interval-aware EA may be sound: it is lenient by construction for censored records (metrics.py counts any prediction beyond the limit as agreeing). But then the abstract must say "met by the registered rule, which we judge invalid", not "not supported".
- Likewise, the Abstract's "registered family of eight contrasts" contradicts Methods 2.10: "The family was fixed after all but the simulation contrast had been seen."

**R51-4. Claims are held to different standards.** The Abstract and Conclusion state flatly that the likelihood "lowered agreement with exactly measured MICs". The pre-declared family contrast for exactly this (F6, locked test) is −0.083 (CI −0.228 to +0.061, Holm p 0.477): not established. The flat statement draws on a cross-validation estimate outside the family (−0.139). Similarly, the most quotable result in the Abstract (AFT model minus the rule on independent isolates, −0.046) lies outside the family and has an unadjusted p of 0.020. The authors call favourable large effects (the discard penalty of 0.17) "not established", but state unfavourable effects outside the family as facts. One evidentiary standard has to apply throughout the Abstract, Discussion and Conclusion.

**R51-5. Inference with six equally weighted genera is fragile and in places misleading.** Several of these points need a reanalysis:
- **Equal weights.** Staphylococcus (2 tasks, one locked-test laboratory) carries the same weight as Escherichia (20 tasks).
- **Uninformative genus means.** For F6, the Staphylococcus genus mean is exactly 0.000. It comes from a single task (gentamicin) in which every method scores an exact EA of exactly 0.500, which suggests only a handful of exact records. That 0.000 still makes up a sixth of the estimate.
- **Weighting changes the answer.**

| Contrast | Mean over genera | Mean over tasks | Source |
|:--|--:|--:|:--|
| F3 (AFT minus rule) | −0.002 | −0.012 | statistics_a7.json |
| F6 (interval likelihood minus collapse, exact EA) | −0.083 | −0.143 | statistics_a7.json |

  The task-level exact-EA difference is −0.143 with Wilcoxon p = 5×10⁻⁶ (my computation).
- **Non-independent units.** 77% of locked-test isolates come from submitter groups that span genera, so the six units are not independent. The authors concede that the intervals are therefore too narrow.
- **Observed-power reasoning.** The "minimum detectable effect" is computed from the observed SD of the same genus means.

The genus approach is at once too conservative (n = 6, sign-flip p cannot fall below 0.031) and anti-conservative (shared laboratories), and the verdict depends on which test is used (Section 2.10). A statistician will require an isolate-level or task-level mixed-effects model: crossed random effects for genus/species, drug and test laboratory, with weights for task size. That would replace the current mix of t, sign-flip, wild-bootstrap, species-bootstrap and Wilcoxon results. Registered and post hoc analyses should be shown side by side in one table.

**R51-6. The clinically most important metrics are still scored against the superseded truth.** The A7 correction changed the categorical truth, but the following were not re-scored:
- very-major and major error rates;
- acceptance counts (Table 2, Figure 7B);
- calibration (ECE) and the Brier score;
- breakpoint portability (Table 6, Figure 6);
- the fresh-task confirmation of hierarchical features;
- three hierarchical learners;
- the Figure 3B decomposition.

Table 2 places v7 bAcc next to v2 VME/ME in the same row. Figure 3B shows a discard penalty of 0.209 (shared configuration, v2 truth), while the text gives 0.170. Readers cannot tell which numbers describe the same models under the same truth. All of these can be recomputed from stored predictions; this is a re-scoring, not a new model fit.

**R51-7. Clinical readers cannot interpret the results** (patterns A2, A4 and C2).
- **Primary metric.** The primary metric is bAcc at a threshold of 0.5, with intermediate results lumped into non-susceptible.
- **Missing error reporting.** None of the following is in the main text: categorical agreement, minor errors, per-drug VME/ME with counts of resistant isolates and CIs, or predictive values.
- **Error rates and acceptance limits.** The reported error profile (superseded truth) is clinically decisive:
  - At the registered threshold, the AFT model misses resistance about twice as often as the rule (VME 7.7% vs 3.6%).
  - Only 5 of 53 tasks meet the VME ≤1.5% / ME ≤3% acceptance limits with the AFT model, and 8 with the rule.
  - On the external set the rule's ME is 23.1%.
  - Accuracy is lowest on human clinical isolates (median 0.853).

  None of this appears in the Abstract.
- **What is needed.** For this section, the Abstract and main text need a per-species–drug table of R/I/S counts, CA, VME, ME and minor errors with CIs for the rule and the best learner, plus a plain statement that no method approaches diagnostic acceptance.

**R51-8. The task panel is clinically unrepresentative, and breakpoints are applied out of context.**
- **Gaps in the panel.**
  - S. aureus contributes only clindamycin, phenotyped without inducible-resistance testing (AFT bAcc 0.59), and gentamicin.
  - There is no oxacillin/cefoxitin–mecA task, the canonical genotype–phenotype pair.
  - P. aeruginosa contributes no main task.
  - Salmonella has no fluoroquinolone or azithromycin task.
- **Out-of-context breakpoints.** Most Salmonella and Campylobacter isolates come from animals or food, yet human systemic breakpoints are applied to them. ECOFFs are the appropriate reference there, as the authors acknowledge.
- **Prevalence shows enrichment sampling.** In E. coli–cefotaxime, 93% of training records are non-susceptible, against 74% in the locked test and 15% in the external set. Public deposits are enriched for resistant isolates (pattern E2), so prevalence-dependent errors and any claim about "public data" do not transfer to clinical populations.

The authors must justify the task panel clinically and restrict their conclusions accordingly, or add ECOFF-based analyses for non-human isolates.

**R51-9. The main test is mostly internal validation, and genotype-calling drift is unaddressed** (patterns B1, B2 and C1).
- **Overlap with training.** Of the locked-test isolates, 66% share an institution with training, 64% a BioProject and 52% a SNP cluster. Only 948 are independent of training, and 255 of these are S. aureus from a single laboratory (rescore_task_level.csv).
- **The independent-isolate result.** The one result that bears on generalisation (the rule is better on independent isolates) lies outside the family. Species, drug mix, prevalence and laboratory all differ between the independent and related subsets.
- **Genotype-calling drift.** Genotypes come from six AMRFinderPlus database versions that "differ between splits", and the authors did not re-genotype. Allele-level learners are especially exposed to renamed or new alleles. This drift could explain both the external-set decline and the rule's advantage on independent isolates.
- **What is needed.**
  - Re-call all genomes with one AMRFinderPlus version.
  - Make lineage- and laboratory-disjoint evaluation primary.
  - Add a lineage diagnostic, for example performance within clades. The number of determinants carried, a non-specific feature, is among the top ten SHAP features in 45 of 53 tasks.

**R51-10. The comparators are home-made, and published methods are missing** (patterns D1 and D3). The "AMRFinderPlus rule" is the authors' own mapping of subclasses to drugs, revised after the first test results were seen. Its training bAcc ranges from 0.829 to 0.874 depending on coding. There is no comparison with established genotype-to-phenotype tools (ResFinder/PointFinder phenotype tables, the AMRFinderPlus class/subclass calls used as is) or with published genome-to-MIC models (e.g. the k-mer XGBoost models of Nguyen et al. 2018/2019, or Batisti Biffignandi et al. 2024) on the same splits. An ML-methods reviewer will ask for at least one such baseline and for the rule frozen as it stood before the test.

**R51-11. Tuning choices confound the censoring comparison, including the analyses that carry the title.**
- **Shared configuration.** The re-censoring experiment (Figure 3A, the "breakpoint-straddling" mechanism) fits both treatments with the configuration tuned for the AFT model. On real censoring, the authors show that the choice of shared configuration alone moves the likelihood's gain from +0.028 to +0.001.
- **Scale tuned on bAcc.** σ is tuned on bAcc, which by the authors' own account lowers exact EA (0.62 to 0.41).
- **Unequal search.** The AFT model has two more hyperparameters than the regression comparators but the same budget of 12 configurations.
- **Tuning details.** Tuning uses seed 0 only.
- **Fold count.** Inner CV is GroupKFold with k = min(5, number of submitters) (experiment.py, inner_folds), so tasks with three or four submitter groups get three or four folds, not the "5-fold" stated in Section 2.8.

The re-censoring needs repeating with each treatment tuned on its own data (or nested tuning) before the mechanism is stated even as a hypothesis.

**R51-12. MIC prediction is no better than a constant, which undercuts the paper's rationale.** Exact EA (Table 2) is the agreement measure clinical microbiologists use:

| Model | Locked test | External set |
|:--|--:|--:|
| Majority/modal predictor | 0.649 | 0.667 |
| AFT model | 0.572 | 0.465 |
| Hierarchical AFT model | 0.500 | 0.415 |

Breakpoint portability, the stated reason for predicting MICs rather than categories, offered no advantage (Table 6), and that analysis is itself on the superseded truth. The Abstract mentions neither fact. A clinical reader would conclude that these genotype-to-MIC models do not predict MICs. That should be the headline, or the framing should change.

**R51-13. The contribution is thin, and the manuscript is hard to read for this audience** (patterns H3 and H4).
- **What is new.** The attenuation from substituting limits is textbook (Greene 1981; Helsel 2006; Hammel 2003). The simulation's p-value "describes the design"; the real-data size of the bias is "unknown"; and the mechanistic explanation rests on synthetic re-censoring with a shared configuration. What remains new is an audit plus a set of nulls. That may be publishable, but as a short data and negative-results report, not as an 8,400-word methods paper.
- **Density and jargon.** The text is saturated with internal labels (F1–F8, A1–A7, D15–D17, W3, v2/v7, RQ2b, "superseded truth"), stacked hedges and paragraph-length figure legends. Section 3.3 alone mixes seven inferential frames.
- **Who can read it.** A clinical microbiologist cannot extract a take-home message, and the Discussion's three "hypotheses for practice" are not tied to effect sizes a laboratory could act on.

## MODERATE issues

**R51-14. The external set is neither temporal nor adequately powered per genus.** It contains 37 Salmonella and 26 C. coli isolates, each from a single submitter. 66% of its records follow EUCAST, against 7% in training. Its genus means are therefore unstable, and its exact-EA results are dominated by method shift.

**R51-15. The second practice hypothesis contradicts the authors' own results.** It recommends obtaining determinant effects "with an interval likelihood and read as lower bounds". But the interval estimates are unidentified when carriers are right-censored: 31 exceed eight dilutions, with a maximum of 18.7. They overshoot under misspecified residuals (+0.24 with logistic, +0.61 with t residuals), and on re-censored real MICs they offer no advantage. It is the collapsed and exact-only estimates that behave like lower bounds; the interval estimates do not.

**R51-16. Results depend on the operating point, and the Abstract foregrounds the favourable one.** At the training-prevalence threshold:
- AFT minus the CLSI 2026 classifier is −0.035;
- AFT minus the rule is −0.027, below zero in all 6 genera;
- the AFT model is no longer non-inferior to the classifier.

The registered comparison of VME at matched ME could not be run because out-of-fold predictions were not stored (D11). A threshold-free comparison (precision–recall curves, or VME at a fixed ME) is needed.

**R51-17. The ±0.02 bAcc equivalence margin is unjustified.** The margin and the non-inferiority conclusions depend on it, but it is neither clinically nor statistically motivated, and no margin is given for VME, the error that matters clinically.

**R51-18. Phenotypic reference heterogeneity is not modelled** (pattern A3). Platforms include Sensititre (46%), Vitek (12%), Phoenix (11%) and unknown (31%). Automated systems have narrower ranges and known biases near breakpoints, which is exactly where 72% of the AFT errors fall. The broth-microdilution-only sensitivity analysis is underpowered (CI −0.008 to 0.430). Method should at least be a stratification variable.

**R51-19. Unexplained very major errors are not investigated.** 47% of very major errors occur in isolates with no catalogued determinant, and no further analysis is offered. These could be phenotypic error, efflux or porin changes, heteroresistance, or annotation gaps. The authors should audit a sample, for example duplicate testing records or the MIC distance to the breakpoint.

**R51-20. AI-generated "peer review" and journal benchmarking shaped the analysis.** Section 2.12 and S1 describe "simulated peer reviews" generated by the same AI, and amendments made to beat an internal novelty benchmark against the target journal. Calling these peer review is misleading. Optimising analyses toward perceived acceptability is a researcher-degrees-of-freedom problem that should be stated plainly in the main text, not only in the supplement.

**R51-21. Hierarchical features are the best-performing method, but their status is ambiguous.** The hierarchical AFT model has the highest bAcc (locked 0.904, external 0.882). Its external gain is +0.053 (CI +0.014 to +0.093). It is test-informed, and its registered confirmation failed on 15 tasks scored on the superseded truth. The paper neither uses this signal nor tests it cleanly; it should be either confirmed on fresh data under the corrected truth or removed.

**R51-22. The breakpoint audit uses CIs that ignore clustering.** The audit CIs resample records rather than isolates or submitters (D9), and drift cannot be separated from laboratory error. The claimed disagreement rates (e.g. 42% for K. pneumoniae–polymyxin B) are largely definitional, because CLSI has no susceptible category for these drugs. They should be shown separately.

**R51-23. Reporting standards are not met** (patterns H1 and A4). There is no TRIPOD/TRIPOD-AI checklist. The main text has no per-task table of R/S/censored counts. Missing-data handling (indeterminate records, QC exclusions per task) is not tabulated.

## MINOR issues

**R51-24. Counts are inconsistent across sections.**
- Fresh tasks: 16 (Section 2.6) vs 15.
- F7 tasks: 50 (Table 8) vs 53 (text).
- Figure 3B: 52 tasks.
- The list of main tables omits Table 8, although the text cites it.
- Methods says "5-fold" while the code uses up to 5 folds.
- Table 1 gives P. aeruginosa 0 main tasks and 6 A1 tasks, without comment in the main text.

**R51-25. Several references need checking or qualifying.**
- Shuaibu 2026 is a Zenodo data deposit whose methods the authors could not read, but it is used to frame the novelty claim.
- Several 2026 preprints carry DOI prefixes that should be verified.
- The Tamma et al. 2022/2023 citations should be checked against volume and year.

**R51-26. Some metrics are reported late or out of place.** The registered Brier score is reported only in the supplement ("not reported until now"), on the superseded truth. ECE is reported for the AFT model, whose probabilities depend on the tuned σ. It should be stated that AFT probabilities are not calibrated by design.

**R51-27. The figures are dense.** Figure 3 mixes truths and configurations, and the legends run to a paragraph each with internal codes. Figure 4's axis label ("AFT minus comparator") is ambiguous for the discard rows. The figures would benefit from fewer panels and self-contained legends (pattern H5).

## What three referees would most likely demand

**Clinical microbiologist**
- A per-drug CA/VME/ME/minor-error table with resistant-isolate counts, in the main text and on the corrected truth.
- Clinically central tasks (mecA–oxacillin; carbapenemases–meropenem in E. coli; fluoroquinolones in Salmonella), or a justification for their absence.
- ECOFF-based analysis of animal and food isolates.
- Stratification by testing method.
- An audit of the very major errors that have no catalogued determinant.
- An explicit statement that nothing meets acceptance limits.

**Bioinformatician / ML methods**
- A single AMRFinderPlus version for all genomes.
- Lineage- and laboratory-disjoint evaluation as the primary analysis.
- Published baselines (ResFinder/PointFinder, k-mer XGBoost MIC models).
- The rule frozen as it stood before the test.
- Own-tuned or nested tuning in the re-censoring experiments.
- Hyperparameter budgets equalised for the number of hyperparameters.
- Stored out-of-fold predictions for threshold-matched comparisons.

**Statistician**
- One pre-specified multilevel model replacing the six-genus t-test.
- Registered and post hoc analyses side by side.
- A consistent evidentiary standard in the Abstract.
- No observed-power arguments.
- A justified equivalence margin.
- Re-scoring of all superseded-truth results.
- Above all, a frozen confirmation on genuinely new data.

## Check against REVIEW/real_reviewer_patterns.md

| Pattern | Status |
|:--|:--|
| A1 breakpoints and censoring | Addressed well, apart from the out-of-context breakpoints (R51-8) |
| A2 class imbalance | Partly: VME is reported but on the superseded truth and pooled (R51-6, R51-7) |
| A3 reference heterogeneity | Not addressed (R51-18) |
| A4 per-class counts | Not in the main text (R51-23) |
| B1 lineage | Partly (R51-9) |
| B2 leakage | Partly: twins were removed, but the main split is mostly related to training (R51-9) |
| B3 site effects | Partly (laboratory spread reported) |
| C1 external validation | Weak (R51-9, R51-14) |
| C2 metrics | Partly (R51-7) |
| C3 uncertainty | Over-supplied but incoherent (R51-5) |
| C4 CV documentation | Inconsistent (R51-11) |
| C5 dimensionality | OK |
| C6 multiple testing | Post hoc (R51-3, R51-5) |
| D1 rule baseline | Present but test-informed (R51-10) |
| D2 null model | Present, and it wins on exact EA (R51-12) |
| D3 published methods | Missing (R51-10) |
| E1 and E2 representativeness and sampling bias | Under-addressed (R51-8) |
| E3 temporal drift | The external set is not temporal (R51-14) |
| F1 interpretability | Partly (SHAP on lineage features) |
| F2 claims | Inconsistent (R51-4, R51-15) |
| G1 data availability | Placeholders (R51-1) |
| G2 and G3 pipeline and environment | Good |
| H1 TRIPOD | Missing (R51-23) |
| H2 clinical claims | Appropriately cautious |
| H3 novelty | Weak (R51-13) |
| H4 clarity | Poor (R51-13) |
| H5 figures | Dense (R51-27) |

## What earlier reviewers missed or tolerated

- The registered RQ2 rule is met on the corrected truth, which contradicts the Abstract (R51-3).
- The Abstract's flat exact-EA claim contradicts its own family contrast F6 (R51-4).
- The S. aureus genus contribution is a degenerate 0.000 weighted at one sixth, and weighting choices change the estimates materially (R51-5).
- The constant predictor beats every AFT variant on exact EA, which undercuts the MIC-prediction rationale (R51-12).
- The inner CV is not 5-fold for tasks with few submitters (R51-11).
- The practice recommendation to read interval estimates as lower bounds is the wrong way round (R51-15).
- The submission is not human-accountable (R51-1).

## Recommendation

**Reject.** I would encourage resubmission as a new manuscript.

1. As submitted, the work has no accountable human authors or verification (R51-1). That alone precludes review at Frontiers.
2. On substance, the authors are commendably transparent, but the paper has no established real-data finding. Its test sets have been reused and informed the analysis design. Its estimand, unit of inference and correction family were chosen after the results. Even the registered outcome is misreported in the Abstract (R51-2 to R51-5).
3. For clinical readers, the decisive metrics are on a superseded truth (R51-6, R51-7). The MIC models do not beat a constant on exact MICs (R51-12). The rule matches or beats the learners.

The conclusions in their current form, as directional "hypotheses for practice", do not follow from the evidence at a level this section requires. A resubmission could be considered if it does three things:
- puts human authors in charge and makes the paper much shorter, framed as a data audit plus negative results;
- re-scores everything on the corrected truth and uses a single pre-specified multilevel analysis, re-genotyping with one AMRFinderPlus version;
- confirms the three proposed hypotheses on a frozen, untouched, independent data set.
