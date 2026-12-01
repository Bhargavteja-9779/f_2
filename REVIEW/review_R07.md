# Review R07: Competing researcher. Is the gain real, or an artefact of features, tuning, task choice or baselines?

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"
**Stance:** I argue as a competitor who wants to show that the reported advantage of the censoring-aware AFT model, and of AFT-hier, comes from something other than the censored likelihood. I then name the one control experiment that would settle it, and check whether the authors already ran it.

## What I checked

- Manuscript sections 2.6–2.13 and 3.2–3.7; Tables 2, 4, 5 and S1; Figure 7.
- `experiments/PREREGISTRATION.md`, including amendment A1.
- `results/raw_results.csv`, `results/dev/iteration1_inner_cv.csv`, `results/mechanism_censoring.json`, `results/shap_top10_aft_hier.csv`, `results/learning_curve.csv`, `results/test_access_log.csv`, and the `results/runs/*/tuning.json` files.
- Code: `src/bpdrift/{experiment,models,hierfeat,rules}.py`, `scripts/dev_iteration.py`, `run_all.py`.
- I ran a control on **training-set inner CV only, with no access to the locked test or external sets**: `/tmp/reviewer_R07/control.py`, results in `/tmp/reviewer_R07/control_innercv.csv`. It gives the censoring-aware linear interval (Tobit-type) regression already in the codebase, and an L2 logistic regression, the same hierarchical features as AFT-hier. It uses the paper's own fold generator (`E.inner_folds`, GroupKFold by submitter, k = 5) and the paper's selection rule (the best mean inner-fold balanced accuracy over the grid). I compare these against the best inner-CV scores the paper's methods reached in their own `tuning.json` files. That comparison favours the paper's XGBoost methods, which had 12 configurations against my 5.

CONTROL_RESULTS_PLACEHOLDER

## The competing explanation, in one paragraph

The paper's own numbers already show that the censored likelihood adds little on held-out laboratories. The preregistered primary RQ2 failed, with a median difference of +0.000 and Holm p = 0.063. What *does* move balanced accuracy is the catalogue-hierarchical representation:

- **The hierarchy is not just structure; it contains the rule.** It includes an `R:rule_hit` column, which is exactly the authors' hand-written AMRFinderPlus drug map, plus subclass and class indicators tied to that same map. `R:rule_hit` is the top SHAP feature of AFT-hier in 11 of 53 tasks and is in the top ten in 28 of 53. A specific allele is the top feature in only 8 of 53 (`results/shap_top10_aft_hier.csv`).
- **When every learner gets those features, the loss stops mattering.** A binary XGBoost classifier with them ties or beats AFT-hier: fresh locked test mean 0.831 vs 0.827, main locked test median 0.935 vs 0.927.
- **The one censoring-aware competitor that matched AFT v1 was never given the features.** Linear interval regression reached median 0.903 vs 0.905 for AFT v1.
- **The comparator that does lose is a straw man.** Censored-as-exact regression maps ">x" to 2x, and it is the comparator against which every "censoring gain" and the "mechanism" analysis (§3.3) are computed.
- **The confirmation set and learning curve add further confounds:** smaller tasks where priors help most, a rule baseline that cannot fire for three drugs, and a learning curve whose comparators lack the hierarchical features.

## Do the decisive controls already exist?

| Control | Status | Where |
|---|---|---|
| Same hierarchical features for binary XGBoost | **Yes** (`binary_harmonised_hier`) | Table 5, A1-H2 |
| Same hierarchical features for censored-as-exact regression | **Yes** (`reg_exact_hier`) | Table 5, A1-H2 |
| Same hierarchical features for a *censoring-aware* non-AFT model (linear interval / Tobit) | **No**: `linear_interval` is not in `HIER` (`experiment.py:44`) | absent |
| Same hierarchical features for multiclass (Nguyen-style) | **No** | absent |
| Logistic regression (v1 or hierarchical) | **No** | absent |
| Ordinal regression over dilution steps (cumulative-link, interval-aware) | **No** | absent |
| Ablation removing `R:rule_hit` (hierarchy without the rule indicator) | **No**. `abl_aft_hier` is defined but identical to `aft_hier` (`experiment.py:39-41`), and is not in `raw_results.csv` | absent |
| v1 features + `R:rule_hit` only (stacking the rule) | **No** | absent |
| Alternative censored-to-exact imputation (for example, >x → x + 2 steps, or EM/Kaplan–Meier imputation) | **No** | absent |
| Table 4 ablations | Exist, but only for v1 AFT: drop censored, exactify, genes only. The "drop censored" ablation discards 58% of the data and is uninformative | Table 4 |
| Learning curve with matched features | **No**. Comparators are v1-feature models | Figure 7 |

## Issues

ISSUES_PLACEHOLDER
