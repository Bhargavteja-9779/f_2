# Review R10: Associate Editor synthesis

Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy

Manuscript: "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"

Role: Associate Editor. I cannot see the other reviews, so this report pulls together every concern I could find myself. For each one I checked the manuscript against the code (`src/bpdrift/*.py`, `scripts/statistics.py`), the preregistration (`experiments/PREREGISTRATION.md`), the frozen data (`data/frozen/mic_long_v1.parquet`, `data/splits/*`) and the results (`results/statistics.json`, `results/statistics_A1.json`, `results/task_level.csv`, `results/mechanism_censoring.json`, `results/error_analysis.json`, `results/learning_curve.csv`, `results/test_access_log.csv`). I also checked it against every pattern in `REVIEW/real_reviewer_patterns.md`.

## 1. Editor's summary

The submission has three parts:
1. An audit of public NCBI genome–MIC data: 30,475 isolates, 58% of MICs censored, 2.7% of deposited calls inconsistent with current breakpoints.
2. A preregistered comparison of gradient-boosted interval-censored AFT models against six comparators, across 53 species–drug tasks evaluated on held-out submitter groups and on a later-submission set.
3. A post hoc amendment that adds catalogue-hierarchical features, tested on 16 "fresh" tasks.

The audit is useful and the engineering is careful: frozen data, a test-access log, an amendment registered before evaluation, and a cluster-disjoint sensitivity analysis. The authors also state plainly in the Results that the preregistered primary comparison was null.

**Would this survive review at this journal and section? Not in its current form.** In an ARC-section review, the manuscript would be judged on three things, and it fails each:
- Do the title and abstract match the preregistered evidence? They do not.
- Are the "held-out laboratories" really independent laboratories? They are not.
- Are the error rates reported in the clinical-microbiology terms (CLSI M52 / ISO 20776-2) that this readership expects? They are not, and when computed they are high.

I also found two facts the manuscript does not report:
- On exactly measured MICs, the proposed model's essential agreement is markedly worse than that of the naive comparators. This metric was preregistered.
- The one "significant" breakpoint-portability result exists only because the Holm family was split in a way that differs from the preregistration.

Both directly undercut the headline. The paper could be reframed as an honest data audit plus a mostly negative modelling result, which is what the authors' own preregistration says should happen if the method claims fail. In that form it could be publishable.

## 2. Issues

### R10-1 (MAJOR): Title, abstract and conclusion overstate a study whose preregistered method claims failed
- **Location:** title; Abstract; Section 4, para 1 and the final paragraph; Section 5; `experiments/PREREGISTRATION.md` §9–§10; `scripts/statistics.py:57-59`.
- **Evidence:**
  - Prereg §10: "**Failure:** if neither RQ2 nor RQ3 is supported, the method claim fails; the paper will then report the audit and the negative modelling result honestly."
  - **RQ2 failed.** On the primary endpoint (locked test, CLSI 2026 balanced accuracy), AFT versus censored-as-exact regression gave a median difference of 0.000, Holm p = 0.063. Locked-test essential agreement (EA) gave Holm p = 0.139.
  - **RQ3 was "supported" only through a family split.** Prereg §9 defines one RQ3 Holm family ("RQ3: up to 3"), and Methods §2.11 says "within each research question". The code instead calls `compare()` three times, one per scenario (`statistics.py:57-59`). So the EUCAST→CLSI comparison is never adjusted (p_raw = p_holm = 0.0386, Table 3).
  - Under the preregistered family, the three stale-edition comparisons have raw p = 0.131 (binary_clsi2020), 0.605 (binary_harmonised→EUCAST) and 0.0386 (binary_eucast2026→CLSI). The Holm-adjusted minimum is 0.116, which is not significant. I recomputed this with statsmodels.
  - Even so, the title says the method "transfers across ... breakpoint editions", and the abstract and conclusion present censoring-aware modelling as the reason predictions "remain valid as breakpoints change".
- **Why it matters:** Under the authors' own preregistered rule, the method claim failed. A reader of the title and abstract would conclude the opposite.
- **Fix:**
  - Apply Holm across the preregistered RQ3 family, or disclose the split as a deviation.
  - State in the abstract that neither RQ2 (primary endpoint) nor RQ3 was supported under the preregistered decision rules.
  - Retitle so the title does not attribute transfer to censoring-awareness, for example "Public genome–MIC data are mostly censored and breakpoint-heterogeneous: an audit and a preregistered comparison of MIC-level and binary predictors".
- **New experiment needed:** no.

### R10-2 (MAJOR): Preregistered exact-MIC essential agreement is omitted; AFT is significantly worse than naive comparators on it, and "calibrated MICs" is not supported
- **Location:** Sections 2.10, 3.2 and 4 ("carries calibrated MICs that survive breakpoint changes"); Table 2 and Table 4 (EA columns); prereg §8 ("interval-aware for censored truth, and exact-only subset").
- **Evidence (from `task_level.csv`, column ea_exact, medians over tasks):**

  | Method | Locked-test exact-MIC EA (median) |
  |---|---|
  | AFT | 0.551 |
  | censored-as-exact regression | 0.725 |
  | multiclass | 0.670 |
  | majority predictor | 0.674 |
  | AFT, censored records dropped | 0.857 |

  - Paired over tasks, AFT minus regression is −0.097, with AFT worse in 41 of 52 tasks (Wilcoxon p = 1.6e-6). AFT minus multiclass is −0.056 (p = 1.2e-4).
  - On the external temporal set, AFT is worse than the constant majority predictor (median −0.097, p = 0.006).
  - The interval-aware EA that *is* reported is lenient. For a "≤x" truth, any prediction at or below x+1 counts as agreement (`metrics.py:essential_agreement`), and 39% of records are left-censored.
  - Calibration is not better either. Median locked-test ECE is 0.062 for AFT, against 0.054 for the edition-specific binary classifier and 0.051 for linear interval regression. ECE is computed but never reported.
- **Why it matters:** The paper's case for MIC-level modelling is that it yields usable MICs. On the records where the MIC is actually known, AFT predicts it worse than a constant. "Calibrated MICs" is an unsupported claim.
- **Fix:**
  - Report exact-only EA and ECE for every method, on all evaluation sets, in the main tables.
  - Diagnose the cause (scale parameter tuned for balanced accuracy, argmax of a wide distribution).
  - Remove "calibrated MICs" unless reliability diagrams support it.
- **New experiment needed:** no for reporting; yes, a small one, if the authors want to fix the MIC-level fit.

### R10-3 (MAJOR): The "held-out laboratories" are mostly sub-units of the same national surveillance programme
- **Location:** Section 2.5; Section 3.2; title ("transfers across laboratories"); Section 4 limitations.
- **Evidence (from `isolate_splits.csv`):**
  - *Salmonella:* training is dominated by FDA-CFSAN (2,725) and "FDA (unspecified centre)" (2,192). The locked test is FDA-CVM (2,655) and CDC (1,099). These are NARMS partners using harmonised Sensititre panels. 86% of Salmonella test isolates share a SNP cluster with training.
  - *Campylobacter coli:* training is FDA-CVM and USDA-FSIS; the test is "FDA (unspecified centre)", CDC and FDA-CFSAN.
  - *Campylobacter jejuni:* training is FDA-CVM, FDA and CDC; the test is USDA-FSIS.
  - *S. aureus:* the locked test is one laboratory (Queensland Health, 262 isolates). That covers the 2 v1 tasks and 4 of the 16 "fresh" tasks.
  - Groups holding more than half of a species' isolates were forced into training, so the large reference laboratories never appear as test labs.
  - The "about 20%" test fraction is 40% for Salmonella (3,937 / 9,885) and 27% for C. coli (Table 1).
  - Section 4 admits that the held-out labs "resemble the training ones", yet the title asserts transfer across laboratories.
- **Why it matters:** Lab transfer is a headline claim and the main defence against site confounding (patterns B3 and C1). Holding out a different FDA centre that uses the same NARMS panel and protocol is not an independent-laboratory test.
- **Fix:**
  - Hold out whole programmes: NARMS (FDA/CDC/USDA) as one unit, and WRAIR-MRSN as one unit. Alternatively, hold out by country, or by panel/platform.
  - Report per-held-out-lab results with their panel limits.
  - Remove "across laboratories" from the title unless programme-level holdout supports it.
- **New experiment needed:** yes (re-split and re-evaluate).

### R10-4 (MAJOR): The amendment's primary confirmatory hypothesis failed, but it is reported as "confirmed"
- **Location:** Abstract ("confirmed on 16 tasks that no model had seen"); Section 3.6; Section 4 para 3; Table 5; `statistics_A1.json`.
- **Evidence:**
  - *A1-H1 failed.* AFT-hier versus AFT on the fresh locked test gave p = 0.055 (single-test family). The registered α is 0.05.
  - *The "confirmation" uses a secondary subset.* "Confirmed" rests on the cluster-disjoint subset (p = 0.018), whose bootstrap CI for the median includes zero ([−0.0014, +0.055]).
  - *A1-H2 superiority over the hierarchical binary classifier failed.* p = 0.22, and the mean difference is negative (−0.004 locked test; −0.010 external). Non-inferiority is claimed from the median CI lower bound of exactly 0.000 while the mean favours the comparator.
  - *The task count does not add up.* The fresh set is described as 16 tasks, but the analyses use n = 15 with no explanation.
  - *Four of the fresh tasks are S. aureus,* whose locked test is a single laboratory.
- **Why it matters:**
  - Calling a failed primary test "confirmed" is the kind of overclaim this section's reviewers will reject outright.
  - The data also show the gain is a feature-engineering effect that helps the binary classifier equally. It does not support the censoring-aware method.
- **Fix:**
  - Report A1-H1 as not supported, and drop "confirmed".
  - State that, with hierarchical features, the binary classifier is as good as AFT-hier.
  - Explain the excluded 16th task.
  - Move the cluster-disjoint result to sensitivity analyses.
- **New experiment needed:** no.

### R10-5 (MAJOR): Error rates are not reported in clinical-microbiology terms, and the proposed model has the highest very-major-error rate among the ML methods
- **Location:** Sections 2.10, 3.2 and 3.5; Table 2; `error_analysis.json`.
- **Evidence:**
  - *Non-standard definitions.* "VME" here means non-susceptible (I or R) called S. Intermediate isolates are folded into NS. Categorical agreement and minor errors (CLSI M52 / ISO 20776-2) are not reported.
  - *AFT has the highest VME among the ML methods.* Median locked-test VME is 0.090 for AFT, against 0.067 for regression, 0.070 for the binary CLSI 2026 classifier and 0.080 for multiclass. The AMRFinderPlus rule has VME 0.029.
  - *Pooled record-level AFT VME is high.* It is 16.9% for E. coli, 38% for S. aureus and 8.6% for K. pneumoniae.
  - *Most dangerous errors have no catalogued determinant.* Among NS isolates without one, AFT misses 73%.
  - *The text frames the rule's major errors as its weakness and never states that AFT's VMEs are worse.* FDA/ISO acceptance limits (VME ≤1.5%, ME ≤3%) are not discussed.
- **Why it matters:** The ARC readership and its reviewers (patterns A2 and C2) judge genotype-to-phenotype methods by very-major errors. A method that is less safe than a gene-presence rule needs that stated plainly.
- **Fix:**
  - Report R-only VME, ME, minor errors, categorical agreement and EA, per species–drug, against standard acceptance criteria.
  - Compare methods at matched VME (for example, the rule's VME) or show ROC/PR curves.
  - Discuss safety explicitly.
- **New experiment needed:** no (re-analysis only).

### R10-6 (MAJOR): The "mechanism" result (Section 3.3) is selectively reported and rests on a mis-specified comparator
- **Location:** Section 3.3; Abstract ("gains concentrated in tasks with heavily right-censored MICs"); Figure 4; `mechanism_censoring.json`; `models.py: RegExact.fit`; `experiment.py: exactify`.
- **Evidence:**
  - *The "ambiguity" metric does not correlate.* Two censoring metrics were computed. The "ambiguity-inducing censoring" share has ρ = 0.10, p = 0.46 (`main53|aft_xgb-reg_exact_xgb`).
  - *The text nonetheless uses it.* It quotes "35 tasks with ≥10% ambiguity-inducing censoring, mean gain 0.052 vs 0.013" without a test, and with the non-significant correlation omitted.
  - *The right-censoring result does not replicate on the fresh tasks.* ρ = 0.27, p = 0.32; this appears only in the Figure 4 legend.
  - *The analysis is not preregistered and not labelled post hoc.*
  - *The comparator mis-codes censored values.* `parse_mic` stores ">x" as lo = 2x. `RegExact` then sets y = step(lo)+1, so ">x" becomes 4x, not 2x as Methods §2.8 states. `exactify` likewise produces 4x.
  - *"≤x" values above the breakpoint are coded as exact.* For example, 64 training records of "≤25 mg/L" imipenem for K. pneumoniae. That pushes susceptible isolates into the resistant range.
  - *The large per-task gains come from regression collapses.* Gains of 0.29–0.35 (K. pneumoniae imipenem, ertapenem, levofloxacin; E. coli levofloxacin) are where regression collapses. Linear interval regression and the binary classifiers match AFT.
- **Why it matters:** The only positive "mechanistic" evidence for the censored likelihood partly reflects a naive implementation of the comparator. Selecting one of two metrics also inflates the evidence.
- **Fix:**
  - Report both metrics with tests; label the analysis post hoc; report the fresh-set non-replication in the text.
  - Correct the Methods description (or the code) to 2x.
  - Add a reasonable naive comparator, such as dropping breakpoint-spanning censored records or midpoint imputation.
- **New experiment needed:** yes (one comparator re-run).

### R10-7 (MODERATE): The breakpoint-portability design is conceptually weak, and tuning handicaps the "retrained" EUCAST comparator
- **Location:** Sections 2.8, 2.9 and 3.4; Table 3; `experiment.py: tune()`.
- **Evidence:**
  - *The "stale classifier" is a strawman.* Anyone who holds MICs can relabel and retrain a binary model in about 0.5 s (cost table). Anyone who holds only categories cannot train AFT at all.
  - *The EUCAST "retrained" classifier is tuned on the wrong edition.* Every method's hyperparameters, including `binary_eucast2026`, are chosen to maximise CLSI 2026 balanced accuracy (`tune()` → `evaluate(..., editions=[PRIMARY_EDITION])`). The EUCAST-trained classifier, used as the "retrained" target-edition comparator, is therefore tuned for the wrong edition. Its mean of 0.787 versus AFT's 0.855 is consistent with that.
  - *Non-inferiority margins here were not preregistered* except for binary_harmonised on CLSI 2026.
  - *Task counts drop without explanation.* 21 tasks have differing CLSI/EUCAST breakpoints, but 18 were analysed.
  - *The prose contradicts Table 3.* It says AFT was "numerically above" the 2026-trained classifier, but Table 3 shows a median of −0.000 and 5 wins / 6 losses.
- **Fix:**
  - Tune each edition-specific classifier on its own edition.
  - Frame the benefit honestly as convenience. Retraining is trivial whenever MICs exist.
  - Explain the excluded tasks.
- **New experiment needed:** yes (re-tune two comparators).

### R10-8 (MODERATE): Lineage structure is handled only by a post hoc subset
- **Location:** Sections 2.10 and 4; Table 4 (cluster-disjoint rows).
- **Evidence:** There is no clade-, ST- or cluster-held-out split. The cluster-disjoint analysis is a subset of a submitter split. In Salmonella only 14% of test isolates are cluster-disjoint, and the subset sizes are never reported. There are no diagnostics (pattern B1) showing whether predictions track lineage, for example SHAP mass on lineage-marker determinants such as chromosomal *bla*ADC/*bla*OXA-51-like variants.
- **Fix:** Add a clade- or cluster-grouped split. Report cluster-disjoint subset sizes per task. Add a lineage diagnostic.
- **New experiment needed:** yes.

### R10-9 (MODERATE): Data provenance and label validity
- **Location:** Sections 2.2–2.4.
- **Evidence:**
  - *Off-series values are kept.* About 1,500 records have values off the two-fold series and outside standard E-test half-steps: 25 (383 records), 5, 0.025, 19, 9.5, 304, among others. Some look like zone diameters or entry errors.
  - *Gradient-strip half-steps get the wrong interval.* They are given a two-fold interval (x/2, x].
  - *Many isolates are not human.* By host: dogs 28.6k, chicken 16.9k, cattle and pigs (several thousand each). All are interpreted with human systemic breakpoints. For surveillance, ECOFF-based wild-type/non-wild-type calls would be the natural target, and they are not discussed.
  - *Deposited "SDD" and "NS" are mapped to non-susceptible without justification.*
- **Fix:** Add a cleaning rule for non-dilution values, with a sensitivity analysis. Give a host/source breakdown. Justify the human breakpoints, or add an ECOFF analysis.
- **New experiment needed:** minor re-analysis.

### R10-10 (MODERATE): AMRFinderPlus database version is heterogeneous and confounded with split
- **Location:** Section 2.1; Section 3.5 (unseen alleles).
- **Evidence:**
  - *Version confound in A. baumannii.* 196 of 221 locked-test isolates were annotated with DB 2025-12-03.1 (v4.2.5), while 731 of 824 training isolates used 2026-08-07.1.
  - *The stated version range is wrong.* The manuscript says the DB releases run "between December 2025 and August 2026", but 2,961 records carry 2026-10-29.1, including 98 K. pneumoniae training isolates.
  - *The confound bears on the unseen-allele diagnosis* that motivated the amendment. My spot check suggests the unseen A. baumannii alleles (*bla*ADC variants) are genuine, so this is a confound to rule out, not proven bias.
- **Fix:** Re-annotate all genomes with one AMRFinderPlus/DB version, or show that the results are robust to version. Correct the stated range.
- **New experiment needed:** yes (re-annotation).

### R10-11 (MODERATE): Reproducibility of tuning, and ablations confounded by random configuration draws
- **Location:** `src/bpdrift/experiment.py:133`; Section 2.9.
- **Evidence:**
  - *The configuration seed is not reproducible.* It is `hash((method, species, drug)) % 2**31`. Python randomises string hashing per process unless PYTHONHASHSEED is set, and it is set nowhere in the repository. I ran it twice and got 767626631 and 691714882.
  - *Results depend on re-run order.* The release run was resumed twice ("after thread fix", "after worker restart"), and 4 task–method units were evaluated twice.
  - *Ablations compare different random draws.* Each method, including AFT and its ablations, gets a different random set of 12 configurations. With effects around ±0.001, configuration noise is of the same size as the effects claimed.
  - *The preregistration is a git commit in the project's own repository,* not an external registry.
- **Fix:** Use deterministic seeds (hashlib). Use identical configuration draws for AFT and its ablations. Deposit the preregistration on OSF with the commit hash. Report the variance across configuration draws.
- **New experiment needed:** yes (re-tune with fixed draws).

### R10-12 (MODERATE): Numerical and statistical reporting inconsistencies
- **Location:** throughout.
- **Evidence:**
  - Table 2's p_holm column mixes families: regression shows 0.063 (RQ2 family) while the others use the RQ4 family (regression would be 0.313 there).
  - §3.2: "median 0.858 balanced accuracy for the edition-specific classifier against a rule major-error rate near 0.13" is garbled. 0.858 is a mean; the median is 0.887.
  - §3.2 says AFT beat regression on external balanced accuracy only "before correction", but Holm p = 0.019.
  - EA difference "0.026 dilution": EA is a proportion, not dilutions.
  - Table 3 labels as p_holm the value the text calls raw p.
  - Medians (Table 2) and means (Tables 4 and 5) are used interchangeably.
  - Several "significant" results have bootstrap CIs spanning zero (EUCAST→CLSI; A1 cluster-disjoint).
  - The genes-only ablation is reported as Holm p 0.002 in the text and 0.003 in the table.
  - The test-access count is given as 1,186; the log has 1,341 rows.
  - Development CV used 50 tasks, not 53, without explanation.
  - "Removing point mutations" is listed under "analyses that favoured the censored model", but it is unrelated to censoring.
- **Fix:** Reconcile every number. Use one effect-size statistic consistently, and show both mean and median.
- **New experiment needed:** no.

### R10-13 (MODERATE): The learning-curve inference is unfair and unidentifiable
- **Location:** Section 3.7; Figure 7; `learning_curve.csv`.
- **Evidence:**
  - *Unfair comparison.* AFT-hier (hierarchical features) is compared with comparators without hierarchical features (aft_xgb, binary_harmonised, reg_exact_xgb). binary_harmonised_hier is absent.
  - *Unidentifiable claim.* Subsampling submitter groups reduces both sample size and laboratory diversity, so "broader laboratory coverage, not a larger model" cannot be inferred.
  - *Labelling.* The AFT-hier curve is post hoc on a previously seen test set.
- **Fix:** Add binary_harmonised_hier. Separate n from the number of groups (subsample isolates within a fixed set of groups), or drop the claim.
- **New experiment needed:** yes (small).

### R10-14 (MINOR): Baselines and literature
The class rule (`rules.py: DRUG_KEYS`) is hand-built and undocumented in the paper, and the rule mapping should be given in a supplement. There is no ResFinder/PointFinder, or published MIC-model reimplementation on its original data (pattern D3). Prior public-data genome-to-MIC work on NCBI/PATRIC (e.g. Nguyen et al.) is not benchmarked like for like.

### R10-15 (MINOR): Per-task class counts are not in the main text
Table 1 gives isolates per species but not per task: S/I/R counts, censored counts, or indeterminate counts per edition (patterns A4 and C2).

### R10-16 (MINOR): The temporal set is short and not lab-disjoint
It covers 2025–2026 submissions from overlapping submitters (pattern E3). State this, and report the time span of the training data.

### R10-17 (MINOR): Figures
- Figure 3: panel A's per-row win/loss labels collide with panel B's y-axis labels, and values beyond ±0.3 are clipped without indication.
- Figure 4: the axis label says "training MICs" but the 0.3+ points carry no task labels.
- Add task identifiers for outliers.

### R10-18 (MINOR): Reporting standards and data availability
There is no TRIPOD(-AI) checklist (pattern H1). The repository URL/DOI is not given in the text ("Data Availability Statement" is referenced but absent from the manuscript). Some 2026 citations (Holt; Paidisetty; Aselstyne) need full references.

## 3. Checks against the real-reviewer pattern catalogue

| Pattern | Status in this manuscript |
|---|---|
| A1 (censoring/breakpoints) | Addressed well conceptually. But "I" is folded into NS, and the breakpoints are human systemic ones for largely animal/food isolates (R10-9). |
| A2 (imbalance/minority recall) | Balanced accuracy is used, but VME is high and not discussed (R10-5). |
| A3 (lab heterogeneity) | Partly addressed by the audit. Platform/method effects on labels are not modelled. |
| A4 (per-class counts) | Missing per task (R10-15). |
| B1 (lineage) | Weak (R10-8). |
| B2 (leakage) | The vocabulary is fit on training data. But duplicates across species tasks are not relevant, and BioSample duplicates were handled. Acceptable. |
| B3 (site confounding) | See R10-3. |
| C1 (external validation) | Labs are not independent (R10-3); temporal set is short (R10-16). |
| C2 (metrics) | Partial; exact-MIC EA, ECE and categorical agreement are missing (R10-2, R10-5). |
| C3 (CIs) | Task-level bootstrap is present. Per-task isolate CIs are computed (`task_ci.csv`) but not shown in the main text. |
| C4 (tuning documented) | Documented, but not reproducible (R10-11). |
| C5 (p ≫ n) | Mitigated by the ≥5-count vocabulary. Acceptable. |
| C6 (multiplicity) | Family split deviates from the preregistration (R10-1). |
| D1/D2 (rule and null baselines) | Present. The rule ties with ML on balanced accuracy and is safer on VME; the paper underplays this. |
| D3 (prior methods) | Weak (R10-14). |
| E1/E2 (representativeness/sampling) | Acknowledged. US federal programmes dominate. |
| E3 (temporal drift) | Short horizon (R10-16). |
| F1/F2 (interpretation and overclaiming) | SHAP is reported. Overclaiming throughout (R10-1, R10-4). |
| G1–G3 (reproducibility) | Data and code are present (positive). Hash seed problem (R10-11); DB versions (R10-10). |
| H1–H5 (reporting, clinical claims, context, clarity, figures) | R10-18, R10-5, R10-14, R10-12, R10-17. |

## 4. What three real reviewers would most likely demand

**Reviewer 1: clinical microbiologist / AST specialist**
- CLSI M52 / ISO 20776-2 performance tables per species–drug: categorical agreement, R-only VME, ME, minor errors, EA on exact MICs, and acceptance thresholds.
- An explanation of why AFT's VME exceeds the binary classifier's and the gene rule's.
- Separate handling of the Intermediate/SDD category, rather than folding it into NS.
- Justification for applying human systemic breakpoints to animal and food isolates, and an ECOFF analysis.
- Removal or validation of off-series MIC values.
- Removal of "calibrated MICs" and "transfers across laboratories" unless they are demonstrated.

**Reviewer 2: statistician / ML methodologist**
- Holm correction across the preregistered RQ3 family, and an explicit statement that the prereg failure rule was met.
- A1-H1 reported as not supported.
- Exact-only EA and ECE reported.
- Deterministic tuning, with identical configuration draws for the ablations.
- A fair naive comparator, with Methods matching the code (">x" → 2x).
- Both censoring metrics reported, with the fresh-set non-replication.
- Consistent use of mean or median.
- A learning curve that includes the hierarchical binary classifier.

**Reviewer 3: bacterial genomics / AMR surveillance expert**
- Programme-level or country-level holdout, because FDA-CFSAN, FDA-CVM and CDC NARMS are not independent laboratories.
- A lineage- or clade-grouped split with lineage diagnostics.
- Uniform AMRFinderPlus re-annotation, or a version-robustness check.
- Comparison with ResFinder/PointFinder and prior NCBI/PATRIC MIC models.
- A per-task data table.
- Discussion of animal/food versus clinical sources.
- A reframing in which the audit and the hierarchical-feature result are the contribution, and the censored likelihood is reported as non-superior.

## 5. Why the issues are not more numerous or more severe

I found no evidence of test-set leakage in feature construction: the vocabulary is fitted on training data only (`dataset.feature_matrix`, `experiment.features`). Test accesses are logged, and the amendment's fresh tasks were genuinely unevaluated before the A1 run (the log reasons and timestamps agree). The breakpoint lookup and interval categorisation (`interpret.categorise`) are correct for CLSI ≥R and EUCAST >R. The AFT step mapping (`PredBundle.step_probs`) has no off-by-one error. I therefore rate the problems as claims and design problems, not fabrication or a computational bug that would invalidate every number.

## 6. Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 3 |
| Reproducibility | 6 |
| Clarity | 6 |
| Journal fit | 5 |

## Recommendation

**Major revision.** This sits at the reject boundary. It is acceptable only if the paper is reframed around its preregistered null result and the audit, with programme-level holdout and clinical error metrics added. If the authors keep the current title and abstract claims, my recommendation is Reject.
