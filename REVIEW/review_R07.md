# Review R07: Competing researcher. Is the gain real, or an artefact of features, tuning, task choice or baselines?

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"
**Stance:** I argue as a competitor who wants to show that the reported advantage of the censoring-aware AFT model, and of AFT-hier, comes from something other than the censored likelihood. I then name the one control experiment that would settle it, and check whether the authors already ran it.

## What I checked

- Manuscript sections 2.6–2.13 and 3.2–3.7; Tables 2, 4, 5 and S1; Figure 7.
- `experiments/PREREGISTRATION.md`, including amendment A1.
- `results/raw_results.csv`, `results/dev/iteration1_inner_cv.csv`, `results/mechanism_censoring.json`, `results/shap_top10_aft_hier.csv`, `results/learning_curve.csv`, `results/test_access_log.csv`, and the `results/runs/*/tuning.json` files.
- Code: `src/bpdrift/{experiment,models,hierfeat,rules}.py`, `scripts/dev_iteration.py`, `run_all.py`.
- I ran a control on **training-set inner CV only, with no access to the locked test or external sets**: `/tmp/reviewer_R07/control.py`, results in `/tmp/reviewer_R07/control_innercv.csv`. It gives the censoring-aware linear interval (Tobit-type) regression already in the codebase, and an L2 logistic regression, the same hierarchical features as AFT-hier. It uses the paper's own fold generator (`E.inner_folds`, GroupKFold by submitter, k = 5) and the paper's selection rule (the best mean inner-fold balanced accuracy over the grid). I compare these against the best inner-CV scores the paper's methods reached in their own `tuning.json` files. That comparison favours the paper's XGBoost methods, which had 12 configurations against my 5.

## Results of my control on training CV for the 16 fresh tasks (no test access)

All 16 tasks had at least one scorable fold. I report the mean over tasks of the best inner-CV balanced accuracy each method reached, and the paired difference against AFT-hier.

| Method (features) | Mean best inner-CV BA | Δ vs AFT-hier: mean / median, W/L, Wilcoxon p |
|---|---|---|
| AFT-hier (paper `tuning.json`, 12 configs) | 0.796 | – |
| Binary XGBoost, hierarchical (paper, 12 configs) | 0.775 | −0.020 / −0.003, 5/8, p = 0.075 |
| **L2 logistic regression, hierarchical (reviewer, 5 C values)** | 0.777 | −0.019 / **−0.001**, 6/8, p = 0.73 |
| **Linear interval (Tobit) regression, hierarchical (reviewer, 5 L2 values)** | 0.762 | −0.033 / −0.024, 4/11, p = 0.078 |
| Linear interval regression, v1 features (paper) | 0.733 | – |
| L2 logistic regression, v1 features (reviewer) | 0.759 | −0.036 / −0.014, 4/11, p = 0.031 |
| AFT v1 (paper) | 0.768 | – |

**What this shows:**

- The hierarchical features improve *every* learner on the fresh tasks:
  - linear interval: +0.029;
  - logistic regression: +0.018;
  - binary XGBoost: +0.028;
  - AFT: +0.028.
- A five-value L2 logistic regression with the same features has a median difference of only −0.001 from AFT-hier (p = 0.73).
- AFT-hier keeps a small mean lead. That lead is inflated, because the max over 12 random configurations in a 9-dimensional space is more optimistic than the max over 5 grid points.
- The censoring-aware linear model with hierarchical features is the weakest of the four learners. On these small tasks, whatever advantage AFT-hier has comes from non-linear trees plus the features, not from the censored likelihood.

**Important by-product.** `tuning.json` shows how few inner-CV folds were scorable, because a fold whose held-out submitters show only one class under CLSI 2026 is skipped:

| Task set | 1 fold | 2 folds | 3 folds | 4 folds | 5 folds |
|---|---|---|---|---|---|
| Fresh (16 tasks) | 3 tasks | 9 tasks | 3 tasks | – | 1 task |
| Main (53 tasks) | – | 10 tasks | 2 tasks | 11 tasks | 30 tasks |

- Every fresh-task method scores 0.50 on three tasks (*P. aeruginosa*–imipenem, *S. aureus*–linezolid, *E. coli*–kanamycin), so tuning there was uninformative.
- The "five-fold grouped CV" in §2.9 is, for most fresh tasks, model selection on one to three folds.

The run over the 53 main tasks was still incomplete when I wrote this (the shared host was heavily loaded). Only five main tasks had finished, which is too few to report. The script `/tmp/reviewer_R07/control.py` reproduces the whole analysis.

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

### R07-1: MAJOR. The improvement comes from the representation, not the censored likelihood, yet the title, abstract and conclusion credit censoring-aware modelling
- **Location:** Title; Abstract; §3.2, §3.6, §4 paragraphs 1 and 6; §5; Table 5.
- **Evidence:**
  - With matched v1 features, censoring-awareness did not help on the primary endpoint. The preregistered RQ2 failed: AFT vs censored-as-exact regression, median +0.000, Holm p = 0.063 (Table 4). AFT vs the censoring-aware linear interval regression gave a median of −0.000 (Table 2).
  - With matched hierarchical features, a plain binary XGBoost classifier ties or beats AFT-hier. Recomputed from `raw_results.csv`, locked test, CLSI 2026: fresh mean 0.831 vs 0.827; main median 0.935 vs 0.927; main median VME 0.061 vs 0.070. A1-H2 superiority failed (Holm p = 0.22).
  - The authors' development run shows the hierarchy helped the binary classifier more than AFT (`results/dev/iteration1_inner_cv.csv`: binary +0.022, AFT +0.0095 inner-CV BA).
  - My training-CV control (above) shows the same pattern for logistic and linear-interval learners.
  - The only comparison where AFT-hier "wins with matched features" is against censored-as-exact regression (Table 5, A1-H2), which is the weakest machine-learning comparator in Table 2 (median 0.881).
- **Why it matters:** the paper's headline framing ("censoring-aware prediction ... transfers") and the closing claim that the catalogue representation is "decisive" credit the loss for a gain produced by the features. A competitor would say, correctly, that the paper shows feature engineering helps every genotype-to-AST model. That is useful, but it is a different and much smaller contribution.
- **Fix:**
  - Re-centre the claims on breakpoint portability (the only property unique to MIC-level models) and on the representation.
  - Present a factorial table of {AFT, binary XGBoost, linear interval, logistic} × {v1, hierarchical}.
  - Remove "censoring-aware" as the reason for the accuracy gain from the abstract and conclusion.
- **New experiment:** yes. See R07-2.

### R07-2: MAJOR. The single most important control is missing: a censoring-aware non-AFT learner (linear interval / Tobit, and ordinal) and a logistic baseline, given the same hierarchical features
- **Location:** §2.8, §2.13; Table 5; `src/bpdrift/experiment.py:20-44` (`METHODS`, `HIER`).
- **Evidence:**
  - `HIER = {"aft_hier", "aft_hier_mono", "abl_aft_hier", "binary_harmonised_hier", "reg_exact_hier"}`. `linear_interval` and `multiclass_xgb` never receive hierarchical features. No logistic or ordinal model exists anywhere in the code.
  - Linear interval regression was the strongest v1 comparator on EA (0.871 vs 0.862, Table 2). It is exactly the "interval regression with the same features" control that separates "censored likelihood" from "trees" from "features".
  - My training-CV control shows that hierarchical features lift it by +0.029 and that L2 logistic regression with them sits at a median difference of −0.001 from AFT-hier (p = 0.73).
- **Why it matters:** without this control, nobody can tell whether AFT-hier's edge comes from the interval likelihood, from boosting, or from the rule-laden features. This is the experiment a competing group would run first.
- **How to run it in this codebase (exact steps):**
  1. In `src/bpdrift/models.py`, add a `LogisticL2` class with the `BinaryXGB` API: `fit(X, rows, y)` standardises X and fits `sklearn.linear_model.LogisticRegression(C=C, max_iter=2000)`; `predict` returns `PredBundle(step=nan, p_ns_fixed=p)`.
  2. Optionally, also add an interval-censored ordinal (cumulative-link) model over dilution steps, with free thresholds instead of the fixed 2-fold spacing of `LinearInterval`. Its likelihood uses each record's step interval from `mic.step_interval`.
  3. In `src/bpdrift/experiment.py`, add to `METHODS`:
     - `"linear_interval_hier": (M.LinearInterval, {}, SPACE_LIN, None)`
     - `"multiclass_hier": (M.MultiClass, {}, SPACE, None)`
     - `"logit_v1": (M.LogisticL2, {"label_source": PRIMARY_EDITION}, dict(C=[0.01, 0.1, 1, 10, 100]), PRIMARY_EDITION)`
     - `"logit_hier"`, defined the same way.
     - Add the `_hier` names to `HIER`.
     - In `fit_predict`, extend `isinstance(m, M.BinaryXGB)` to `(M.BinaryXGB, M.LogisticL2)` so that labels are passed.
     - Standardise X inside `LinearInterval.fit`, otherwise L-BFGS is slow and the penalty is scale-dependent.
  4. Development (training CV only): `python run_all.py --mode full --taskset fresh --methods linear_interval_hier,multiclass_hier,logit_v1,logit_hier`, without `--release`. This writes `dev_oof` metrics without touching the test sets. Repeat with `--taskset main`.
  5. Confirmation: the fresh set has now been seen once, so register amendment A2 *before* any evaluation. Confirm on a new untouched set: for example, NCBI antibiograms deposited after the 29 November 2026 freeze, linked and split with `scripts/make_splits.py`, or an independent collection such as a national surveillance programme. Add a `--taskset` choice in `run_all.py` that points to the new task file. Run every method in the factorial once with `--release --reason "A2 confirmation"`. Analyse with `scripts/statistics_A1.py`, extended to the factorial and with Holm correction across the factorial contrasts.
  6. Report a factorial table {AFT, linear interval, ordinal, binary XGBoost, logistic, multiclass} × {v1, hierarchical, hierarchical without `R:rule_hit`} with BA, VME, ME, ECE and EA.
- **New experiment:** yes.

### R07-3: MAJOR. The "hierarchical representation" contains the authors' hand-written rule as a feature, and it dominates the model, yet there is no ablation without it
- **Location:** §2.13 ("together with an indicator for any determinant whose subclass covers the drug"); §3.6 ("the highest-weighted feature was a drug-relevant determinant in 63% of tasks"); `src/bpdrift/hierfeat.py:28-44` (`feats["R:rule_hit"]`); `src/bpdrift/rules.py` (`DRUG_KEYS`).
- **Evidence:**
  - `R:rule_hit` is exactly the output of the class-rule baseline, computed with the same hand-written `DRUG_KEYS` map.
  - In `results/shap_top10_aft_hier.csv`, the top feature is `R:rule_hit` in 11 of 53 tasks, a class-level `C:` token in 15, a subclass-level `S:` token in 7 and a family-level `F:` token in 10. A specific allele (`A:`) is the top feature in only 8. `R:rule_hit` is in the top ten in 28 of 53 tasks.
  - The model is therefore substantially a learned re-weighting of the rule.
  - The planned ablation `abl_aft_hier` is defined identically to `aft_hier` (`experiment.py:39-41`), so it ablates nothing, and it is absent from `raw_results.csv`.
  - `DRUG_KEYS` was written by the authors. Its coverage gaps (oxacillin, linezolid, kanamycin) differ between tasks, so the "hierarchy" carries different amounts of expert knowledge on different tasks.
- **Why it matters:** the claimed mechanism, that unseen alleles still activate family, subclass and class features, may not be what drives the gain. The gain may simply come from stacking a curated rule into a learner, which is a well-known trick and requires no hierarchy.
- **Fix:**
  - Run two ablations: (a) hierarchy without `R:rule_hit`; (b) v1 features plus `R:rule_hit` only.
  - Give both to AFT and to binary XGBoost.
  - Report the SHAP rank of `R:rule_hit` explicitly.
- **How to run it:**
  - In `experiment.features()`, add a set `NO_RULE = {"aft_hier_norule", "binary_hier_norule"}` and drop the `R:rule_hit` column from `vocab` and X for those methods.
  - Add `RULE_ONLY = {"aft_v1_rule", "binary_v1_rule"}`, which appends `ClassRule(drug=...).predict_rows(rows).p_ns_fixed` as one column to the `feature_matrix` output.
  - Register all four in `METHODS` and run as in R07-2, steps 4–5.
- **New experiment:** yes.

### R07-4: MAJOR. Confirmation on the fresh tasks is overstated, and the task selection favours the representation
- **Location:** Abstract ("confirmed on 16 tasks"); §2.13, §3.6; Table 5; `data/splits/task_selection_fresh.csv`; PREREGISTRATION amendment A1.
- **Evidence:**
  - A1-H1 (AFT-hier > AFT) gave Holm p = 0.055 on the primary fresh locked test, which is a failure at the stated α. The text calls it "confirmed" by moving to the cluster-disjoint subset (p = 0.018), which A1 did not name as the confirmatory endpoint.
  - A1-H2 superiority over binary-hier failed (mean −0.004, Holm p = 0.22) and is presented only as "non-inferior".
  - The fresh tasks are systematically smaller: median training records 396 vs 1,044 for the main tasks. They have 3–11 submitters, and six are *P. aeruginosa* tasks. In this regime, unseen alleles and priors matter most, so any knowledge-injecting feature will help.
  - Inner-CV model selection used only 1–3 scorable folds for 15 of 16 fresh tasks (`tuning.json`; see above).
  - The abstract says 16 tasks, but every comparison has n = 15. *S. aureus*–linezolid is dropped without comment.
  - The rule baseline cannot fire for 3 of the 16 fresh drugs (`DRUG_KEYS`), which inflates "beats the rule" (+0.159).
  - The "consistent" 53-task gain (mean +0.021) comes from a post hoc second look at a test set already used to design the amendment.
- **Why it matters:** a competing group would say the confirmation shows only that knowledge-rich features help in data-poor tasks, a known result, and that the confirmatory hypotheses themselves did not pass.
- **Fix:**
  - Report A1-H1 and A1-H2 as not supported at α = 0.05 on the preregistered endpoint.
  - Remove "confirmed" from the abstract.
  - Explain the dropped task.
  - Show results stratified by task size and by the share of unseen alleles.
  - Confirm on an independent set as in R07-2, step 5.
- **New experiment:** yes, for an independent confirmation. The rest is text.

### R07-5: MODERATE. The censoring "mechanism" (§3.3) rests on a straw-man imputation and a selectively reported dichotomy
- **Location:** §3.3, Figure 4A; `results/mechanism_censoring.json`; `src/bpdrift/models.py` (`RegExact.fit`: ">x → x + 1 step").
- **Evidence:**
  - The "gain" is computed only against censored-as-exact regression, which sets every ">x" record to 2x. The share of *ambiguity-inducing* censoring, the variable the method is designed for, does not correlate with the gain: ρ = 0.10, p = 0.46 (main 53). For hierarchical features, ρ = −0.10, p = 0.48.
  - The text nevertheless reports the dichotomised contrast "≥10% ambiguity: mean gain 0.052 vs 0.013".
  - Only right-censoring correlates (ρ = 0.31). That is exactly what one expects if the effect comes from the arbitrary 2x imputation, which places heavily resistant isolates just one dilution above the panel limit, rather than from a likelihood advantage.
  - Against the censoring-aware linear model, AFT showed no advantage (Table 2).
- **Fix:**
  - Add imputation baselines (">x → x + 2 or + 3 steps", and an EM or Turnbull-style conditional-mean imputation) and redo §3.3 against them and against linear interval regression.
  - Report the continuous ambiguity correlation, not only the dichotomy.
  - Account for non-independence of tasks that share isolates (R07-9).
- **New experiment:** yes, but small.

### R07-6: MODERATE. Tuning and development effort is asymmetric in favour of AFT
- **Location:** §2.9, §2.13; Table S1; `experiment.py` (`SPACE_AFT`, `tune`); `scripts/dev_iteration.py`.
- **Evidence:**
  - AFT searches 9 dimensions, including `dist` and `scale`. The XGBoost comparators search 7 and linear interval regression 1 (5 values). All use the same 12 random draws, and the best config is chosen by the max of a noisy CV score, which is more optimistic for larger spaces.
  - Only the AFT family received a development iteration: three hierarchical variants (hierarchical, hierarchical plus monotone constraints, and the duplicate `abl_aft_hier`) were compared and the best was kept. Comparators were handed the finished features afterwards and never got their own iteration, for example logistic regression with interaction terms or calibrated thresholds.
  - Configuration sampling uses `hash((method, species, drug))`, which is salted per process (verified: different values on two runs). The configurations each method happened to receive are therefore a random draw, not reproducible from the code.
- **Fix:**
  - Use an equal *number of evaluated configurations* per unit of search-space dimension, or Bayesian optimisation with a fixed budget for all methods.
  - Seed with a stable hash.
  - Report the inner-CV selection optimism, for example with nested CV on a few tasks.
  - Give comparators an equivalent development iteration, or acknowledge the asymmetry.
- **New experiment:** yes (re-tune with a fixed seed and a matched budget).

### R07-7: MODERATE. The learning curve is confounded and deviates from the preregistration
- **Location:** §3.7, Figure 7; `results/learning_curve.csv`; PREREGISTRATION §12.
- **Evidence:**
  - Methods in `learning_curve.csv`: aft_hier, aft_xgb, binary_harmonised and reg_exact_xgb. No comparator has hierarchical features, so "AFT-hier at or above the comparators at every fraction" is a feature effect.
  - The preregistration asked for "the two strongest comparators". By Table 2 those were binary-deposited (0.907) and linear interval (0.903), not censored-as-exact regression (0.881).
  - The learning curve was also a further locked-test access: 212 rows, "prereg §12 learning curve".
- **Fix:** re-run with binary-hier and linear-interval-hier (`scripts/extra_analyses.py`), and note the deviation.
- **New experiment:** yes (small).

### R07-8: MODERATE. Release integrity: the "single" preregistered release ran across many code versions, and test looks are under-reported
- **Location:** §2.10; `results/test_access_log.csv`; PREREGISTRATION §11.
- **Evidence:**
  - The v1 release has 657 access rows over three invocations ("prereg-v1 release run", "resumed after thread fix", "resumed after worker restart") and 14 distinct git commits, with a gap of about 3 h between 05:41 and 08:39 UTC.
  - The config hash (`chash`) excludes the commit, so seeds completed under earlier code were not re-run.
  - The log has 1,341 rows, against "1,186 logged task–method accesses in 6 release invocations" in the text.
  - The A1 confirmation started at 09:25, 8 minutes after the last v1 release access (09:17). The amendment text quotes inner-CV results and a full v1 analysis, so either the analysis used a partially complete release or the timeline needs explaining. The kit has no git history, so I cannot verify the registration order.
- **Fix:**
  - List the commits used for each result, and diff the model and evaluation code across them.
  - Reconcile the access count.
  - Give a timestamped registration record for A1 (commit hash and time) relative to the first fresh-set access.
- **New experiment:** no.

### R07-9: MODERATE. Statistical unit and selective summaries
- **Location:** §2.11, §3.2–3.6; Tables 4 and 5.
- **Evidence:**
  - Tasks are treated as independent units, but within a species the same isolates and submitters appear in many tasks (for example, about 20 *E. coli* drugs). Wilcoxon p-values across tasks are therefore anti-conservative.
  - The text alternates between medians and means. Table 5 (53 v1) gives AFT-hier vs reg-exact-hier a mean of +0.037 but a median of only +0.001. The text quotes the mean (+0.051 on the fresh set).
  - Holm correction is applied within families, but results are reported across 3 evaluation sets, 2 subsets and 3 editions with no overall multiplicity control.
- **Fix:**
  - Use a hierarchical or mixed-effects model with species, and isolate where possible, as random effects, or a species-blocked permutation test.
  - Pre-state mean or median and use it throughout.
  - Add a family-wise or false-discovery-rate statement covering all reported sets.
- **New experiment:** no. This is a re-analysis.

### R07-10: MINOR. The Table 4 ablations are weak and cover v1 only
- **Location:** Table 4; §3.2.
- **Evidence:** "AFT, censored records dropped" discards 58% of the training data, so its −0.136 loss is uninformative about the *likelihood*. There is no ablation of the final model, AFT-hier: no scale fixed vs estimated, and no normal vs logistic error distribution.
- **Fix:** replace the drop-censored ablation with a data-matched one (subsample exact records to the same n), and ablate AFT-hier's components.
- **New experiment:** yes (small).

## Why there are no FATAL issues

The authors already ran two of the matched-feature controls (binary-hier and reg-exact-hier). Their own numbers, read honestly, already concede that the loss is not what drives accuracy. The problem is the framing, the missing censoring-aware and linear controls, and the rule-in-the-features confound. These require new experiments and rewriting, not retraction.

## Checks against `real_reviewer_patterns.md` (competing-researcher lens)

| Pattern | Verdict |
|---|---|
| D1 / D3 (baselines) | Not met. The rule is incomplete. No logistic regression. The censoring-aware linear competitor never got the winning features (R07-2, R07-3). |
| C4 (tuning) | Asymmetric. Hash seeding is not reproducible. Selection on 1–3 folds for most fresh tasks (R07-4, R07-6). |
| C3 / C5 | Task non-independence (R07-9). Up to about 460 hierarchical features with about 400 training records on fresh tasks. |
| F1 / F2 (interpretation, overclaiming) | The SHAP story hides the dominance of `R:rule_hit`. "Confirmed" and "decisive" overclaim (R07-3, R07-4). |
| A1 | The censoring mechanism is argued against a straw-man imputation (R07-5). |
| G2 / G3 | Multi-commit release, access-count mismatch (R07-8). |
| H2 / H3 | Novelty over Lipworth et al. (interval regression) shrinks once linear interval regression with the same features is run. Not shown. |
| B1–B3, E1–E3 | Handled reasonably (submitter hold-out, temporal, cluster-disjoint). Not my focus. |

## Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 4 |
| Statistics | 4 |
| Reproducibility | 6 |
| Clarity | 6 |
| Journal fit | 6 |

## Recommendation: Major revision, bordering on Reject

The paper is unusually candid that RQ2 failed. It then credits a censoring-aware model for a gain that its own matched-feature controls, and my training-CV control, attribute to a rule-laden feature representation that helps every learner. The decisive factorial control (R07-2, R07-3), run on genuinely untouched data, is required before the central claim can stand.
