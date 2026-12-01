# Review R06: Compute, deployment and cost-benefit

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology submission)
**Reviewer focus:** latency, memory, energy and scaling; whether the gain is worth the extra complexity; whether a lightweight baseline (an AMRFinderPlus rule, a linear or logistic model) is nearly as good; whether a public-health laboratory could deploy it.
**Default stance:** reject unless the paper proves otherwise.

## What I checked

- `REVIEW/kit/manuscript.md`, Tables 2–5 and S1, Figure 7, and `experiments/PREREGISTRATION.md` §12, which promises fit time, prediction time and memory.
- `results/cost_raw.csv`, `results/cost_summary.csv`, `results/raw_results.csv`, `results/learning_curve.csv`, `results/test_access_log.csv`, and the per-run `tuning.json` and `log.txt` files under `results/runs/`.
- The code in `src/bpdrift/{experiment,models,hierfeat,rules,metrics,dataset}.py` and `run_all.py`.
- My own profiling, written to `/tmp/reviewer_R06/cost.py`. It refits the paper's selected configurations on the largest task (*E. coli*–gentamicin, 7,095 training records) and measures fit time, single-isolate latency (feature construction plus prediction plus breakpoint call), model size and peak RSS. The host was shared and heavily loaded (load average about 25 on 4 cores), so the timings are upper bounds. The memory and size figures are not affected by the load.
- I recomputed per-task medians and means from `raw_results.csv` (locked test, CLSI 2026, averaged over seeds) for every method, including the amendment-A1 methods. Those methods are missing from Table 2 and from the cost files.

## Summary judgement

Raw compute is not the problem. Every model trains in seconds and is a few hundred kilobytes. My measurements:

| Model | Model size | Single-isolate latency | Fit time |
|---|---|---|---|
| AFT-hier | 259 KB | about 26 ms | 0.7 s |
| AFT v1 | 271 KB | about 24 ms | – |
| Binary-hier | 453 KB | about 5 ms | – |
| Linear interval | 2 KB | about 6 ms | – |
| Rule | – | about 0.07 ms | – |

- The fitted model adds only about 70–110 MB to the peak RSS. The rest of the roughly 550 MB is the full frozen parquet being loaded.
- The whole study (tuning plus refits, all 69 tasks and 17 methods) used about 8 core-hours. I summed this from `results/runs/*/tuning.json` and `log.txt`: 5.3 h of tuning and 2.6 h of fitting.

The cost-benefit case fails for other reasons:

1. **The paper never measures the cost of the model it ends up recommending (AFT-hier).** It omits prediction time, memory and energy, although the preregistration promised the first two. It also ignores the dominant real cost of the pipeline: sequencing, assembly and AMRFinderPlus.
2. **The extra complexity does not pay off.**
   - A convex linear interval regression with a five-value grid is statistically indistinguishable from AFT v1 (median 0.903 vs 0.905).
   - With the same hierarchical features, an ordinary binary XGBoost classifier is as good as or better than AFT-hier on every set I recomputed: fresh locked test (mean 0.831 vs 0.827), main locked test (median 0.935 vs 0.927), very-major-error rate (0.061 vs 0.070) and ECE (0.040 vs 0.055).
3. **No model reaches error rates a public-health or clinical laboratory could act on.** Median VME is 7–9% for every machine-learning model. On the fresh tasks the major-error rate is about 16%.
4. **The "rule" baseline is a hand-written drug-to-subclass map with gaps.** It returns a constant call for oxacillin, linezolid and kanamycin, which makes AFT-hier's lead over "the rule" on the fresh tasks look larger than it is.
5. **Deployment-critical properties are not addressed at all:** dependence on the AMRFinderPlus database version, the number of models to maintain, which seed or ensemble would be shipped, operating-point choice, and abstention.

## Issues

### R06-1: MAJOR. The cost analysis leaves out the recommended model and the preregistered metrics
- **Location:** §2.12, §3.7; `results/cost_summary.csv`, `results/cost_raw.csv`; PREREGISTRATION §12.
- **Evidence:**
  - `cost_summary.csv` lists 13 v1 methods. `aft_hier`, `binary_harmonised_hier`, `reg_exact_hier` and `aft_hier_mono` are absent, although AFT-hier is the model the abstract and conclusion promote.
  - Only "fit_eval_seconds" and "tuning_seconds" were recorded. PREREGISTRATION §12 says: "computational cost (fit time, prediction time, memory) on the same hardware". Prediction time and memory are not reported, and the omission is not listed as a deviation.
  - From the run logs, AFT-hier tuning has a median of 12.7 s against 6.0 s for the binary classifier and 7.7 s for AFT v1. Seed refits take 0.6 s against 0.3 s.
  - `fit_eval_seconds` includes predicting and scoring two evaluation sets, so it is not a fit time.
  - `tuning_seconds` is written ten times per task (once per seed row). The "median over 530 rows" is therefore pseudo-replicated.
- **Why it matters:** the deployment claim in §3.7 ("All models were light") is made for a model set that excludes the final model, and it omits the metrics a laboratory needs: single-isolate latency and memory footprint.
- **Fix:** report the following per task and per method, including the hierarchical methods, on documented hardware:
  - fit time separately from evaluation;
  - single-isolate and batch prediction latency, including feature construction from an AMRFinderPlus output string;
  - peak memory and serialized model size.
  - Also state that tuning time is measured once per task, and give the total core-hours for the study.
- **New experiment:** no. This is profiling only.

### R06-2: MAJOR. With matched features, a plain binary classifier is as good as or better than the proposed model, so the extra machinery is not justified
- **Location:** Abstract; §3.2, §3.6; §4 paragraph 3; Table 5.
- **Evidence:** recomputed from `results/raw_results.csv` (locked test, CLSI 2026, averaged over seeds, per task):

  | Set | Statistic | AFT-hier | Binary CLSI 2026, hierarchical |
  |---|---|---|---|
  | Main 53 tasks | median BA | 0.927 | **0.935** |
  | Main 53 tasks | median VME | 0.070 | **0.061** |
  | Main 53 tasks | median ECE | 0.055 | **0.040** |
  | Fresh 15 tasks | mean BA | 0.827 | **0.831** |
  | Fresh external | mean BA | 0.841 | **0.851** |

  - Preregistered amendment hypothesis A1-H2 (AFT-hier > binary-hier) was not supported (fresh: mean −0.004, Holm p = 0.22; Table 5). The manuscript reports this only as "non-inferior (lower bound +0.000)".
  - For v1, the linear interval regression (5 penalty values, convex, 2 KB model) reached median 0.903 against 0.905 for AFT, with EA 0.871 against 0.862 (Table 2).
  - In the authors' own development run (`results/dev/iteration1_inner_cv.csv`), the hierarchical features helped the binary classifier more (+0.022 inner-CV BA) than AFT (+0.0095).
- **Why it matters:** a laboratory choosing a model would get the same or better categorical accuracy, lower VME and better calibration from a standard binary classifier given the same features. That classifier is simpler to validate, explain and maintain. The only operational benefit left for the MIC model is re-interpretation under new breakpoints. That is real, but it was shown for AFT v1 only, on 11–18 tasks, and with mostly non-significant differences (Table 3).
- **Fix:**
  - Put the hierarchical comparators in Table 2, or in a main-text table, alongside AFT-hier with VME, ME and ECE.
  - State plainly that A1-H2 superiority failed and that binary-hier is numerically best on the confirmation set.
  - Rewrite the abstract and conclusion so the claimed advantage is breakpoint portability per unit of effort, not accuracy.
  - Repeat the portability analysis (Table 3) for AFT-hier against binary-hier classifiers trained on CLSI 2020 and EUCAST 2026 labels.
- **New experiment:** yes, but only portability for the hierarchical models. The rest is reporting.

### R06-3: MAJOR. Error rates are far from any acceptance standard, and there is no operating-point analysis or abstention
- **Location:** §3.2, §3.5, §4 (limitations), Table 2; `src/bpdrift/metrics.py` (`thr=0.5`).
- **Evidence:**
  - Median VME on the main locked test: AFT 0.090, AFT-hier 0.070, binary 0.070, linear interval 0.086. The rule has VME 0.029 but ME 0.130.
  - On the fresh tasks, AFT-hier has median ME 0.156 and VME 0.091. On the fresh external set it has VME 0.103 and ME 0.124.
  - Every model is thresholded at P(NS) = 0.5 (`binary_metrics(..., thr=0.5)`), and hyperparameters are tuned for balanced accuracy at that threshold.
  - The paper does not discuss the performance criteria used for AST devices, where VME and ME limits are in the low single-digit percent (CLSI M52 / ISO 20776-2 / FDA guidance). It also does not discuss how a laboratory would trade VME for ME, or how isolates near the breakpoint (71% of errors, §3.5) would be flagged for phenotypic testing.
- **Why it matters (patterns A2, H2):** public-health use needs a stated operating point and an abstention policy. A balanced-accuracy figure of 0.90 with 7–9% VME is not deployable for susceptibility calling. The MIC model's natural advantage, a predictive distribution, is never used to abstain.
- **Fix:**
  - Report VME/ME trade-off curves.
  - Report results at a VME-constrained operating point chosen on training CV, for example VME ≤ 1.5% or ≤ 3%.
  - Add a selective-prediction analysis: coverage against VME/ME when isolates whose predictive interval spans the breakpoint are abstained.
  - Compare against the stated acceptance criteria.
  - Soften the deployment language in §4 and §5 to match.
- **New experiment:** yes. The analysis can be re-run from stored predictions without retraining.

### R06-4: MAJOR. The "AMRFinderPlus class rule" is the authors' own incomplete drug map, not AMRFinderPlus's logic, and its gaps inflate the reported advantage
- **Location:** §2.8(i); Table 5 rows "AMRFinderPlus class rule"; `src/bpdrift/rules.py:8-24` (`DRUG_KEYS`).
- **Evidence:**
  - The rule fires only for drugs listed in a hand-written `DRUG_KEYS` dictionary. Three of the 16 fresh tasks use drugs that are not in it: *S. aureus*–oxacillin, *S. aureus*–linezolid and *E. coli*–kanamycin. Checked with `task_selection_fresh.csv` against `DRUG_KEYS`.
  - The rule therefore predicts a constant for these tasks. Balanced accuracy is exactly 0.500 for oxacillin and kanamycin.
  - On *S. aureus*–oxacillin, the trivial mecA logic is captured by linear interval regression (BA 0.998) and the multiclass model (0.998). AFT-hier reaches only 0.861.
  - The rule also scores 0.500 on *P. aeruginosa* ceftazidime, *P. aeruginosa* piperacillin–tazobactam and *S. aureus* tetracycline.
  - Table 5 reports AFT-hier beating the rule by a mean of +0.159 on the fresh tasks.
  - Separately, the mapping itself is a design choice that is not tested. For example, `amoxicillin-clavulanic acid` maps only to CEPHALOSPORIN/CARBAPENEM, not BETA-LACTAM.
- **Why it matters (pattern D1):** the most deployable baseline is the rule. A rule that silently ignores methicillin resistance is a straw man. A public-health laboratory already has AMRFinderPlus's drug-class output, and ResFinder/PointFinder provide drug-level phenotype tables.
- **Fix:**
  - Implement the rule from AMRFinderPlus's own subclass-to-drug mapping and complete it for every task drug, including METHICILLIN → oxacillin/cefoxitin, OXAZOLIDINONE → linezolid and kanamycin-modifying enzymes.
  - Add ResFinder's drug-level phenotype table as a second rule.
  - Report both, and drop tasks the rule cannot cover from rule comparisons, flagging them.
- **New experiment:** yes, but cheap (no training).

### R06-5: MODERATE. No lightweight learned baseline (logistic regression) is reported, and the "same tuning budget" claim is not literally true
- **Location:** §2.8, §2.9, Table S1.
- **Evidence:**
  - The comparators are all XGBoost apart from the linear interval regression. There is no L1/L2 logistic regression on determinant indicators, which is the standard minimal model in the genotype–AST literature.
  - Linear interval regression was given 5 configurations, against 12 random configurations over 7 dimensions for XGBoost and 9 dimensions for AFT (including `dist` and `scale`).
  - It was run on the v1 features only, never on the hierarchical features (`HIER` set, `experiment.py:44`).
  - It was fitted without feature standardization. In my run it took about 30 s on the largest task under load (`LinearInterval.fit`, L-BFGS on raw counts).
- **Why it matters:** a regularized linear model is the natural lightweight competitor for a laboratory, being interpretable, tiny and auditable. It was already within 0.002 of AFT in v1, and it was never given the representation that produced the paper's gain.
- **Fix:** add L2 logistic regression (CLSI 2026 labels) and linear interval regression, both with v1 and with hierarchical features, under the same CV protocol. Report them in Tables 2 and 5.
- **New experiment:** yes.

### R06-6: MODERATE. Deployability is not addressed: AMRFinderPlus/database version coupling, number of models, and which model is shipped
- **Location:** §2.1, §2.6, §2.13, §4; `src/bpdrift/hierfeat.py:12-24`.
- **Evidence:**
  - Training genotypes come from NCBI Pathogen Detection runs of AMRFinderPlus 4.2.5 and 4.2.7 with "database releases between December 2025 and August 2026" (§2.1). The hierarchical features map tokens through a different catalogue, 2026-10-29.1.
  - Features are exact token strings, including tags (`=PARTIAL`, `=POINT`), so a laboratory running a different AMRFinderPlus version or options will produce different tokens.
  - There is no analysis of robustness to database version, such as re-annotating test genomes with a newer database, or stratifying by `refgene_db_version`, which is in the data (`dataset.py` keeps the column).
  - The deployed object is unspecified: 69 tasks × 10 seed refits, with no statement of whether an ensemble or a single seed would be used.
  - There is no model card, no packaged predictor or command-line tool, and no guidance on retraining when the catalogue or the breakpoints change.
- **Why it matters (patterns G2, H2):** for a public-health laboratory the maintenance burden and version drift dominate compute cost. Hierarchical features make the model more dependent on catalogue structure: gene_family and subclass assignments change between releases.
- **Fix:**
  - Stratify results by AMRFinderPlus database version in the test sets.
  - Add a sensitivity analysis that re-maps test tokens with an older and a newer catalogue.
  - Specify the shipped artefact (seed-ensemble or single model) and provide a scoring script that takes AMRFinderPlus TSV output.
  - Discuss the retraining cadence.
- **New experiment:** yes (version-stratified evaluation).

### R06-7: MODERATE. The "calibrated MICs" claim is not supported, and the predictive scale is a tuned constant, not an estimate
- **Location:** Abstract ("carries calibrated MICs"), §2.7, §4 paragraph 6; `src/bpdrift/models.py` (`AFTBoost.predict` uses the fixed `self.p["scale"]`).
- **Evidence:**
  - In XGBoost AFT the distribution scale σ is a fixed hyperparameter (0.5, 1.0 or 1.5). It was selected by balanced accuracy at P = 0.5, and for a symmetric distribution that decision depends only on whether the location is above or below ln(bS). Tuning therefore carries no information about calibration. The width of the predictive MIC distribution is effectively arbitrary.
  - Median ECE on the main locked test: AFT 0.062 against 0.054 for the binary classifier, and AFT-hier 0.055 against 0.040 for binary-hier.
  - There are no reliability diagrams, no PIT histograms and no coverage of predictive MIC intervals.
- **Why it matters:** re-thresholding under new breakpoints and any abstention rule (R06-3) depend on calibrated MIC distributions. A laboratory reading P(NS) = 0.8 needs it to mean 80%.
- **Fix:**
  - Estimate σ by maximum likelihood on held-out training folds, or tune it on interval log-likelihood.
  - Report PIT and interval-coverage diagnostics and reliability diagrams per edition.
  - Remove "calibrated" unless it is shown.
- **New experiment:** yes (re-tune or post-hoc fit σ on training CV).

### R06-8: MODERATE. Tuning is not reproducible from the code alone
- **Location:** `src/bpdrift/experiment.py` `tune()`: `seed=hash((method, species, drug)) % 2**31`; §2.14; `results/test_access_log.csv`.
- **Evidence:**
  - Python salts `hash()` of strings per process unless `PYTHONHASHSEED` is set, and it is set nowhere in the repository. Two invocations of `python3 -c "print(hash(('aft_xgb','Escherichia coli','ampicillin'))%2**31)"` returned 16493034 and 1370950796.
  - A fresh re-run without the cached `tuning.json` files therefore samples different hyperparameter configurations.
  - The "single" preregistered release run was executed across at least 14 git commits ("resumed after thread fix", "resumed after worker restart"; `test_access_log.csv` commit column).
  - The log has 1,341 access rows, against "1,186 logged task–method accesses in 6 release invocations" in §2.10.
- **Why it matters (patterns G2, G3):** reproducibility claims rest on cached artefacts rather than deterministic code. The release spans several code versions.
- **Fix:**
  - Replace `hash()` with a stable digest, for example `zlib.crc32` or `hashlib`, or set `PYTHONHASHSEED` in `run_all.py`.
  - Document which commits produced which results, and state what changed in each mid-release commit.
  - Reconcile the access count.
- **New experiment:** no.

### R06-9: MODERATE. The learning-curve conclusion about scaling is not supported
- **Location:** §3.7, Figure 7; `results/learning_curve.csv`.
- **Evidence:**
  - The learning curve compares AFT-hier against three v1-feature models: AFT v1, binary CLSI 2026 and censored-as-exact regression. No comparator has hierarchical features, so the curve shows the feature effect, not a model effect.
  - Model capacity was never varied, so "broader laboratory coverage, not a larger model, is what improves held-out performance" was not tested.
  - PREREGISTRATION §12 specified "AFT and the two strongest comparators". By Table 2 medians those are binary-deposited (0.907) and linear interval (0.903), not censored-as-exact regression (0.881).
  - The 95% CIs overlap at every fraction (Figure 7).
- **Fix:**
  - Re-run the learning curve with binary-hier and linear-interval-hier.
  - Either vary model capacity (depth, number of trees) or delete the "not a larger model" sentence.
  - Report this as a preregistration deviation.
- **New experiment:** yes, but small.

### R06-10: MINOR. Internal numeric inconsistencies
- **Location:** §3.2, Tables 2 and 4, §2.10.
- **Evidence:**
  - §3.2 says "median 0.858 balanced accuracy for the edition-specific classifier". Table 2 gives 0.887 (0.858 is the post-hoc *mean* in Table 5).
  - Table 4 reports per-task *means* (AFT 0.875) without saying so, while the text reports medians (0.905).
  - Table 5 says 16 fresh tasks but every comparison has n = 15. *S. aureus*–linezolid is silently dropped.
  - Access count mismatch: see R06-8.
- **Fix:** correct the numbers, label means and medians in every table, and explain the dropped task.
- **New experiment:** no.

### R06-11: MINOR. Upstream cost and turnaround are not discussed
- **Location:** §3.7, §4.
- **Evidence:** model inference costs milliseconds. Sequencing, assembly and AMRFinderPlus take hours to days and minutes of CPU per genome. The model also needs the NCBI-formatted genotype string, and the paper gives no comparison of time-to-result with phenotypic AST.
- **Fix:** add a short paragraph on end-to-end turnaround and on where the model sits in a laboratory workflow, given its error profile (R06-3).
- **New experiment:** no.

## Checks against `real_reviewer_patterns.md`

| Pattern | Verdict for my focus |
|---|---|
| A1 (censoring, breakpoints) | Addressed well (§2.3–2.4). The calibration needed for re-thresholding is not shown (R06-7). |
| A2 (imbalance, resistant-class recall) | VME is reported, but 7–9% VME is not discussed against acceptance criteria (R06-3). |
| A3 (reference heterogeneity) | Partially addressed (audit in §3.1). Method and platform are not modelled. Outside my focus. |
| A4 (per-class counts) | Table 1 gives isolates per species. Per-task S/NS counts are only in data files. Minor. |
| B1–B3 (lineage, leakage, site) | Submitter hold-out and cluster-disjoint subsets exist. Not my focus. |
| C1 (external validation) | Temporal and held-out-lab sets exist. Every laboratory is from public NCBI submitters (§4 concedes this). |
| C2 (metrics) | Present. Brier/ECE favour the binary models, against the "calibrated" claim (R06-7). |
| C3 (uncertainty) | Bootstrap CIs over tasks are given. Per-task CIs exist (`task_ci.csv`) but are not in the main text. |
| C4 (split, tuning) | Documented. Tuning is not reproducible (R06-8). |
| C5 (p ≫ n) | Moderate risk. Hierarchical features up to about 460 columns on fresh tasks with a median of 396 training records. |
| D1 (simple baseline) | The rule is present but incomplete (R06-4). No logistic regression (R06-5). |
| D2 (null) | Majority baseline is present. |
| D3 (prior methods) | Nguyen-style and Lipworth-style comparators are present. No ResFinder/PointFinder rule. |
| E1–E3 (generalisation) | Partly conceded in §4. |
| F1–F3 (interpretation) | SHAP present. Not my focus. |
| G1–G3 (reproducibility) | Code and data are released. `hash()` seeding and the multi-commit release are problems (R06-8). The AMRFinderPlus database version mix is a deployability problem (R06-6). |
| H1 (TRIPOD) | No TRIPOD/TRIPOD-AI checklist. Model specification and intended use are missing (R06-6). |
| H2 (clinical claims) | Overstated for a public-health setting (R06-3, R06-6). |
| H3–H5 | Adequate for my focus. |

## Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 5 |
| Statistics | 5 |
| Reproducibility | 6 |
| Clarity | 6 |
| Journal fit | 6 |

## Recommendation: Major revision

This is close to Reject from the deployment standpoint. The computational burden is trivially low, and that is genuinely to the paper's credit. The cost-benefit argument fails because:

- the recommended model's costs are not reported;
- a plain binary classifier with the same features matches or beats it on accuracy, VME and calibration;
- the rule baseline is hand-built and incomplete;
- no operating point or abstention policy brings error rates into a range a public-health laboratory could use.
