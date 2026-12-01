# Review R03: Statistics

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"
**Reviewer focus:** statistical design and inference. This covers:
- units of analysis, seeds and confidence intervals;
- test choice and its assumptions, multiplicity, effect sizes and power;
- signs of selective reporting;
- consistency with `experiments/PREREGISTRATION.md`, including whether Amendment A1 is a post hoc rescue;
- consistency between `results/statistics.json`, `results/statistics_A1.json`, the tables and the text.

**Files read:** `scripts/statistics.py`, `scripts/statistics_A1.py`, `scripts/mechanism_censoring.py`, `scripts/audit_rq1.py` (CI code), `results/statistics*.json`, `results/task_level.csv`, `results/raw_results.csv`, `results/mechanism_censoring.json`, `results/error_analysis.json`, `results/test_access_log.csv`, `data/splits/*`, and the git history of `experiments/PREREGISTRATION.md`. Re-computations were done in /tmp/reviewer_R03/ and inline; the numbers quoted below are from my own runs against the shipped result files.

## Overall assessment
The authors deserve credit for three things:
- preregistering before test access (prereg commit 05:00:32, first test access 05:01:56);
- logging every test access;
- reporting the primary null.

The inferential layer built on top of these is weaker than the text implies, in five ways:
1. The task is used as the unit of analysis, but tasks are strongly non-independent. The only "signal" in favour of AFT comes from one species, *K. pneumoniae*.
2. The Holm families in the code do not match the preregistered families. The one positive breakpoint-portability result exists only because each comparison is corrected on its own.
3. The mechanism analysis (§3.3) switched outcome after its stated pre-specified variable was null.
4. The Amendment A1 confirmatory hypothesis failed (p = 0.055), yet the abstract and §3.6 call it "confirmed". Significance is then drawn from a non-primary subset.
5. Means and medians are swapped between text and tables in a way that consistently flatters the proposed model.

The headline claims in the abstract do not survive these corrections.

## Verification of the numbers

| Manuscript statement | Source value | Status |
|---|---|---|
| Primary: Δ +0.000, CI −0.001 to +0.008, 26/53, Holm p = 0.063 | RQ2_locked: median 0.0000, CI [−0.0008, 0.0077], 26 wins / 21 losses, p_holm 0.0625 | OK |
| Exactified p = 0.061 | 0.0609 | OK |
| Drop-censored −0.136, Holm 1.8e-08 | 0.1362, 1.81e-08 | OK |
| "RQ4 ... all Holm p > 0.3" | Majority p = 2.6e-9; multiclass p = 0.3007; regression 0.313 | Wrong as worded (majority differs); borderline otherwise |
| "median 0.858 balanced accuracy for the edition-specific classifier against a rule major-error rate near 0.13" | 0.858 is the **mean** for binary_harmonised (AFT mean 0.875 − 0.0172); Table 2 median is 0.887 | Mislabelled; the sentence is garbled |
| Non-inferiority lower bound −0.001 | −0.00127 | OK |
| External EA +0.026 "dilution", Holm 0.022 | 0.0264 (a **proportion**, not dilutions), 0.0215 | Wrong unit |
| External bacc vs regression "before correction" | RQ2 family Holm 0.019 (significant); RQ4 family Holm 0.116 | Ambiguous; Table 4 shows 0.019 |
| Genes-only −0.005, Holm 0.002 | 0.0046, 0.00246; Table 4 prints 0.003 | Rounding inconsistency between text and table |
| §3.3 ρ = 0.31, p = 0.025; 35 tasks mean 0.052 vs 0.013 | rho_right 0.307, p 0.025; gain_high_amb 0.0525 / 0.0133 (split by **ambiguity-inducing**, not right-censoring) | Values OK, but see R03-4 |
| §3.4 EUCAST→CLSI +0.012, "raw p = 0.039" | p_raw = p_holm = 0.0386 (single comparison in its Holm call) | Table 3 labels it p_holm; see R03-3 |
| §3.4 AFT vs 2026 classifier "numerically above" | median −0.0003, 5 wins / 6 losses | **False by median** (only the mean is higher) |
| §3.5 error rate "under 8% at the breakpoint" | 0.0831 at distance 0 | **False** (8.3%) |
| §3.6 AFT-hier "median balanced accuracy of 0.827" | 0.827 is the **mean**; the median of the 15 fresh-task values is 0.837 (recomputed from raw_results) | Mislabelled |
| §3.6 A1-H1: mean +0.031, 11/15, Holm p = 0.055 | 0.0312, 11 wins / 4 losses, 0.0554 | OK, but this is a failed primary (see R03-5) |
| §3.6 non-inferior to hierarchical binary (lower bound +0.000) | median CI [0.000, 0.021]; **mean difference −0.0039** (binary_hier better on average) | NI holds only on the median |
| §2.10 "1,186 logged task–method accesses" | `test_access_log.csv` has 1,341 rows; `manuscript_values.json` access.n_lines = 1341 | **Inconsistent** |
| §2.11 "reporting ... matched-pairs rank-biserial correlation" | Computed in `statistics.py`, never reported; not computed at all in `statistics_A1.py` | Methods–results mismatch |
| §3.1 disagreement 2.7% (95% CI 2.7–2.8%) | Record-level iid bootstrap (`audit_rq1.py`); preregistration says "bootstrap over isolates" | CI too narrow; deviation not declared |

## Issues

**R03-1 (MAJOR). Tasks are not independent, and the apparent AFT advantage is one species.**
- Location: §2.11, §3.2, §3.3, Abstract.
- Evidence:
  - The 53 tasks come from 7 species. All tasks in a species share the same training and held-out submitter groups and largely the same isolates.
  - Held-out laboratories per species (from `isolate_splits.csv`): *S. aureus* 1 group; *A. baumannii* 9 groups, but 85% of test isolates from one; *P. aeruginosa* (6 of the 16 fresh tasks) 4 groups with 91% from one; *Salmonella* 67% from one.
  - The mean AFT − regression balanced-accuracy gain by species: *K. pneumoniae* +0.115 (15 tasks), *E. coli* +0.012, *S. aureus* −0.043, all others ≈ 0.
  - Excluding *K. pneumoniae*: Wilcoxon p = 0.97 on the locked test, and p = 0.17 for external EA versus regression.
  - A species-cluster bootstrap of the mean difference gives a 95% CI of [−0.002, +0.087].
  - 8 of the 10 largest gains are *K. pneumoniae* tasks.
- Why it matters:
  - The Wilcoxon signed-rank test over tasks treats 53 correlated tasks as independent replicates and overstates the evidence.
  - "Transfers across laboratories" is effectively evidence from a handful of laboratory sets.
  - The "right-censoring mechanism" of §3.3 is confounded with species, because *K. pneumoniae* is the heavily right-censored species.
- Fix:
  - Report per-species results in the main text.
  - Use a hierarchical analysis: a mixed model of task-level difference with a species random effect, or a cluster or stratified bootstrap by species and by held-out submitter group.
  - Report leave-one-species-out sensitivity.
  - State the number of held-out submitter groups per species in Table 1.
  - Restrict laboratory-transfer claims to species with several held-out laboratories.
- New experiment: no (re-analysis only).

**R03-2 (MAJOR). Test choice and effect size do not fit heavily skewed paired differences.**
- Location: §2.11; Tables 2 and 4.
- Evidence:
  - For AFT versus regression on the locked test, the median difference is 0.000 but the mean is +0.039. The distribution is a spike at zero plus a long right tail (ten tasks above +0.13) and a long left tail (*S. aureus* clindamycin −0.13).
  - The Wilcoxon signed-rank test assumes symmetry of the differences, which is badly violated. A sign test gives p = 0.56 (26 vs 21). The Wilcoxon result (0.06) is driven by the magnitude ranks of the *K. pneumoniae* tail.
  - The bootstrap percentile CI of a **median** over tasks with many near-ties is degenerate. CIs such as [−0.000, +0.001] and the NI lower bound of "+0.000" are artefacts of the median's discreteness, not precision.
  - With n = 11 to 18 (RQ3) or n = 15 (A1), percentile bootstraps of the median are unreliable.
- Why it matters:
  - The effect size changes from null to large depending on mean versus median, and the manuscript switches between them (R03-6).
  - NI on the median permits large losses in up to half the tasks. In A1, AFT-hier is non-inferior by median while worse on average (mean −0.004 against the hierarchical binary classifier).
- Fix:
  - Report the mean and median paired difference for every comparison, with a BCa or cluster bootstrap CI for the mean.
  - Report sign-test or permutation p-values alongside the Wilcoxon.
  - Define NI on the mean (or on a tail quantile such as the 10th percentile of the difference, which is clinically more relevant).
  - Show the full distribution of differences (Figure 3 does this partly).
- New experiment: no.

**R03-3 (MAJOR). The Holm families in the code do not match the preregistration, and RQ3's only positive result depends on this.**
- Location: `scripts/statistics.py` (each `compare()` call is Holm-corrected separately); §3.4; Table 3; Discussion ¶2; Amendment A1 ("RQ3 was supported only for EUCAST 2026 → CLSI 2026").
- Evidence:
  - The preregistration specifies "Holm correction within each RQ family (RQ2: 3; RQ3: up to 3; RQ4: 7)".
  - The code splits RQ3 into three separate calls. EUCAST→CLSI is a family of one, so p_holm = p_raw = 0.0386.
  - Holm over the three stale-classifier comparisons gives p = 0.116; over all five RQ3 locked-test comparisons it gives p = 0.193 (recomputed).
  - RQ2 is likewise split into a balanced-accuracy family and an EA family. The EA family includes multiclass and linear comparators that are not RQ2 comparisons.
  - No correction is applied across the four evaluation sets.
- Why it matters:
  - Under the preregistered families, **RQ3 is not supported in any scenario**.
  - The Discussion claim "better when moving to CLSI breakpoints" and the abstract's portability framing are unsupported.
  - The text says "raw p = 0.039" while Table 3 labels the same number p_holm.
- Fix:
  - Re-run Holm within the preregistered families.
  - Report RQ3 as not supported.
  - Remove "better when moving to CLSI" and rewrite §3.4 and the abstract accordingly.
  - Declare the family-definition deviation.
- New experiment: no.

**R03-4 (MAJOR). Outcome switching in the mechanism analysis (§3.3, Figure 4), not labelled post hoc.**
- Location: §3.3; Figure 4; `scripts/mechanism_censoring.py`; `results/mechanism_censoring.json`.
- Evidence:
  - The script's docstring states the hypothesis: the gain scales with "ambiguity-inducing censoring" (censored limits within one dilution of the breakpoint).
  - That correlation is null: ρ = 0.10, p = 0.46 (53 tasks); ρ = 0.11, p = 0.70 (fresh).
  - The manuscript instead reports the correlation with **right-censoring** (ρ = 0.31, p = 0.025), then reports the 10% split on the **ambiguity** variable (0.052 vs 0.013) as though it showed the same thing. It never discloses that the stated variable was null.
  - The right-censoring correlation does **not** replicate on the fresh tasks for the v1 model (ρ = 0.27, p = 0.32).
  - The analysis is post hoc (the commit message calls it "exploratory"), but the manuscript does not label it as such and calls it "the mechanism the method was designed to address".
  - It is also confounded by species (R03-1).
- Fix:
  - Label §3.3 exploratory and post hoc.
  - Report both variables, including the null.
  - Report the failed fresh-set replication.
  - Adjust for species (partial correlation or a mixed model).
  - Remove "scales with right-censoring" from the section title and the abstract.
- New experiment: no.

**R03-5 (MAJOR). Amendment A1 is a post hoc rescue whose confirmatory test failed, and it is reported as "confirmed".**
- Location: Abstract ("confirmed on 16 tasks ... small but consistent improvement"); §2.13; §3.6; Discussion ¶3; PREREGISTRATION Amendment A1.
- Evidence of a rescue:
  - The preregistration's failure rule says "if neither RQ2 nor RQ3 is supported, the method claim fails".
  - RQ2 failed on the preregistered primary endpoint. RQ2 was then declared "supported on the external temporal set", which is not the primary evaluation set (the decision rule names the "primary metric", which is defined on the locked test).
  - RQ3 "supported" relies on the miscorrected p (R03-3).
  - The amendment is titled "novelty iteration 1".
  - Its diagnosis (15–38% of **test** isolates carry unseen alleles) came from inspecting the locked test sets.
  - The amendment commit (09:25:02) came 6 minutes after the v1 release finished (09:18:42) and 32 s before the first fresh-task access. It already contained 53-task inner-CV development results, so the new method was developed while v1 results were being seen.
- Evidence the confirmation failed:
  - A1-H1 (AFT-hier > AFT): p = 0.055 (single test, so Holm has no effect); external temporal p = 0.052.
  - A1-H2 versus the hierarchical binary classifier: p = 0.22, with a mean difference of −0.004.
  - The text then cites the cluster-disjoint subset (p = 0.018), a non-primary subset chosen after seeing the results.
  - The 53-task post hoc results (all p < 0.001) are on test sets already inspected for exactly this failure mode, so they cannot serve as confirmation.
- Further concerns:
  - The "fresh" tasks reuse the **same held-out isolates** whose genotypes were inspected in the error analysis; only the phenotypes (new drugs) are unseen.
  - Their inclusion thresholds were lowered post hoc (200/50 against 500/100).
  - One of the 16 fresh tasks (*S. aureus* linezolid) is silently dropped (n = 15).
- Why it matters: the abstract reports a failed confirmatory hypothesis as a confirmed finding.
- Fix:
  - State in the abstract and §3.6 that A1-H1 was not significant (p = 0.055) and that AFT-hier did not beat the hierarchical binary classifier.
  - Label the cluster-disjoint result secondary.
  - Explain the dropped task.
  - Acknowledge that the fresh tasks share isolates and genotypes with the inspected test sets.
  - For a real confirmation, use the 2026 or later NCBI submissions (deposited after the data freeze) as a new temporal set.
- New experiment: yes (a new temporal confirmation set).

**R03-6 (MAJOR). Mean and median are used selectively, always in the proposed model's favour.**
- Location: §3.2, §3.3, §3.4, §3.6; Tables 2, 4 and 5.
- Evidence:
  - v1 effects are reported as medians: 0.000 (the mean of +0.039 is hidden, though here the median is the honest choice).
  - A1 effects are reported as means (+0.031, +0.051; medians +0.017, +0.026).
  - §3.3 uses means.
  - §3.4 calls AFT "numerically above" the 2026 classifier, which is true only for the mean (median −0.0003, 5/6).
  - §3.6 calls a mean of 0.827 a "median" (the real median is 0.837).
  - §3.2 calls a mean of 0.858 a "median".
  - Table 5's NI uses the median, which hides a negative mean.
- Why it matters: readers cannot tell which summary underlies each claim, and switching between them is a garden-of-forking-paths risk.
- Fix: preregister one summary (the mean, with a median sensitivity analysis) and report both everywhere in fixed columns.
- New experiment: no.

**R03-7 (MODERATE). Multiplicity across evaluation sets, metrics and subsets is uncontrolled, and selective emphasis follows.**
- Location: §3.2–§3.6.
- Evidence:
  - Each RQ is tested on 4 evaluation sets × 2 metrics × several editions.
  - The text emphasises whichever set reaches p < 0.05 (external temporal for RQ2, cluster-disjoint for A1-H1).
  - The external-temporal cluster-disjoint set is computed but not reported.
  - The rank-biserial correlation is promised but not reported.
  - Per-task isolate-bootstrap CIs (`task_ci.csv`, preregistered) are computed but not reported.
  - Preregistered §12 items not reported: error analysis by submitter, comparison of SHAP effects with published single-site interval-regression effects, memory cost, per-species breakdown.
- Fix:
  - Fix a hierarchy in advance (primary: locked test; others descriptive).
  - Report all preregistered outputs (per-task CIs in Table S2, per-species table, rank-biserial).
  - List unreported preregistered analyses as deviations.
- New experiment: no.

**R03-8 (MODERATE). Minority-class and clinically relevant error rates are summarised in a way that hides failure.**
- Location: Table 2; §3.5.
- Evidence:
  - Table 2 shows the **median across tasks** of sensitivity, specificity, VME and ME. For the majority predictor these medians are 0 or 0.5, which is meaningless for 0/1 task outcomes.
  - VME is defined as 1 − sensitivity.
  - Pooled record-level VME rates from `error_analysis.json`: *E. coli* 16.9%, *S. aureus* 38.5%, *K. pneumoniae* 8.6% (*K. pneumoniae* ME 14.4%). These are far above the FDA/ISO acceptance limits (VME < 1.5–3%). None of this appears in the text (pattern A2).
- Fix:
  - Report pooled and per-species VME/ME with CIs, and the number of resistant isolates per task.
  - Compare against regulatory acceptance thresholds.
  - Drop the medians of sensitivity and specificity, or supplement them with means and pooled values.
- New experiment: no.

**R03-9 (MODERATE). Power and sample size were never justified.**
- Location: PREREGISTRATION §9; §2.11.
- Evidence:
  - No power analysis was done for 53 tasks, 11 to 18 RQ3 tasks or 15 A1 tasks.
  - With 11 tasks the smallest possible two-sided Wilcoxon p is about 0.001, but realistic heterogeneity makes RQ3 nearly uninformative. Its median-difference CIs span roughly −0.014 to +0.097.
  - "Non-inferior" and "matched" conclusions from such tests are absence of evidence.
- Fix: report minimum detectable effects for each family, and phrase RQ3 and A1 results as inconclusive rather than "matched" or "non-inferior" where the CI is wide.
- New experiment: no.

**R03-10 (MODERATE). Seeds and within-task uncertainty are dropped from inference.**
- Location: §2.9, §2.11.
- Evidence:
  - The 10 seeds are refits with fixed hyperparameters; the seed SD of balanced accuracy has a median of 0.005 and a maximum of 0.075 (AFT).
  - Seed-averaged task metrics enter the Wilcoxon test with no account of isolate-level sampling error, even though test sets range from 50 to about 4,000 records.
  - Small fresh tasks (51 locked-test records for *K. pneumoniae* ampicillin–sulbactam; external sets of 1 to 10 isolates in three fresh tasks) carry the same weight as large ones.
- Fix: use weighted or hierarchical analyses (isolate bootstrap nested within task), report seed variability, and exclude or flag tasks with tiny evaluation sets.
- New experiment: no.

**R03-11 (MODERATE). Audit CIs are too narrow, and the preregistration deviation is undeclared.**
- Location: §3.1; `scripts/audit_rq1.py`.
- Evidence:
  - The preregistration says "bootstrap 95% CIs over isolates".
  - The code bootstraps records iid. For censored_share it bootstraps a 200,000-record subsample.
  - Records cluster within isolates (about 14 drugs per isolate) and strongly within submitters. "2.7% (2.7–2.8%)" overstates precision.
  - "Exceeded 10%" is computed with ≥ 0.10.
- Fix: use a cluster bootstrap by submitter (or at least by isolate), and declare the deviation.
- New experiment: no.

**R03-12 (MINOR). Reported test-access count does not match the log.**
- Location: §2.10.
- Evidence: the text says 1,186; the log and values file say 1,341. The v1 release also spanned three code commits ("thread fix", "worker restart").
- Fix: correct the count and state that the code changes between release invocations did not alter models (provide a diff).

**R03-13 (MINOR). Unit error.**
- Location: §3.2.
- Evidence: EA difference "0.026 dilution"; EA is a proportion.
- Fix: correct the unit.

**R03-14 (MINOR). Garbled comparison sentence.**
- Location: §3.2.
- Evidence: "median 0.858 balanced accuracy for the edition-specific classifier against a rule major-error rate near 0.13".
- Fix: rewrite it with rule versus classifier balanced accuracy and ME side by side, labelled correctly.

**R03-15 (MINOR). Factual misstatements.**
- "under 8%" should be 8.3% (§3.5).
- "all Holm p > 0.3" ignores the majority comparator (§3.2).
- The genes-only p is 0.002 in the text and 0.003 in Table 4.
- The learning curve is called "preregistered", but AFT-hier was not preregistered; its curve is post hoc on seen test sets (§3.7).

## Comparison with the preregistration (summary)

| Prereg element | Followed? |
|---|---|
| Primary endpoint, primary comparison | Yes; null reported honestly in §3.2 |
| RQ2 decision rule | Bent: "supported" via a non-primary evaluation set (A1 text) |
| RQ3 Holm family | No: split into singleton families; with correct Holm RQ3 is unsupported |
| Failure rule (§10) | Circumvented via the RQ2/RQ3 readings above and the A1 "novelty iteration" |
| Per-task isolate-bootstrap CIs | Computed, not reported |
| Audit bootstrap over isolates | No (record-level) |
| §12 additional analyses | Partly reported (submitter error analysis, SHAP-versus-Lipworth comparison, memory missing) |
| Deviations section | "(none yet)"; family changes, bootstrap unit and the dropped fresh task are undeclared |
| A1 confirmatory hypotheses | A1-H1 failed (p = 0.055); A1-H2 versus binary-hier failed; reported as "confirmed" |

## Why there are many MAJOR issues
I verified each MAJOR issue against the result files. None depends on interpretation alone:
- species concentration: recomputed;
- Holm families: recomputed;
- mechanism-variable switch: JSON;
- A1 p-values: JSON;
- mean/median swaps: JSON against text.

## Scores (1–10)
- Novelty: **4**
- Rigour: **4**
- Statistics: **3**
- Reproducibility: **8** (all numbers could be recomputed from shipped files)
- Clarity: **5**
- Journal fit: **6**

## Recommendation
**Reject in current form; resubmission encouraged.** The data are reproducible and the preregistered null is reported. However, three headline claims are not supported by the authors' own preregistered analysis:
- the censoring gain "scales with right-censoring" (outcome-switched, single-species, not replicated);
- portability "a fixed binary classifier cannot do" (RQ3 unsupported under correct Holm);
- hierarchical features "confirmed on 16 fresh tasks" (A1-H1 p = 0.055).

A resubmission that reports these as null or exploratory, uses species-aware inference and reports both mean and median effects could be publishable as an honest benchmark.
