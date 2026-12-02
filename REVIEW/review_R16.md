# Review R16 — Statistician

Manuscript: "Retaining censored MICs matters more than modelling them as intervals: a multi-laboratory benchmark of genome-based susceptibility prediction" (Frontiers in Microbiology, Antimicrobials, Resistance and Chemotherapy).

Materials used: REVIEW/kit/manuscript.md and tables, experiments/PREREGISTRATION.md (including D1–D10, A1, A2), src/bpdrift/*.py, scripts/statistics_v2.py, scripts/posthoc_v2.py, results/task_level_v2.csv, results/raw_results_v2.csv, results/statistics_v2.json, results/per_submitter_v2.csv, results/subgroup_human_v2.csv, data/splits/isolate_splits.csv. I recomputed all statistics from committed results only. I ran no release or test-set evaluation and used no git. I did not read STATE/, earlier reviews, responses or issue files.

## 1. Summary of claims

1. Discarding censored MICs lowers balanced accuracy (bAcc) by 0.187 (Holm p < 0.001).
2. An interval-censored AFT likelihood does not improve bAcc over collapsing censored values to exact numbers (+0.019, Holm p = 0.19). It raises interval-aware essential agreement (EA) (+0.030, Holm p = 0.002) but lowers exact EA (−0.146).
3. Hierarchical catalogue features improve every learner by 0.027–0.035. The authors label this post hoc, and the registered confirmation on 15 fresh tasks was not significant. They also claim these features "matter more than the censoring model".
4. No learner beats the corrected AMRFinderPlus rule on bAcc, and all learners have higher pooled VME than the rule.
5. A single MIC model is non-inferior to classifiers retrained "for each edition" (CLSI 2020, CLSI 2026, EUCAST 2026) but is not better than stale classifiers (RQ3 not supported).

## 2. Overall assessment

The reporting is unusually transparent: test-access log, superseded results kept, deviations listed. The main point estimates reproduce exactly from committed files. For example, the Wilcoxon p for AFT vs censored-as-exact regression is 0.0937 → Holm 0.187, and the p values for the exactified and censored-dropped comparisons and for the rule also match. Seed variability is negligible: the median per-task seed SD of bAcc is 0.004 for AFT. So the seeds raise no concern.

The inferential layer is weaker than the presentation suggests, and several headline sentences are not supported by the authors' own numbers.

- (a) Every "Holm p < 0.001" rests on a task-level Wilcoxon test that treats 53 tasks as independent. The tasks come from seven species, and 35 of them (66%) are E. coli or K. pneumoniae. Tasks in one species share test isolates and a handful of held-out submitters. The authors say the species-cluster interval is the right description of uncertainty, but they draw significance claims from the test that ignores clustering. Where the two disagree, the abstract follows the anti-conservative one.
- (b) Two comparative claims in the abstract, Discussion and Conclusion have no supporting test, and my recomputation does not support them: features "matter more than the censoring model", and "more than any choice of loss".
- (c) A registered A1 hypothesis is not reported: non-inferiority of hierarchical AFT vs the hierarchical binary classifier on the fresh tasks. In the data it fails, and on the fresh external set the comparator is significantly better.
- (d) Null results are read as absence of effect without equivalence testing or power analysis.
- (e) The preregistered decision rule declares RQ2 "supported" through an endpoint the authors themselves argue is an artefact. That sidesteps the protocol's failure clause.

None of these is fatal: all except the EA-tuning sensitivity can be fixed by re-analysing stored predictions. Together they mean the paper's interpretive layer cannot be accepted as written.

## 3. Issues

### R16-1 (MAJOR) — Task-level Wilcoxon tests ignore the clustering the authors acknowledge; significance claims contradict the cluster-robust intervals
**Location:** Section 2.10; Section 3.3–3.5; Abstract; Tables 3, 4, 6, S8; scripts/statistics_v2.py (`wil`, `species_boot_mean`).

**Evidence:**
- Clustering:
  - The 53 tasks come from 7 species: E. coli 20, K. pneumoniae 15, Salmonella 6, A. baumannii 5, C. coli 3, C. jejuni 2, S. aureus 2.
  - Tasks within a species are scored on the same test isolates from the same held-out submitters.
  - Number of locked-test submitters per species (data/splits/isolate_splits.csv): S. aureus 1, A. baumannii 9 (one holds 85% of isolates), C. jejuni 5 (77% one submitter), Salmonella 10 (67% one submitter).
  - External set: Salmonella, C. coli and C. jejuni each have a single submitter.
  - 9 of 53 tasks have only one scorable held-out submitter.
- My species-level re-analysis (species means of paired task differences, Wilcoxon on 7 species; the minimum attainable p is 0.016):

| Comparison | Species positive | Species-level Wilcoxon p | Paper's p |
|---|---|---|---|
| Hierarchical gain, AFT | 5/7 | 0.094 | Holm < 0.001 |
| Hierarchical gain, censored-as-exact regression | 4/7 | 0.56 | Holm < 0.001 |
| AFT vs regression | 5/7 | 0.31 | Holm 0.187 |
| Censored records dropped | 6/7 | 0.031 | Holm < 0.001 |

  Only the dropped-records effect survives at the species level.
- The paper's own species-cluster CIs include zero for claims stated as highly significant:
  - All four PH1 gains, e.g. AFT [−0.003, +0.047] and regression [−0.004, +0.053].
  - Exact EA −0.146 [−0.252, +0.006], quoted in the abstract as a finding.
  - Interval-aware EA +0.030 [−0.004, +0.057], abstract "Holm p = 0.002"; its leave-one-species-out maximum p is 0.058.
  - AFT VME excess +0.052 [−0.009, +0.110], "Holm p = 0.002".
- A percentile bootstrap with only 7 clusters (two of which hold 2 tasks) is itself known to under-cover. So the stated "conservative" interval is probably not conservative enough.

**Why it matters:** the abstract and Section 3.5 ("improved every learner ... all Holm p < 0.001") present as robust some effects that cannot be told apart from species-level heterogeneity. Generalisation to unseen laboratories is the paper's selling point, but the number of independent held-out laboratories per species is very small and does not enter any test.

**Fix:**
- Pre-specify one cluster-aware primary model and draw all significance statements from it. Options:
  - a linear mixed model of task-level paired differences, with random intercepts for species (and task nested in species), estimated with small-sample (Kenward–Roger) degrees of freedom;
  - an isolate-level GLMM of correct/incorrect calls, with crossed random effects for task, species and held-out submitter;
  - at minimum, a species-level sign-flip permutation test.
- Report the Wilcoxon as a sensitivity analysis.
- Remove "Holm p < 0.001" wording from the abstract wherever the cluster-aware analysis does not reach significance.
- State the number of held-out submitters per species in Table 1.

**New experiment:** no (re-analysis of stored predictions).

### R16-2 (MAJOR) — RQ2 declared "supported" through an OR decision rule on an endpoint the authors themselves deem artefactual; the preregistered failure clause is sidestepped
**Location:** Section 3.3 ("By the preregistered decision rule ... RQ2 was therefore supported"); PREREGISTRATION.md Section 10; Discussion paragraph 2.

**Evidence:**
- Section 10 accepts support on the primary metric OR on interval-aware EA, with no multiplicity control across the two endpoints. Holm is applied only within each endpoint's family, so the familywise error for "RQ2 supported" is inflated (up to about 2α).
- The primary endpoint failed: Holm p = 0.19 and 0.26.
- The manuscript then argues at length that the interval-aware EA gain "is therefore partly a property of the metric" and comes at a cost of −0.146 exact EA. Interval-aware EA is close to trivial at 58–77% censoring: the majority predictor reaches 0.469 locked, and any prediction beyond a censoring limit scores as agreement.
- RQ3 was not supported. Under Section 10, "if neither RQ2 nor RQ3 is supported, the method claim fails". Declaring RQ2 supported on an endpoint the authors disown is what keeps the paper out of that branch.

**Why it matters:** the paper calls RQ2 a success and, in its own interpretation, a failure, at the same time. Readers will quote "RQ2 was supported". This is the textbook endpoint-switching pattern, even though the switch was pre-written into the rule.

**Fix:**
- State plainly that the primary-endpoint test of RQ2 failed.
- State that the secondary interval-aware EA criterion is met only nominally, and that by the authors' own analysis it does not indicate better MIC estimation.
- State that the preregistered method claim (Section 10) is therefore considered failed.
- Note that the OR rule did not control error across endpoints.

**New experiment:** no.

### R16-3 (MAJOR) — "Features matter more than the censoring model" and "more than any choice of loss" are untested, and the data do not support them
**Location:** Abstract ("more than any choice of loss"; "catalogue-aware features matter more than the censoring model"); Section 3.5 heading; Discussion paragraphs 1 and 6; Conclusion.

**Evidence:** I compared the two effects directly, task by task.
- Per-task difference of differences, (AFT_hier − AFT) − (AFT − reg_exact): mean +0.008, Wilcoxon p = 0.17, species-cluster 95% CI [−0.030, +0.039].
- Compared with the hierarchical gain of regression instead: mean +0.015, species CI [−0.016, +0.036].
- "More than any choice of loss" is contradicted by Table 4. AFT vs the multiclass MIC model (a different loss with the same features) differs by +0.027 (Holm p = 0.017), the same size as the AFT hierarchical gain (0.027). The task-wise difference between the two effects is −0.0001 (p = 0.47).
- The two effects being compared also have overlapping intervals: hierarchical gain [−0.003, +0.047] vs AFT − regression [−0.002, +0.043].

**Why it matters:** this ranking is the paper's take-home recommendation ("features ... deserve priority over elaborate censoring models"), yet no test of it is reported, and the one I ran is null.

**Fix:**
- Either test the contrast formally with the cluster-aware model of R16-1 and report it, or remove the comparative wording from the abstract, Discussion and Conclusion.
- Replace "more than any choice of loss" with the actual estimates.

**New experiment:** no.

### R16-4 (MAJOR) — Null results interpreted as absence of effect without equivalence testing or power; the mean effect is heavy-tailed and misquoted
**Location:** Abstract ("did not improve balanced accuracy"); Section 3.2 ("The interval-censored likelihood therefore did not improve"); Discussion ("changed susceptibility calls by about 0.01, not distinguishable from zero"); Conclusion.

**Evidence:**
- The primary contrast is +0.019 with species CI [−0.002, +0.043]. The upper bound exceeds the non-inferiority margin the authors themselves use (0.02) and exceeds the hierarchical gain (0.027) they call important.
- A naive paired minimum detectable effect at 80% power with 53 tasks is about 0.025 (SD of the differences 0.066). Under species clustering it is larger.
- No equivalence (TOST) test is reported and no power analysis was preregistered.
- The distribution is heavy-tailed: median +0.002, with three tasks carrying the mean.

| Task | AFT − regression |
|---|---|
| E. coli–levofloxacin | +0.338 |
| A. baumannii–amikacin | +0.207 |
| A. baumannii–gentamicin | +0.140 |
| Mean without these three tasks | +0.007 |

- The Discussion's "about 0.01" quotes neither the primary estimate (0.019) nor the exactified one (0.012) faithfully.

**Why it matters:** "did not improve" is a claim of equivalence. The data are compatible with an improvement as large as the paper's other headline effect. The few tasks where censored-as-exact regression collapses (E. coli–levofloxacin by 0.34) are the real finding and are not examined.

**Fix:**
- Run TOST with the preregistered ±0.02 margin (cluster-aware) and phrase the result as "inconclusive / no evidence of benefit", not "did not improve".
- Report the median alongside the mean in the abstract.
- Add a per-task forest plot.
- Investigate and report why censored-as-exact regression fails on the three outlying tasks.
- Correct "about 0.01".

**New experiment:** no.

### R16-5 (MAJOR) — Registered A1-H2 non-inferiority on the fresh tasks is not reported, and it fails; the fresh external set favours the comparator
**Location:** Section 3.5 last paragraph; Table 6; PREREGISTRATION.md Amendment A1 ("A1-H2 ... non-inferiority vs binary_harmonised_hier with margin −0.02"); scripts/statistics_v2.py (NI is computed only for the main locked test).

**Evidence:** results/statistics_v2.json, A1_fresh_*.
- Fresh locked test, aft_hier vs binary_harmonised_hier:
  - mean −0.032, species CI [−0.109, +0.005];
  - median −0.008, task-bootstrap median CI [−0.022, +0.012];
  - the registered one-sided 97.5% lower bound of the median (−0.022) is below the −0.02 margin, so non-inferiority is not shown.
- Fresh external set: wins/losses 3/9, mean −0.033, species CI [−0.078, −0.007], task-bootstrap median CI [−0.045, −0.004], raw Wilcoxon p = 0.021 (Holm 0.063). On the only data never used for development, the hierarchical binary classifier beats the proposed model.
- The manuscript reports only the superiority p (0.83) and frames the result as "lacked power ... neither confirms nor refutes". It never mentions that the registered non-inferiority hypothesis failed.

**Why it matters:** this is selective reporting of a registered confirmatory hypothesis, and the omitted result runs against the paper's narrative.

**Fix:**
- Report A1-H2 non-inferiority on both fresh evaluation sets with the registered estimator, and state that it failed.
- Report the external fresh-set direction in the abstract or Results.
- Compute NI with the code already in statistics_v2.py for the fresh task set.

**New experiment:** no.

### R16-6 (MODERATE) — Confirmatory status mislabelled; duplicated comparisons with different adjusted p-values
**Location:** Table 6 ("53 main tasks | A1 (registered)"); Discussion ("They are post hoc for three of the four learners"); Table 4 vs Table 3.

**Evidence:**
- Amendment A1 states that the comparisons on the 53 main tasks are "Secondary (labelled post hoc, test previously seen)". Only the fresh tasks were the registered confirmation.
- Despite that, Table 6 labels the main-task rows "A1 (registered)", and the Discussion implies that the AFT hierarchical gain on the main tasks is registered. In fact all four PH1 gains are post hoc on a test set already used to motivate the representation (see R16-11).
- The same comparison carries different adjusted p-values:

| Comparison | Family | Holm p |
|---|---|---|
| AFT vs censored-as-exact regression | RQ2 | 0.187 |
| AFT vs censored-as-exact regression | RQ4 | 0.281 |
| aft_hier vs reg_exact_hier | A1 | 0.177 |
| aft_hier vs reg_exact_hier | A2 controls | 0.532 |
| aft_hier vs binary_harmonised_hier | A1 | 0.155 |
| aft_hier vs binary_harmonised_hier | A2 controls | 0.311 |

- Amendment A2 defines no Holm family for the "A2 controls".

**Fix:**
- Relabel the main-task A1 rows as post hoc.
- Delete "for three of the four learners".
- Assign each comparison to a single family, state the families in a table, and do not repeat comparisons.

**New experiment:** no.

### R16-7 (MODERATE) — Equal weighting of tasks with tiny minority classes; VME acceptance judged on point estimates from a handful of isolates
**Location:** Section 2.5 (task rule uses training counts only); Sections 3.4 and 3.6; Table 2 (tasks meeting VME ≤ 1.5% and ME ≤ 3%).

**Evidence:**

| Set | Task | Non-susceptible / resistant test isolates |
|---|---|---|
| Locked test | S. aureus–clindamycin | 6 |
| Locked test | S. aureus–gentamicin | 6 |
| Locked test | C. coli–erythromycin | 25 |
| Locked test | K. pneumoniae–amoxicillin-clavulanate | 26 |
| External set | Salmonella–amoxicillin-clavulanate | 1 |
| External set | Salmonella–gentamicin | 1 |
| External set | Salmonella–ceftriaxone | 2 |
| External set | C. coli–erythromycin | 4 |

- 13 locked-test tasks have fewer than 100 non-susceptible isolates.
- With n_R = 1, a single isolate moves bAcc by 0.5. Such tasks still enter the Wilcoxon and the means with the same weight as tasks with 2,000 resistant isolates.
- For 0 errors in 6 resistant isolates, the Clopper–Pearson upper bound on VME is 46%. Classifying such a task as meeting the 1.5% VME limit is meaningless, and susceptibility-test verification standards require far larger resistant sets.

**Fix:**
- Add a minimum test-count rule per class (e.g. ≥10 or ≥25 per category) for scoring a task, or pool with inverse-variance random-effects meta-analysis.
- Run a sensitivity analysis excluding tasks below the threshold.
- Report per-task VME/ME with exact CIs.
- Judge acceptance limits on the CI, not the point estimate.

**New experiment:** no.

### R16-8 (MODERATE) — Exact-EA endpoint has tiny, laboratory-selected denominators, and every MIC model was tuned on bAcc, not EA
**Location:** Sections 2.8, 2.9, 3.3; Table 3 (exact EA rows); src/bpdrift/metrics.py; results/task_level_v2.csv (n_exact).

**Evidence:**
- Exact EA denominators per task (locked test): median 76 records.

| Task | Exactly measured MICs |
|---|---|
| S. aureus–clindamycin | 0 (excluded, hence 52 tasks) |
| S. aureus–gentamicin | 2 |
| K. pneumoniae–trimethoprim-sulfamethoxazole | 10 |
| K. pneumoniae–ceftriaxone | 12 |
| K. pneumoniae–tetracycline | 14 |
| K. pneumoniae–ciprofloxacin | 17 |
| A. baumannii–amikacin | 18 |

- Exactly measured records come from laboratories whose panels happen to bracket the isolate's MIC. They are a non-random, laboratory-selected subset, so "AFT worse on exact MICs" is confounded with laboratory and panel.
- Hyperparameters were selected on bAcc for every method (Section 2.8), including the AFT scale σ ∈ {0.5, 1, 1.5} and the error distribution, which directly control where the AFT places its modal step. The EA comparison therefore compares models not tuned for EA.
- The explanation in Section 3.3 is acknowledged as untested.

**Fix:**
- Restrict exact EA to tasks with ≥30–50 exact records, or pool with weights.
- Stratify exact EA by submitter.
- Report a sensitivity analysis in which MIC-level models are tuned on inner-CV EA. This needs refitting, and therefore a new and logged test-set evaluation.
- Alternatively, test the stated explanation directly on stored predictions: the share of AFT exact-EA misses that are predictions beyond the training panel limits.

**New experiment:** yes (tuning sensitivity). The direct test is a re-analysis.

### R16-9 (MODERATE) — Abstract VME claim rests on pooled rates without inference, dominated by two species
**Location:** Abstract ("all learners had higher pooled very-major-error rates than the rule"); Section 3.4; Table 2; Table S8 PH2.

**Evidence:**
- Pooled VME is weighted by resistant isolates: E. coli contributes 42% and Salmonella 34% of locked-test resistant isolates. S. aureus contributes 0.1%.
- No CI is given for any pooled rate.
- The per-task post hoc tests for the hierarchical learners vs the rule on VME are not significant on the locked test (Holm p = 0.167 for all three), and every species-cluster CI in PH2-VME includes zero.

**Fix:**
- Report task-weighted and species-weighted VME with cluster-aware CIs, or fit a GLMM of VME.
- Phrase the abstract as descriptive ("had higher pooled VME point estimates") or restrict it to comparisons that survive the cluster-aware test.

**New experiment:** no.

### R16-10 (MODERATE) — Selective reporting of the exploratory censoring-correlation analysis
**Location:** Section 3.2 paragraph 3 ("It did not ..."); Table S7; Supplementary Figure S1.

**Evidence:**
- Table S7 lists four Spearman correlations on the main tasks.
- The text reports only the allele-level pair (ρ = 0.01 and 0.22) and concludes that the AFT gain does not grow with right-censoring, and that the v1 right-censoring effect "did not persist".
- The hierarchical pair (aft_hier − reg_exact_hier vs right-censored share) gives ρ = 0.305, p = 0.026 on 53 tasks. That is the opposite conclusion, and it is not mentioned in the text.
- No multiplicity correction is applied across the 8 correlations in Table S7.

**Fix:**
- Report all correlations in the text with a correction, or say that one of four nominally supports the right-censoring mechanism.
- Remove "did not persist" or qualify it.

**New experiment:** no.

### R16-11 (MODERATE) — Forking paths: hierarchical features motivated by locked-test error analysis, then evaluated on the same locked test; no global error control over more than 150 reported tests
**Location:** Section 2.11; Amendment A1 "Diagnosis"; Abstract; Tables 3–6, S8.

**Evidence:**
- The A1 diagnosis that motivated hierarchical features used v1 locked-test error analysis: "15–38% of test isolates carrying a drug-relevant determinant carry ≥1 relevant allele absent from the training vocabulary".
- The resulting representation is then credited with gains on that same locked test (PH1). The only independent test, on the fresh tasks, failed (R16-5).
- The test sets were accessed 2,628 times across v1, A1, A2 and the learning curve.
- Holm is applied within families defined per evaluation set and per metric. The manuscript reports well over 150 p-values: Tables 3–6 and S8 across locked, external and cluster-disjoint sets.
- The abstract foregrounds a post hoc effect (0.027–0.035) next to the confirmatory results.

**Fix:**
- Limit inferential claims to the preregistered primary and A1 confirmatory hypotheses.
- Present the rest as estimates with intervals and without p-values, or adjust over a declared global family.
- In the abstract, describe the hierarchical gain as hypothesis-generating, motivated by test-set errors, and not confirmed on fresh tasks.

**New experiment:** no. A genuinely independent confirmation would need new data.

### R16-12 (MODERATE) — Non-inferiority: the registered estimator is degenerate, the reported estimator is a silent switch, and the abstract over-generalises across editions and evaluation sets
**Location:** Section 2.10; Section 3.4 ("non-inferior ... −0.002 to +0.032"); Section 3.6; Abstract ("non-inferior to classifiers retrained for each edition"); Table 5.

**Evidence:**
- The preregistration specifies a one-sided 97.5% bootstrap bound of the median difference (task resampling).
- Because many task differences are exactly or nearly zero, that bound is 0.000 for both AFT vs the CLSI 2026 classifier and the hierarchical pair (statistics_v2.json NI_*). The test would pass even if a minority of tasks lost heavily: it is insensitive by construction.
- The manuscript instead reports the species-cluster CI of the mean, without flagging this as a deviation in the Methods.
- Non-inferiority is evaluated only on the previously seen locked test. On the external set it is not established:
  - EUCAST 2026 retrained: species CI lower bound −0.045;
  - CLSI 2026 retrained: median lower bound −0.020.
- The abstract extends the claim to CLSI 2020. No AFT-vs-retrained-CLSI-2020 comparison is reported, although the data exist (53 tasks under CLSI 2020: mean +0.012, median 0.000, untested).

**Fix:**
- Report both the registered and the mean-based NI analyses, and explain the degeneracy of the median bound.
- Add the external-set NI results.
- Add or remove the CLSI 2020 retrained comparison.
- Restrict the abstract to editions and sets where NI was actually shown.

**New experiment:** no.

### R16-13 (MODERATE) — No power or sample-size justification; the registered A1 confirmation was underpowered by design
**Location:** PREREGISTRATION.md Section 9 and A1; Section 3.5; D5 (learning curve dropped).

**Evidence:**
- On the 15 fresh tasks the SD of paired differences is 0.077 (AFT_hier − AFT) and 0.090 (vs binary_hier). That gives a minimum detectable effect at 80% power of about 0.056–0.065, twice the effect the confirmation was meant to detect (0.027).
- Using the main-task SD (0.060), the expected z at n = 15 for 0.027 is 1.74, i.e. roughly 40% power before Holm over 3 comparisons.
- The registration acknowledged "power is limited" but gave no calculation.
- The preregistered learning curve, the only sample-size analysis, was dropped (D5).

**Why it matters:** "neither confirms nor refutes" is the predictable outcome of a test designed this way, and it lets the post hoc main-task result stand without a check.

**Fix:**
- Report the power/MDE of every confirmatory test.
- State in the abstract that the confirmation had about 40% power, so the A1 claim is unconfirmed rather than "not significant".
- Report the v1 learning curve with caveats, or re-run it on training-CV only.

**New experiment:** no, if the learning curve is run on inner CV.

### R16-14 (MINOR) — Audit confidence interval computed over records, without caveat in the text
**Location:** Section 3.1 ("2.8% disagreed (95% CI 2.7%–2.8%)"); D9.

**Evidence:** D9 concedes that the bootstrap resamples records, not isolates or submitters as registered, and understates uncertainty. The manuscript prints the interval as an ordinary 95% CI, and its narrow width suggests a precision that does not exist given that disagreement clusters by submitter and standard.

**Fix:** use a submitter-cluster bootstrap, or drop the interval and label it descriptive.

**New experiment:** no.

### R16-15 (MINOR) — Registered effect-size estimator not reported; abstract quotes means where medians are about zero
**Location:** Section 2.10; Abstract; D10.

**Evidence:**
- The preregistered effect size is the median paired difference with a task-bootstrap 95% CI. The code computes it (`median_diff_ci95`), but it appears nowhere in the tables.
- The abstract quotes means: +0.019 (median +0.002), +0.012 (median 0.000) and +0.030 for interval EA (median +0.019).
- The rank-biserial correlation was dropped (D10).

**Fix:** add median [95% CI] columns to Tables 3–6 and S8, and quote medians next to means in the abstract.

**New experiment:** no.

### R16-16 (MINOR) — Human vs non-human subgroup compared across unmatched task sets without a paired test
**Location:** Section 3.7 ("median bAcc 0.853 ... 0.930").

**Evidence:** medians are computed over different task subsets (40 tasks for the human subgroup), species composition differs between the subgroups, and no paired within-task difference or test is given.

**Fix:** report the paired within-task difference (human − non-human) with a cluster-aware CI over tasks scorable in both subgroups.

**New experiment:** no.

### R16-17 (MINOR) — Per-task CIs ignore submitter clustering and cover only AFT; ECE compared for a deterministic rule
**Location:** Table S2 (AFT_ci_lo/hi only); Table 2 ECE column.

**Evidence:**
- The per-task 95% CIs bootstrap isolates, although test isolates are clustered within 1–9 submitters per task. They are given only for AFT.
- ECE for the 0/1 AMRFinderPlus rule (0.088) is not comparable with ECE for probabilistic models.

**Fix:**
- Use a submitter-cluster bootstrap.
- Give CIs for all methods, or at least for the rule and the strongest comparator.
- Drop ECE for deterministic methods or mark it not applicable.

**New experiment:** no.

## 4. Check against real_reviewer_patterns.md (statistical items)

| Pattern | Assessment |
|---|---|
| A2 (class imbalance) | Partly met: bAcc, VME and ME are reported. Minority counts per test task are not in the main text, and tasks with 1–6 minority isolates are weighted equally (R16-7). |
| A4 (per-class sample sizes) | Table 1 gives isolate counts, but there are no per-task test counts of R/S/I in the main text (R16-7). |
| B1 (lineage) | Cluster-disjoint analysis is present. The 52% SNP-cluster and 64% BioProject overlap of the locked test is acknowledged. |
| C1 (external validation) | Present, but some species have a single external submitter (R16-1). |
| C3 (uncertainty) | CIs are reported, but inference is not aligned with them (R16-1, R16-17). |
| C6 (multiple testing) | Holm is applied, but the families are fragmented and duplicated, with no global control (R16-6, R16-11). |
| D1/D2 (rule and null baselines) | Met. |
| F2 (overstated claims) | The comparative and equivalence claims are overstated (R16-3, R16-4). |
| H2 (clinical applicability) | Acceptance-limit counts are given without CIs (R16-7). |

## 5. Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 3 |
| Reproducibility | 7 |
| Clarity | 6 |
| Journal fit | 6 |

## 6. Recommendation

**Major revision.** The point estimates are reproducible and transparently reported. I found no fatal flaw in the data or code, and the dropped-records result survives even a species-level test.

However, five major problems each change what the abstract may claim:
- the cluster-naive inference (R16-1);
- the RQ2 "supported" verdict (R16-2);
- the untested "features matter more" ranking (R16-3);
- equivalence claims made without equivalence tests (R16-4);
- the omitted, failed A1 non-inferiority hypothesis (R16-5).

All except one sensitivity analysis (R16-8) can be resolved by re-analysing stored predictions. If the authors do not adopt a cluster-aware primary analysis and do not rewrite the abstract accordingly, I would recommend rejection.
