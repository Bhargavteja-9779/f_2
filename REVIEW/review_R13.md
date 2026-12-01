# Review R13: Busy-reader test

**Manuscript:** "Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions"

**Method:**
- **Step 1.** Using ONLY the title, the abstract, Figures 1–7 (REVIEW/kit/figures/*.png) with their captions (DOCX figure legends), and the contribution paragraph (last paragraph of the Introduction), I wrote down what the paper claims. The summary was saved before I read anything else, at /tmp/reviewer_R13/busy_reader_summary.md, and is reproduced below.
- **Step 2.** I then read the full manuscript and the tables, and checked key numbers against `results/statistics.json`, `results/statistics_A1.json`, `results/shap_top10_aft_hier.csv` and the figure code.
- **Rule for this round:** any material difference between the busy-reader summary and the actual contribution is a MAJOR presentation issue.

---

## Step 1: what a busy reader takes away (written before reading the body)

1. **Headline (title).** A censoring-aware MIC model "transfers across laboratories and breakpoint editions". This reads as a positive method paper: the censored AFT model works in unseen laboratories and under new breakpoint editions.
2. **Data audit.** 30,475 isolates, 419,410 MICs, 8 species. 58% of records are censored, and 2.7% of deposited CLSI calls disagree with CLSI 2026 (up to about 40% for K. pneumoniae–polymyxin B; Fig 2C).
3. **Primary comparison** (53 tasks, held-out laboratories). AFT matched but did not beat censored-as-exact regression (median 0.905, Δ 0.000, n.s.). In Fig 3A every median is about 0, with win/loss splits around 26–29 vs 19–26.
4. **Where censoring helps.** The gain from modelling censoring grows with the share of right-censored MICs (Fig 4: ρ = 0.31 for v1, 0.47 with hierarchical features). The abstract says it also helps "on later submissions", but no figure shows the temporal set.
5. **Portability.** The re-thresholded AFT matches binary classifiers retrained on the target edition and looks clearly better than a classifier left on the source edition. In Fig 5 the medians are about 0.905 vs 0.867 (CLSI 2020→2026) and 0.897 vs 0.804 (EUCAST→CLSI).
6. **Errors.** Errors concentrate just above the susceptible breakpoint (Fig 6A, about 55% error rate one dilution above). The abstract asserts a second failure mode, "unseen resistance alleles", which no figure shows.
7. **Hierarchical features.** A catalogue-hierarchical representation gives a "small but consistent", **confirmed** improvement on 16 fresh tasks (Fig 3B medians +0.01 to +0.09 against every comparator). Fig 7 shows hierarchical AFT best at every training fraction. Fig 6B suggests drug-relevant families (gyrA, parC, qnrB) drive predictions.
8. **Implied main contribution.** A censoring-aware model, improved with catalogue-hierarchical features, that is as accurate as binary classifiers across laboratories and stays valid as breakpoints change. Data and code are released.

**One-line impression:** the censored-likelihood AFT model is the advance; it transfers across laboratories and editions; the hierarchical features add a confirmed improvement.

---

## Step 2: where that summary differs from the actual contribution

| # | Busy-reader belief | What the full paper and results show | Material? |
|---|---|---|---|
| a | Censoring-aware modelling is what makes predictions transfer | Over censored-as-exact regression, the censored likelihood gave **no** held-out-laboratory gain on the primary endpoint (Holm p = 0.063, median 0.000). Edition portability belongs to *any* MIC-level predictor, and Fig 5 / Table 3 never compare AFT with re-thresholded MIC regression or linear interval regression. | Yes (R13-1) |
| b | Hierarchical features give a *confirmed* improvement | The registered A1-H1 test failed (p = 0.055; n = 15). Only the cluster-disjoint subset is significant. Against the hierarchical binary classifier, the mean difference is −0.004 and superiority was not shown. | Yes (R13-2) |
| c | AFT clearly beats stale-edition classifiers (Fig 5) | Fig 5 plots *marginal* distributions. Paired median differences are +0.010 (p_holm 0.26), +0.005 (0.18) and +0.012 (0.039 within a split family; not significant under the registered family). | Yes (R13-3) |
| d | The method (AFT) is the contribution | The actual contribution is: (i) a data audit; (ii) a largely negative pre-registered result for the censored loss; (iii) a feature representation that helps *every* model, the binary classifier included (Discussion: "the lesson is about features, not about one model"). | Yes (R13-4) |
| e | Predictions are driven by interpretable, drug-relevant determinants (Fig 6B) | 5 of the 8 bars shown are **not** drug-relevant (phenicol class, chloramphenicol, blaTEM-1, gentamicin and amikacin subclasses). The 3rd-ranked feature, the total determinant count (`n_tokens`), is silently removed in `make_figures.py:119`. | Yes (R13-5) |
| f | AFT has an error profile at least as safe as the rule | Table 2: AFT VME 0.090 vs **0.029** for the AMRFinderPlus rule (3× higher); the rule's ME is 0.130 vs 0.024. The text stresses only the rule's higher major-error rate. | Yes (R13-6) |
| g | AFT gains "on later submissions" in balanced accuracy | The temporal gain is mainly essential agreement (+0.026 proportion). The balanced-accuracy difference has median +0.003, and no figure shows temporal results. | Moderate (R13-7) |
| h | Fig 4 and Fig 7 are confirmatory evidence | Both are post hoc or exploratory. The Fig 4A fresh tasks do not replicate (ρ = 0.27, p = 0.32). Fig 7 uses the weakest comparators and all CIs overlap. | Moderate (R13-8) |
| i | The unseen-allele failure mode is shown | It appears in no figure or table; the paper's pivot to A1 rests on a sentence. | Moderate (R13-9) |

---

## Issues

### R13-1 — MAJOR — The title attributes transfer to "censoring-aware" modelling, which the results do not support
- **Location:** Title; Abstract, last sentence ("Modelling MICs with their censoring ... yields susceptibility predictions ... that remain valid as breakpoints change").
- **Evidence:**
  - §3.2: on held-out laboratories the censored likelihood did not beat censored-as-exact regression (Holm p = 0.063) or collapsed-to-exact AFT (p = 0.061), and RQ2 "was therefore not supported".
  - Breakpoint portability (§3.4, Fig 5, Table 3) compares AFT only with binary classifiers. Any MIC-level model can be re-thresholded, including `reg_exact_xgb` and `linear_interval`, so the analysis cannot attribute portability to censoring-awareness.
- **Fix:** Retitle around what was shown, e.g. "Public genome–MIC data are censored and breakpoint-inconsistent: a pre-registered multi-laboratory evaluation of MIC-level susceptibility prediction". Add re-thresholded MIC regression and linear interval regression to Fig 5 and Table 3. Rewrite the last sentence of the abstract.
- **New experiment:** Yes (minor: re-threshold existing MIC-regression predictions).

### R13-2 — MAJOR — The abstract and Fig 3B convey a "confirmed" hierarchical improvement that the registered test did not confirm
- **Location:** Abstract ("confirmed on 16 tasks ... small but consistent improvement"); §3.6 heading; Fig 3B and caption.
- **Evidence:** In `statistics_A1.json` (A1H1_fresh_locked_test), p_holm = 0.055, n = 15, 11/4 wins/losses. On the fresh external set p = 0.052. Against `binary_harmonised_hier`, mean −0.004 and p = 0.22. The Fig 3B caption gives win/loss counts but no p-values, so the panel reads as a uniform win.
- **Fix:** Abstract: "did not reach significance on the pre-registered endpoint (p = 0.055); significant only on cluster-disjoint isolates". Add Holm p-values to Fig 3B and Fig 3A. Retitle §3.6.
- **New experiment:** No.

### R13-3 — MAJOR — Fig 5 visually exaggerates the portability advantage
- **Location:** Fig 5; Abstract portability sentence; §3.4.
- **Evidence:** The marginal medians make AFT look about 0.04–0.09 ahead of the stale classifiers. The paired median differences are 0.005–0.012, and none is significant under the registered RQ3 family. On top of that, §3.4 says AFT was "numerically above a classifier trained on 2026 labels" when the paired median difference is −0.0003 (5 wins, 6 losses).
- **Fix:** Redraw Fig 5 as paired per-task differences with bootstrap CIs and Holm p-values, matching Fig 3. Correct the "numerically above" sentence.
- **New experiment:** No.

### R13-4 — MAJOR — The real contribution (audit + negative loss result + feature representation) is not what the front matter sells
- **Location:** Title; Abstract; contribution paragraph; Conclusion.
- **Evidence:** The Discussion says it plainly: "honest held-out evaluation and a catalogue-aware representation matter more than the choice of loss", and "the lesson is about features, not about one model". The hierarchical features also improve the binary classifier (Fig 3B, Table 5). The busy reader instead comes away with "the censored AFT is the advance". The contribution paragraph is honest about the failed primary test, but the title and the abstract's closing sentence contradict it.
- **Fix:** Restructure the abstract into three findings: (1) the audit; (2) the censored loss is not better on average, only under heavy right-censoring (exploratory); (3) the catalogue-hierarchical representation helps all model families. Align the title and conclusion with these.
- **New experiment:** No.

### R13-5 — MAJOR — Fig 6B contradicts the "interpretable structure" claim and hides a non-specific feature
- **Location:** Fig 6B and caption; §3.6 last sentence.
- **Evidence:**
  - In the one task shown (K. pneumoniae–levofloxacin), 5 of the 8 displayed features are not drug-relevant. They are co-resistance or lineage markers: PHENICOL class, CHLORAMPHENICOL subclass, blaTEM-1, GENTAMICIN and AMIKACIN subclasses.
  - The determinant-count feature `n_tokens` ranks 3rd (mean |SHAP| 1.04, above qnrB) and is filtered out by `make_figures.py:119`.
  - Across tasks, `n_tokens` is in the top 10 for 41/53, and 45% of top-3 features are not drug-relevant. This is exactly the lineage-confounding concern in reviewer patterns B1/F3.
- **Fix:** Show every top feature, including `n_tokens`. Add a cross-task summary of the share of SHAP mass on drug-relevant vs other features. Discuss co-resistance and lineage confounding. Soften "interpretable structure". Explain why this task was chosen.
- **New experiment:** No (existing SHAP outputs).

### R13-6 — MAJOR — The clinically decisive error trade-off is hidden from the busy reader
- **Location:** Abstract; §3.2; Fig 3 (balanced accuracy only).
- **Evidence:** Table 2 (locked test, medians) gives AFT VME 0.090 and ME 0.024, against the AMRFinderPlus rule's VME 0.029 and ME 0.130. The ML models cut major errors by accepting about **3× more very major errors**, the dangerous kind. §3.2 mentions only the rule's higher major-error rate. The abstract and the figures report only balanced accuracy.
- **Fix:** Put VME and ME for AFT, the best binary model and the rule in the abstract. Add a VME/ME panel (or a VME–ME scatter) to Fig 3. Discuss the clinical implications (reviewer patterns A2, C2, H2).
- **New experiment:** No.

### R13-7 — MODERATE — "Gains on later submissions" are claimed in the abstract but no figure shows them
- **Location:** Abstract; §3.2 ¶2.
- **Evidence:** The temporal advantage is essential agreement: median +0.026 (a proportion; the text wrongly says "dilution"), Holm p = 0.022. The balanced-accuracy gain has median +0.003. None of the 7 figures shows external-temporal results.
- **Fix:** Add a temporal panel (locked vs temporal, per method). State the metric in the abstract. Correct the units.
- **New experiment:** No.

### R13-8 — MODERATE — Post hoc and exploratory analyses (Fig 4, Fig 7) look confirmatory
- **Location:** Fig 4, Fig 7 and captions; §3.3; §3.7.
- **Evidence:**
  - Fig 4 is an unregistered mechanism analysis. With v1 features the fresh tasks do not replicate (ρ = 0.27, p = 0.32).
  - Fig 7 includes a post hoc model (AFT-hier) evaluated on an already-seen test set, uses the two weakest comparators rather than the registered "two strongest", and every CI overlaps. Yet §3.7 concludes "AFT-hier at or above the comparators at every fraction" and "broader laboratory coverage, not a larger model, is what improves held-out performance". A larger model was never tested.
- **Fix:** Mark both captions "exploratory / post hoc". Add the registered comparators to Fig 7. Remove the "not a larger model" inference.
- **New experiment:** Yes (learning curve with the registered comparators).

### R13-9 — MODERATE — The unseen-allele failure mode, which motivates half the paper, is not shown
- **Location:** Abstract; §3.5; Fig 6.
- **Evidence:** "15–38% of test isolates carried a drug-relevant allele that never appeared in that task's training data" is given only as a range in the text. No figure or table shows the error rate in isolates with vs without unseen alleles, before and after the hierarchical features.
- **Fix:** Add a panel with per-task unseen-allele prevalence and the error rate stratified by unseen-allele status, for AFT vs AFT-hier.
- **New experiment:** No (existing predictions).

### R13-10 — MINOR — Figure legibility and consistency
- **Location:** Fig 1, 3, 6A.
- **Evidence:**
  - Fig 3B's long y-labels ("AFT boosting, determinant features (v1)", "Regression (censored as exact), hierarchical") run into panel A. Fig 3A's win/loss labels overlap data points at Δ ≈ 0.3.
  - In Fig 1, "CLSI 2020 · CLSI 2026 · EUCAST 2026" overflows its box, and the box says "8 taxgroups" while the tasks span 7 species.
  - Fig 6A's annotation "dashed line: susceptible breakpoint" sits on top of the data line.
  - The Fig 3 caption calls points "per-task differences" but does not say that values beyond ±0.3 are clipped. `make_figures.py:72` clips values at ±0.3, so several points sit exactly at 0.3.
- **Fix:** Re-lay out the figures, state the clipping, and harmonise the species and taxgroup counts.
- **New experiment:** No.

### R13-11 — MINOR — Counts in the front matter
- **Location:** Abstract.
- **Evidence:** The abstract says "53 species–drug tasks" for "eight species", but the 53 tasks cover seven species (no E. hormaechei task). It says "16 tasks", but the A1 tests use n = 15.
- **Fix:** State the species and task counts precisely.
- **New experiment:** No.

---

## Check against REVIEW/real_reviewer_patterns.md (presentation-relevant)
- **H4 (clarity, jargon):** Mostly clear. "Ambiguity-inducing censoring", "essential agreement" units and "AFT-hier" need definition in the abstract or captions.
- **H5 (figures):** See R13-10. Fig 5 and Fig 6B mislead (R13-3, R13-5).
- **H2 (clinical overstatement):** The limitations are cautious, but the abstract hides the VME trade-off (R13-6).
- **A2 / C2 (imbalance, metrics beyond accuracy):** VME/ME are in Table 2 but absent from the abstract and figures (R13-6).
- **B1 / F1 / F3 (lineage, interpretability):** Fig 6B shows co-resistance and lineage markers among the top features (R13-5).
- **D1 / D2 (rule, null baselines):** Present (Fig 3, Table 2). The rule's VME advantage is under-stated.
- **E3 / C1 (temporal validation):** Done, but invisible in the figures (R13-7).
- **H3 (novelty articulated):** The articulated novelty does not match the delivered novelty (R13-1, R13-4).

There are 6 MAJOR and 3 MODERATE issues here, so the requirement for at least 5 MAJOR + MODERATE issues is met.

## Scores (1–10)
- Novelty: 5
- Rigour: 4
- Statistics: 4
- Reproducibility: 6
- Clarity: 4
- Journal fit: 6

## Recommendation: **Major revision** (presentation round)
On presentation alone, the paper fails the busy-reader test. A reader of the title, abstract and figures leaves believing that a censoring-aware model is the advance, that it transfers across editions better than alternatives, and that a feature upgrade was confirmed. The body shows a largely negative result for the censored loss, portability that is not specific to censoring, an unconfirmed hierarchical gain, and a higher very-major-error rate than the rule-based caller. All of this can be fixed by rewriting the title, abstract and figures to match the body, plus minor re-analyses. Integrity findings from round R12 are assessed separately.
