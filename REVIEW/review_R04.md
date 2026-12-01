# Review R04: ML methods and code audit

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions" (Frontiers in Microbiology submission)
**Reviewer focus:** ML methodology and code audit. I covered the AFT likelihood and interval construction, the training loop and tuning, fairness of the tuning budget, how predictions become categories, metric definitions, equations against implementation, and contradictions between the code and the paper.
**Material inspected:** `src/bpdrift/{mic,interpret,models,experiment,metrics,rules,hierfeat,dataset,breakpoints}.py`, `run_all.py`, `scripts/{statistics,statistics_A1,make_splits,mechanism_censoring,audit_rq1,summarise_runs}.py`, `experiments/PREREGISTRATION.md`, `tables/TableS1_search_spaces.md`, `results/{statistics.json,task_level.csv,mechanism_censoring.json,error_analysis.json,test_access_log.csv}`, per-seed predictions under `results/runs/`.
**Scratch work:** `/tmp/reviewer_R04/` (re-run script `recode_exp.py`, output `recode_summary.csv`).

## Summary of the submission
The authors pool NCBI antibiograms that can be linked to AMRFinderPlus genotypes: 30,475 isolates and 419k isolate–drug MICs. On these they train XGBoost `survival:aft` models with interval-censored MIC labels and compare them with binary, regression, multiclass, linear interval and rule baselines on 53 tasks. Evaluation uses held-out submitter groups and later submissions. The preregistered primary endpoint, AFT against censored-as-exact regression on balanced accuracy, was null (p = 0.063). The paper then emphasises three things:
- gains that "scale with right-censoring";
- support on the external temporal set;
- portability across breakpoint editions.

After that it reports a post-hoc catalogue-hierarchical feature amendment (AFT-hier).

## Overall assessment
The code is clean and mostly matches the methods text. The AFT interval construction is correct, and I could reproduce the main locked-test numbers exactly from the stored per-seed predictions (median balanced accuracy 0.905, AFT − reg_exact Wilcoxon p = 0.0625, 26/21 wins). The test-access logging is good practice.

However, the audit found:
- a **coding error in the primary comparator** (and in the "exactified" ablation) that contradicts the methods text;
- **mis-parsed input values** that the AFT likelihood happens to tolerate and the comparator does not;
- a **multiplicity correction that does not follow the preregistration**;
- several **metric and claim mismatches**.

I re-ran the comparator with the authors' tuned hyperparameters. The largest "censoring gains", which form the evidence for Section 3.3 and the abstract's "gains concentrated in tasks with heavily right-censored MICs and on later submissions", largely disappear once the comparator is coded as the paper describes and the corrupted values are fixed. Excluding the seven affected tasks alone removes the external-set RQ2 result. With the primary endpoint already null, no positive censoring claim survives. The portability claim (RQ3) fails the preregistered decision rule. My recommendation is **Reject**: the work would need to be rebuilt and re-evaluated, which is more than a revision.

---

## Issues

### R04-1 — FATAL — The reported censoring gains are artefacts of comparator mis-coding and corrupted inputs (Abstract; §3.2 para 2; §3.3; §4 para 1; `models.py:73`, `experiment.py:70-74`, `interpret.py:17-43`)

**Evidence (verified by re-running).** The 11 tasks with the largest AFT − reg_exact gains include all seven *K. pneumoniae* carbapenem, fluoroquinolone and cephalosporin tasks that §3.3 names. In these, reg_exact collapses to a balanced accuracy of about 0.53–0.72. I traced two causes:
1. **The comparator does not implement the stated rule.** See R04-2: "> x" is coded as 4x, not 2x.
2. **About 457 *K. pneumoniae* records from one submitter (WRAIR-MRSN, Vitek) read "≤25" and "≤12" mg/L, while the deposited call is S.** These are evidently "≤0.25" and "≤0.12" with the decimal lost. `parse_mic` accepts them without any plausibility or grid check. AFT treats (0, 25] as nearly uninformative, so it is robust to them. reg_exact codes them as an exact 25 mg/L, which rounds to step 5 (32 mg/L), i.e. "resistant". This teaches the comparator that susceptible genotypes are resistant. The affected training counts are 64 (imipenem), 72 (ertapenem), 75 (meropenem), 33 (levofloxacin), 36 (ceftriaxone), 37 (cefepime) and 38 (ciprofloxacin).

**Re-run.** I used the authors' tuned configurations from `tuning.json`, seeds 0–4 and the locked test (`/tmp/reviewer_R04/recode_summary.csv`):

| task | AFT (orig) | reg_exact (orig) | reg_exact (data fixed, ">x"→2x) | AFT (data fixed) |
|---|---|---|---|---|
| Kp imipenem | 0.896 | 0.594 | 0.895 | 0.904 |
| Kp ertapenem | 0.895 | 0.604 | 0.894 | 0.901 |
| Kp ciprofloxacin | 0.749 | 0.568 | 0.817 | 0.820 |
| Kp meropenem | 0.831 | 0.690 | 0.837 | 0.855 |
| Kp ceftriaxone | 0.923 | 0.720 | 0.838 | 0.923 |
| Kp cefepime | 0.781 | 0.612 | 0.733 | 0.784 |
| Kp levofloxacin | 0.894 | 0.534 | 0.799 | 0.929 |
| S. aureus gentamicin | 0.998 | 0.925 | 0.968 | 0.998 |

Across the 11 re-run tasks, the mean AFT gain falls from **0.211 to 0.082**. In the carbapenem and ciprofloxacin tasks, which §3.3 calls "the largest single-task gains", it falls to **≤0.02**.

Using the authors' own `task_level.csv`, I excluded only the seven contaminated Kp tasks:
- external-set AFT − reg_exact balanced accuracy: p = 0.019 → **0.41** (mean gain 0.037 → 0.002);
- external-set interval EA: p = 0.0054 → **0.090** (raw, before Holm).

The two "preregistered analyses that did favour the censored model" (§3.2) therefore depend on the corrupted records.

**What remains genuine.** Large gains remain in *E. coli* levofloxacin (0.34) and *A. baumannii* gentamicin (0.19). These come from **left-censored** limits at or above the susceptible breakpoint, e.g. *E. coli* levofloxacin training data has 1,763 of 2,653 records at "≤1" with S = 0.5. That contradicts the §3.3 mechanism, "treating '> x' as an exact value misplaces resistant isolates".

The authors' own `results/mechanism_censoring.json` adds two further problems:
- The right-censoring correlation does **not** replicate on the 16 fresh tasks (ρ = 0.27, p = 0.32; Figure 4A legend).
- The "35 tasks with ≥10% ambiguity-inducing censoring" split uses a variable whose correlation with the gain is null (ρ = 0.10, p = 0.46). The paper never reports this.

**Why it matters.** With the primary endpoint already null, Section 3.3, the "later submissions" claim, the Discussion's "where the method matters, it matters for the mechanistic reason it was designed for", and the abstract's positive framing all rest on a data-parsing error and a comparator bug.

**Fix.**
- Add validation to `parse_mic`: flag values off the dilution grid or outside the panel range for each submitter, platform and drug, and repair or exclude them, with the counts reported.
- Recode reg_exact and abl_aft_exactified as documented (R04-2).
- Re-run all methods on the corrected frozen dataset (v2), and re-do every statistic and figure.
- Re-derive the mechanism analysis with a preregistered definition that separates left and right censoring relative to the breakpoint.

**Needs new experiment:** yes.

### R04-2 — MAJOR — Comparator and ablation code places "> x" two dilutions above the limit, contradicting §2.8 (`interpret.py:41-42`, `mic.py:21`, `models.py:73`, `experiment.py:70-74`)

**Evidence.** `parse_mic` returns (2x, ∞) for "> x". `step_interval` then gives a = log2(2x). `RegExact.fit` sets `y = a + 1` for right-censored records, which is log2(4x). `exactify` sets `b = a*2 = 4x` and collapses the record to an exact 4x, i.e. T ∈ (2x, 4x]. In the same way, "≥ x" becomes 2x rather than x.

I verified this directly: ">16" gives a reg_exact target of 64 mg/L and exactify gives an AFT interval of (32, 64]. §2.8(iv) says "> x as 2x". The comment at `experiment.py:73` ("as in reg_exact") repeats the error.

64,374 records (15% of the data) carry ">". Correcting this alone raises reg_exact by 0.04 on *S. aureus* gentamicin and *K. pneumoniae* tetracycline, and by 0.09 on Kp ciprofloxacin once the data are fixed (R04-1).

**Why it matters.** The primary preregistered comparison (RQ2) and its ablation are not the methods the paper describes. The error systematically handicaps the comparators exactly on right-censored tasks, which is where the paper claims the AFT advantage.

**Fix.** Code "> x" as 2x and "≥ x" as x, as stated; add a unit test; re-run RQ2.

**Needs new experiment:** yes.

### R04-3 — MAJOR — Holm correction is not applied within the preregistered families; the RQ3 "win" does not survive (§2.11, §3.4; `scripts/statistics.py:36-39, 52-59`)

**Evidence.** Section 9 of the preregistration specifies Holm "within each RQ family (RQ2: 3; RQ3: up to 3; RQ4: 7)". In the code, `compare()` applies Holm separately to each call:
- RQ3 is split into three calls holding 2 + 2 + 1 comparisons, so the single EUCAST→CLSI test is "corrected" alone (p_holm = p_raw = 0.0386);
- RQ2 balanced accuracy and RQ2 EA are corrected as separate families;
- the four evaluation sets are each corrected separately.

Under the preregistered RQ3 family, the smallest raw p (0.0386) becomes ≥0.116 with three tests and 0.19 with five. §3.4 nonetheless writes "beat ... (median +0.012, raw p = 0.039)".

The preregistered RQ3 decision rule was that AFT *beats* the stale-edition classifiers. It fails in all three directions:
- CLSI 2020 → 2026: p_holm = 0.26;
- CLSI 2026 → EUCAST: p_holm = 0.18;
- EUCAST → CLSI: not significant after the family correction.

**Why it matters.** The title and abstract claim portability, "which a fixed binary classifier cannot do". The authors' own data show the never-retrained 2020 classifier within a median 0.0099 of AFT on the 11 changed-breakpoint tasks. The data therefore do not show that breakpoint drift hurts a fixed classifier enough to matter.

**Fix.** Apply Holm across the preregistered families. Report RQ3 as not supported. Remove "which a fixed binary classifier cannot do" and "transfers across ... breakpoint editions" from the title and abstract, or support them with an experiment where breakpoint drift is large.

**Needs new experiment:** no (re-analysis only).

### R04-4 — MAJOR — "Calibrated MICs" is contradicted by the authors' own essential-agreement and calibration results (Abstract; §2.10; §4 para 6; Table 2; `metrics.py:32-38`)

**Evidence.**
- **Lenient EA definition.** Essential agreement for censored truth counts any prediction in [a−1, b+1]. A "> 8" record agrees with any prediction ≥ 4, and a "≤ 0.25" record agrees with any prediction ≤ 0.5. Because 58% of records are censored, interval EA is dominated by these easy cases.
- **Exact-MIC EA (`ea_exact`)** is computed but never reported. On the locked test, AFT's median exact-MIC EA is **0.551**, against **0.725** for reg_exact and 0.670 for multiclass. Paired over tasks, AFT − reg_exact has a median of −0.097 (10 wins, 41 losses, Wilcoxon p = 1.6e-6), and AFT − multiclass a median of −0.056 (p = 1.2e-4).
- **Calibration.** AFT's ECE (median 0.062) is no better than the binary classifier (0.054) or linear interval regression (0.051). The AFT scale σ is a fixed hyperparameter chosen by balanced accuracy, not likelihood (`experiment.py:19`, `models.py:62`), so nothing targets calibration.

**Why it matters.** "Carries calibrated MICs that survive breakpoint changes" (Discussion) is a central selling point. On exactly measured MICs the AFT model is the *least* accurate MIC-level model.

**Fix.**
- Report exact-only EA alongside interval EA. Also report EA restricted to censored records whose limit lies within ±1 step of the breakpoint.
- Report proper scoring rules for MIC distributions (interval log-likelihood or CRPS on held-out data) and PIT histograms.
- Either learn σ, or tune it by held-out likelihood and report its effect.
- Drop "calibrated" unless these support it.

**Needs new experiment:** partly. The re-analysis is possible from stored predictions; tuning σ needs re-runs.

### R04-5 — MAJOR — The rule baseline is a straw man (§2.8(i), §3.2, Table 2, Table 5; `rules.py:79-126`)

**Evidence.** The rule calls an isolate non-susceptible if *any* determinant whose subclass matches the drug keys is present. It ignores intrinsic and chromosomal genes and partial calls. As a result it predicts every isolate NS:
- *E. coli* ampicillin, because blaEC is present in essentially all *E. coli*;
- *A. baumannii* imipenem (99.3%) and ampicillin-sulbactam (100%), because of the intrinsic blaOXA-51 family (OXA-66/69/71) and blaADC;
- *K. pneumoniae* ciprofloxacin and levofloxacin (99%), because of chromosomal oqxAB.

The rule's balanced accuracy is therefore exactly or nearly 0.5 on these tasks (Table S2). `DRUG_KEYS` also lacks kanamycin, oxacillin and linezolid, three of the 16 fresh tasks, so there the rule predicts all S. That drives the "+0.159 over the rule" in Table 5.

**Why it matters.** Pattern D1 (a simple rule baseline) is only met nominally. "The rule matched the ML models" and the comparisons against the rule both mismeasure what curated genotype→phenotype rules actually achieve. AMRFinderPlus and ResFinder have phenotype tables and exclude intrinsic genes.

**Fix.**
- Use a defensible rule: exclude intrinsic and chromosomal genes and use point-mutation-specific rules, ideally ResFinder/PointFinder phenotype tables or the AMRFinderPlus `--organism` mode.
- Cover every task drug.
- Report the rule per task with these limitations.

**Needs new experiment:** yes (cheap).

### R04-6 — MAJOR — Error-rate definitions are non-standard, and the proposed model has the highest VME of the ML methods (§2.10, Table 2, §3.5; `metrics.py:40-47`, `experiment.py:52-57`)

**Evidence.**
- **Non-standard VME/ME.** "VME" is computed as NS (I or R) called S, and "ME" as S called NS. CLSI M23 and ISO 20776-2 define VME as R called S and ME as S called R, with errors involving I counted separately as minor errors. Folding I into "very major" makes the error profile impossible to compare with regulatory acceptance criteria (VME ≤1.5% (FDA ≤1.5%), ME ≤3%).
- **The error-analysis peak is the I category.** The 56% error rate "one step above the breakpoint" (§3.5; `error_analysis.json`, dist = +1) is largely the I category, i.e. minor errors in standard terms.
- **AFT's VME is the highest.** On the locked test, AFT's median "VME" is 0.090, higher than binary_harmonised (0.070), multiclass (0.080), reg_exact (0.067) and the rule (0.029). The text does not mention this, although the paper's own patterns file flags resistant-class recall as a clinical-safety issue.

**Fix.**
- Report S/I/R categorical agreement, VME, ME and minor errors by the standard definitions, with resistant counts per task in the main text.
- Discuss the VME penalty of AFT explicitly.
- Consider threshold selection for a target VME.

**Needs new experiment:** no (stored predictions suffice for NS-level; the S/I/R split needs bR, which is available).

### R04-7 — MODERATE — Tuning is not "the same" for every method, and the portability baselines are tuned on the wrong edition (§2.9, §3.4; `experiment.py:17-19, 37-38, 131-146`)

**Evidence.**
1. Every method, including `binary_clsi2020` and `binary_eucast2026`, selects its configuration by inner-CV balanced accuracy under **CLSI 2026** (`evaluate(..., editions=[PRIMARY_EDITION])`, line 142). The "classifier trained on EUCAST 2026" is selected for CLSI performance and then evaluated under EUCAST in §3.4. The CLSI 2020 classifier is selected for 2026 performance, which leaks target-edition information into the "stale" baseline. Neither direction is the preregistered scenario.
2. The AFT search space has two extra dimensions (dist, scale) but the same 12 random draws, so the comparison is not of equal search density.
3. Binary classifiers use a fixed 0.5 threshold with no class weighting (`scale_pos_weight` is not in the space; `metrics.py:42`). Since the selection metric is balanced accuracy, this disadvantages the binary models under imbalance, whereas AFT's implicit threshold (median > S) does not depend on prevalence.
4. linear_interval gets five configurations, not 12.

**Fix.**
- Tune each edition-specific classifier on its own edition.
- Add class weighting and threshold tuning (on inner CV) to all binary and probabilistic methods.
- Report a sensitivity analysis with a larger budget (e.g. 50 configurations) for the two main competitors.

**Needs new experiment:** yes.

### R04-8 — MODERATE — Hyperparameter sampling is not reproducible (`experiment.py:133`; §2.9, §2.14)

**Evidence.** `sample_configs(..., seed=hash((method, species, drug)) % 2**31)` uses Python's salted string hash. `PYTHONHASHSEED` is set nowhere: not in the repository, the Makefile, CI or `setup_env.sh`. Two consecutive runs of the same expression gave 1660448311 and 561422442. Each multiprocessing worker draws different configurations, and re-running `run_all.py` will search a different set of 12 configurations for every unit. Preregistration Section 6 claims the "sampling seed [is] derived from method/species/drug".

The stored `tuning.json` files mitigate this for the refit step, but the search itself cannot be reproduced.

**Fix.** Use a deterministic hash such as `hashlib.sha1(...)`. Re-run the tuning, or show that the conclusions are insensitive to the draw (e.g. three independent draws).

**Needs new experiment:** yes (sensitivity).

### R04-9 — MODERATE — Reported numbers and claims disagree with the results files (§3.2, §3.4, §3.6, §2.10, §3.7)

**Evidence.**
- §3.2: "median 0.858 balanced accuracy for the edition-specific classifier against a rule major-error rate near 0.13". The value 0.858 is the *mean* of binary_harmonised; its median is 0.887 (Table 2). The sentence also mixes two unrelated quantities.
- §3.2: "all Holm p > 0.3" is false for majority (p_holm ≈ 0). It is also false for multiclass, whose p_holm of 0.3007 is only just above 0.3.
- §3.2: EA is described as "a median of 0.026 dilution". EA is a proportion, not a dilution.
- §3.4: "non-inferior to and numerically above a classifier trained on 2026 labels". On the 11 changed-breakpoint tasks the median AFT − binary_harmonised is **−0.0003** (5 wins, 6 losses; `statistics.json` RQ3_locked_test_clsi2020_to_2026). The non-inferiority bound (`statistics.py:61-63`) was computed on all 53 tasks, not on this subset.
- §3.6: "AFT-hier reached a median balanced accuracy of 0.827". 0.827 is the mean (Table 5, `AFT_hier_mean`); the median of the 15 tasks is 0.837.
- §3.6: "16 tasks" but "11 of 15". *S. aureus* linezolid is silently dropped (no evaluable result), with no explanation.
- §2.10: "1,186 logged task–method accesses in 6 release invocations". `results/test_access_log.csv` contains 1,341 lines, and the v1 "single preregistered release run" spans three invocations.

**Fix.** Regenerate every number from code (`check_numbers.py` evidently missed these), explain the dropped task, and correct the access count.

**Needs new experiment:** no.

### R04-10 — MODERATE — The categorical evaluation excludes the cases where censoring matters, and the indeterminate rule shifts between editions (§2.4, §2.10; `interpret.py:45-58`, `experiment.py:93-101`)

**Evidence.** Records whose interval spans the breakpoint are dropped per edition (`keep = ~np.isnan(y)`). The authors' audit shows a median of only **0.43%** of records in the selected tasks are indeterminate under CLSI 2026 (`audit_rq1.json`, `selected_tasks_median_indeterminate_clsi2026`). So "58% censored" barely affects categorical labels, which explains the null RQ2.

The test subset also differs between editions. Under CLSI 2020, EUCAST and CLSI 2026 different records are dropped, so the RQ3 comparisons across editions use different isolates.

**Fix.**
- State the indeterminate share per task and edition.
- Evaluate RQ3 on the intersection of records determinate under both editions.
- Add a likelihood-based metric that uses indeterminate records, e.g. interval log-score.

**Needs new experiment:** no.

### R04-11 — MODERATE — Statistical unit and dependence (§2.11)

**Evidence.** The 53 tasks are treated as independent in the Wilcoxon and bootstrap analyses. But 35 of them come from two species (*E. coli* 20, *K. pneumoniae* 15) and share isolates, genotypes and submitters; the seven *K. pneumoniae* tasks in R04-1 even share a corrupted submitter. The median difference is also degenerate: many tasks tie at exactly 0 (Campylobacter tasks with balanced accuracy around 0.99–1.0), so CIs such as [−0.001, +0.008] carry little information. Per-task isolate-bootstrap CIs (preregistration Section 9) are not reported in the manuscript.

**Fix.**
- Use a hierarchical or mixed model with species and drug-class random effects, or a cluster bootstrap over species.
- Report mean as well as median differences: the mean AFT − reg_exact is +0.039, while the median is 0.000.
- Report per-task CIs.

**Needs new experiment:** no.

### R04-12 — MODERATE — The A1 amendment was designed using test information and its confirmation is not independent (§2.13, §3.6)

**Evidence.**
- **Design informed by the test set.** The diagnosis that motivated the hierarchical features ("15–38% of **test** isolates carried a drug-relevant allele that never appeared in training") came from inspecting the locked test.
- **Fresh tasks reuse the same isolates.** The "fresh" tasks reuse the same isolate split. I computed that 67% of fresh-task locked-test records (100% for *A. baumannii*, *E. coli*, *K. pneumoniae* and *S. aureus*; 0% for *P. aeruginosa*) belong to isolates already in the main tasks' locked tests, whose genotypes were inspected.
- **The primary A1 hypothesis was not met.** A1-H1 was not significant (Holm p = 0.055), yet the paper calls it "confirmed" because a *secondary* subset (cluster-disjoint) reached p = 0.018.
- **The non-inferiority claim conflicts with the mean.** "Non-inferior to the hierarchical binary classifier (lower bound +0.000)" sits alongside a mean difference of −0.004.

**Fix.**
- Call A1 exploratory.
- Confirm it on isolates never inspected, e.g. genuinely new submissions after the freeze, or a held-out species such as *P. aeruginosa* only.
- Do not upgrade a failed primary test with a secondary subset.

**Needs new experiment:** yes.

### R04-13 — MINOR — Smaller code/paper mismatches

- **Undocumented interval rules.** §2.3 gives the interval mapping for "= x", "≤ x" and "> x" only. "≥ x" → (x/2, ∞) and "< x" → (0, x/2] (`mic.py:3`, `interpret.py:37-40`) are undocumented.
- **Off-grid gradient-strip readings.** Values such as 0.75, 1.5, 3, 12 and 24 (12,971 exact off-grid records) are mapped to (x/2, x], which is not a dilution step, and are rounded inconsistently in `step_interval`. State and justify this.
- **Ad-hoc multiclass straddle rule.** The multiclass `p_ns` counts classes that straddle the breakpoint as 0.5 (`models.py:103-107`). This is ad hoc and undocumented.
- **reg_exact predictive SD from training residuals.** reg_exact's predictive SD comes from *in-sample* residuals (`models.py:77`), so it is underdispersed. This penalises its Brier and ECE scores, and it is not mentioned in the paper.
- **`n_amr_tokens` leaks unseen-allele information.** The `n_amr_tokens` feature counts all tokens, including those outside the vocabulary, so the v1 model already receives a weak signal about unseen alleles. This blurs the v1/A1 contrast.
- **DB version mismatch.** The rule and hierarchical features use catalogue DB 2026-10-29.1, while genotypes come from DB 2025-12 to 2026-08. Symbols renamed between versions silently fall back to "unknown" family (`hierfeat.py:149-153`). Report the unmatched-token rate.
- **Learning-curve confound.** The learning curve confounds number of laboratories with sample size, so §3.7's claim that "broader laboratory coverage, not a larger model" drives performance is not identified.

## Patterns from REVIEW/real_reviewer_patterns.md

- **A1 (censoring and breakpoints):** handled carefully in principle, but the input values are not validated (R04-1).
- **A2 (VME under imbalance):** non-standard definition, and the worst VME among ML methods is not discussed (R04-6).
- **C2 (beyond accuracy):** calibration and EA are reported selectively (R04-4).
- **C3 (uncertainty):** no per-task CIs and degenerate median CIs (R04-11).
- **C4 (tuning and CV):** documented, but not reproducible and not equal (R04-7, R04-8).
- **C5 (p ≫ n):** handled adequately by vocabulary thresholding and regularisation.
- **D1 (rule baseline):** straw man (R04-5).
- **D3 (prior methods):** present only as re-implementations, one of them mis-coded (R04-2). There is no comparison with published tools such as ResFinder or Mykrobe-style rules.
- **F2 (overstated mechanism):** §3.3 (R04-1).
- **G2/G3 (reproducibility):** the environment is pinned and the code runs; tuning cannot be reproduced exactly (R04-8).
- **H4 (clarity):** generally clear, apart from the garbled sentence in §3.2.

## Scores (1–10)
- Novelty: 4
- Rigour: 3
- Statistics: 4
- Reproducibility: 6
- Clarity: 6
- Journal fit: 6

## Recommendation: **Reject** (a resubmission after re-curating the data, fixing the comparators and re-evaluating would be welcome)
