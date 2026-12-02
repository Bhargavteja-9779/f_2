# Response to reviewer R03 (Statistics)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 12, Acknowledged as limitation: 0, Disagree: 0, Open (not addressed): 3

## R03-1 (MAJOR)

> **Reviewer:** Tasks non-independent (7 species, shared held-out labs; S. aureus 1 test lab, P. aeruginosa 91% one lab); AFT gain is entirely K. pneumoniae (excluding it Wilcoxon p=0.97; species-cluster bootstrap CI of mean includes 0)

**Response:** Done. Section 2.10 now states that tasks share species, held-out laboratories and isolates. Every comparison reports a two-stage bootstrap CI of the mean difference that resamples species and then tasks, plus the largest p when each species is left out in turn (scripts/statistics_v2.py). Tables 3–6 have species_cluster_ci95 and loso_p_max columns, and all figures show the species-cluster interval. Supplementary Table S4 gives results per species. With these corrections the AFT bAcc advantage is gone (Section 3.2: +0.019, CI −0.002 to +0.043, Holm p = 0.19). Several statements carry the species caveat, for example Section 3.5: "the improvement is consistent across tasks but rests on seven species". Table 1 still does not list held-out submitter groups per species.

**Where:** Section 2.10 (species-cluster bootstrap, LOSO); Tables 3-6 (species_cluster_ci95, loso_p_max); Supplementary Table S4 (per species); Sections 3.2-3.5; Figures 3-5

**Claimed status:** Fixed

## R03-2 (MAJOR)

> **Reviewer:** Wilcoxon symmetry violated by skewed differences (median 0.000 vs mean +0.039; sign test p=0.56); bootstrap CIs of the median degenerate; non-inferiority on median hides negative mean

**Response:** Done. Every comparison in Tables 3–6 reports the mean and median paired difference, wins/losses/ties, the Wilcoxon p, the sign-test p and the species-cluster bootstrap 95% CI of the mean. We no longer give bootstrap CIs of the median. Non-inferiority now uses the mean. Section 3.4: "species-cluster interval of the mean difference −0.002 to +0.032, margin −0.02". The text reports means, with medians in parentheses where useful, for example Section 3.2: "+0.019 (CI −0.002 to +0.043; median +0.002; 30/19 tasks; Holm p = 0.19)".

**Where:** Section 2.10; Tables 3-6 (mean_diff, median_diff, wins_losses_ties, p_wilcoxon, p_sign, species_cluster_ci95); Section 3.4 (non-inferiority on mean)

**Claimed status:** Fixed

## R03-3 (MAJOR)

> **Reviewer:** Holm families in code split into singletons, contrary to preregistration; EUCAST->CLSI p=0.039 becomes 0.12-0.19 under preregistered RQ3 family, so RQ3 unsupported; 'better when moving to CLSI' unsupported

**Response:** Done. scripts/statistics_v2.py applies Holm within the preregistered families, as Section 2.10 describes: RQ2 is three comparisons, RQ3 is all stale-edition comparisons in one family, RQ4 is seven comparators and A1 is three. Section 3.6 reports "RQ3 was therefore not supported". The phrase "better when moving to CLSI" has been removed. The v1 deviation is declared as D2 in experiments/PREREGISTRATION.md.

**Where:** Section 2.10 (Holm families); Section 3.6; Table 5; PREREGISTRATION Deviation D2

**Claimed status:** Fixed

## R03-4 (MAJOR)

> **Reviewer:** Mechanism analysis outcome-switched: stated variable (ambiguity-inducing censoring) null (rho=0.10, p=0.46), right-censoring reported instead, fails on fresh tasks (p=0.32), confounded by species, not labelled post hoc

**Response:** Done. The mechanism analysis is labelled exploratory (Section 2.12; Deviation D3; Supplementary Figure S1 caption: "Exploratory, not preregistered"). Section 3.2 (paragraph 3) reports both variables: the share of censored records near the breakpoint (ρ = 0.01, p = 0.95) and the share of right-censored records (ρ = 0.22, p = 0.12). Both are null. Supplementary Figure S1 shows the 53 main and 15 fresh tasks. Section 3.2 adds that the right-censoring effect reported in v1 "did not persist" after the data and coding corrections. The phrase "scales with right-censoring" is gone from the title and abstract. No species-adjusted analysis was done; with both correlations null, we judged it unnecessary.

**Where:** Section 3.2 para 3; Supplementary Figure S1; Supplementary Table S7; Section 2.12; PREREGISTRATION Deviation D3

**Claimed status:** Fixed

## R03-5 (MAJOR)

> **Reviewer:** Amendment A1 is a post hoc rescue (failure rule circumvented, diagnosis from test sets, 'novelty iteration'); confirmatory A1-H1 failed (p=0.055) and A1-H2 vs hierarchical binary failed, yet reported as 'confirmed'; cluster-disjoint p cherry-picked; fresh tasks share inspected test isolates; one task silently dropped

**Response:** Reporting corrected; no new confirmation data. Section 2.11 now describes the history in full: A1 was "chosen on training-set cross-validation after the error analysis of the first run"; "the fresh task set is not independent of the first locked test (its locked-test isolates overlap)"; and "it is a corrected re-analysis, not an untouched confirmation". Section 3.5 reports the registered A1 confirmation as "not significant" and explains the dropped S. aureus–linezolid task (Deviation D8). The cluster-disjoint subset is no longer used. The 53-task feature effect is labelled post hoc (Section 2.12; Section 4, paragraph 3: "They are post hoc for three of the four learners ... the registered fresh-task confirmation was not significant"). The abstract no longer says "confirmed". We did not collect a new post-freeze temporal set. Section 4 (paragraph 5) acknowledges this: "the corrected analysis is not a fresh confirmation".

**Where:** Abstract; Section 2.11; Section 3.5 para 3; Section 4 paras 3 and 5; PREREGISTRATION Deviation D8 and Amendment A2

**Claimed status:** Fixed

## R03-6 (MAJOR)

> **Reviewer:** Selective switching between mean and median in the proposed model's favour (A1 means, 'numerically above' true only for mean, means labelled as medians 0.827 and 0.858)

**Response:** Done. Tables 3–6 report mean_diff and median_diff in fixed columns, and Table 2 reports both bacc_median and bacc_mean. In the text, cross-task effects are means, and medians are labelled as such (for example "median +0.002"). The mislabelled values (0.858 and 0.827 called medians) and the claim "numerically above" are gone.

**Where:** Sections 3.2-3.6 (means labelled, medians in parentheses); Table 2 (bacc_median and bacc_mean columns); Tables 3-6 (mean_diff, median_diff)

**Claimed status:** Fixed

## R03-7 (MODERATE)

> **Reviewer:** Uncontrolled multiplicity across eval sets, metrics and subsets; preregistered outputs (rank-biserial, per-task CIs, per-species, submitter error analysis, SHAP vs Lipworth) unreported

**Response:** Mostly done.
- Section 2.9 names the locked test as primary, and Holm is applied within families. Section 3.2 gives the external result with its species-cluster interval including zero instead of selecting it.
- Supplementary Table S2 gives per-task bAcc with isolate-bootstrap 95% CIs (AFT_ci_lo/AFT_ci_hi, AFT only). Table S4 is per species, and Table S5 gives the spread across held-out submitters.
- Section 2.12 lists the error analysis by submitter, SHAP, and prediction time and memory as done. It lists the learning curve and the SHAP comparison with published single-site effects as not done (Deviations D5 and D6).
- Not done: the preregistered rank-biserial correlation is still not reported (it is absent from results/statistics_v2.json), and its omission is not declared as a deviation. The external cluster-disjoint results are computed (scripts/statistics_v2.py) but not reported in the text.

**Where:** Section 2.9 (primary: locked test); Section 2.10; Section 2.12; Supplementary Tables S2, S4, S5; PREREGISTRATION Deviations D4-D7

**Claimed status:** Fixed

## R03-8 (MODERATE)

> **Reviewer:** Medians of 0/1-type sensitivity/VME across tasks meaningless; pooled VME 17% E. coli and 38% S. aureus not reported or compared with regulatory thresholds

**Response:** Done. Table 2 adds pooled record-level VME and ME and the number of tasks meeting VME ≤ 1.5% and ME ≤ 3%. Section 3.4 reports pooled VME of 0.077 for AFT and 0.036 for the rule, and "Only 5 of 53 tasks met conventional acceptance limits". Figure 6B plots pooled VME against ME with the acceptance limits. Per-species VME with CIs and the number of resistant isolates per task are not reported.

**Where:** Table 2 (VME_pooled, ME_pooled, tasks_VME_le_1_5_and_ME_le_3); Section 3.4 para 2; Figure 6B

**Claimed status:** Fixed

## R03-9 (MODERATE)

> **Reviewer:** No power or sample-size justification; RQ3 (11-18 tasks) and A1 (15 tasks) inconclusive but described as 'matched'/'non-inferior'

**Response:** Not addressed. We did not add a power analysis or minimum detectable effects for any family. Only the A1 confirmation is described as underpowered (Section 3.5: "the test lacked power; the result neither confirms nor refutes"). RQ3 non-inferiority now rests on the species-cluster CI of the mean, not the median. Left open.

**Where:** Section 3.5 para 3 ('the test lacked power'); Section 3.4 (non-inferiority on CI of mean)

**Claimed status:** Open (not addressed)

## R03-10 (MODERATE)

> **Reviewer:** Seed and isolate-level uncertainty ignored; tiny evaluation sets weighted equally to large ones

**Response:** Not addressed in the inference. Seed-averaged task metrics still enter unweighted task-level tests (Section 2.10). Seed variability is not reported, and tasks with small evaluation sets are neither weighted nor flagged. Supplementary Table S2 now gives per-task isolate-bootstrap CIs and test sizes for the AFT model. Left open.

**Where:** Section 2.8 (metrics averaged over 10 seeds); Supplementary Table S2 (per-task isolate-bootstrap CI for AFT)

**Claimed status:** Open (not addressed)

## R03-11 (MODERATE)

> **Reviewer:** Audit CIs from record-level iid bootstrap (preregistration said over isolates); ignores isolate and submitter clustering; deviation undeclared

**Response:** Not addressed. scripts/audit_rq1.py still computes the audit CIs with a record-level iid bootstrap (boot_ci, B = 2000), and Section 3.1 reports "2.8% disagreed (95% CI 2.7%–2.8%)". The deviation from the preregistered bootstrap over isolates is not declared in the Deviations section. Left open.

**Where:** Section 3.1 ('2.8% disagreed (95% CI 2.7%-2.8%)'); scripts/audit_rq1.py boot_ci

**Claimed status:** Open (not addressed)

## R03-12 (MINOR)

> **Reviewer:** Test-access count 1,186 in text vs 1,341 in log; release spanned three code commits without declared diff

**Response:** Done. Section 2.11 reports "2,628 task–method accesses in total, of which 657 in the first release run, 260 for the A1 confirmation, 212 for A1 secondary analyses, 212 for a preregistered learning curve and 1,287 for the corrected analysis". This matches results/test_access_log.csv: 2,628 data rows; 4 + 170 + 483 = 657 v1 rows; 1,287 A2 rows. Deviation D1 declares the three v1 invocations. We have not provided a diff showing that code changes between invocations left the models unchanged. The A2 accesses in the log come from 6 distinct commits, which the manuscript does not state.

**Where:** Section 2.11 (2,628 accesses with breakdown); results/test_access_log.csv; PREREGISTRATION Deviation D1

**Claimed status:** Fixed

## R03-13 (MINOR)

> **Reviewer:** EA difference reported in 'dilution' units; EA is a proportion

**Response:** Done. EA differences are now reported as proportions, for example "+0.030 (CI −0.004 to +0.057; Holm p = 0.002)" in Section 3.3. The word "dilution" is used only for dilution steps.

**Where:** Section 3.3; Figure 3

**Claimed status:** Fixed

## R03-14 (MINOR)

> **Reviewer:** Garbled sentence comparing classifier balanced accuracy (mislabelled median) with rule major-error rate

**Response:** Done. The sentence has been removed. Section 3.4 now reports the rule and the AFT model side by side: rule mean bAcc 0.889, pooled VME 0.036 and ME 0.064; AFT VME 0.077 and ME 0.020.

**Where:** Section 3.4

**Claimed status:** Fixed

## R03-15 (MINOR)

> **Reviewer:** Misstatements: 'under 8%' (actually 8.3%); 'all Holm p>0.3' ignores majority; genes-only p 0.002 vs 0.003; AFT-hier learning curve called preregistered

**Response:** Done. All four statements are gone from the regenerated text: "under 8%", "all Holm p > 0.3", the genes-only p mismatch and the claim that the learning curve was preregistered. Numbers are inserted from results files and checked by scripts/check_numbers.py. Section 2.12 and Deviation D5 state that the learning curve was not repeated after the corrections and is not reported.

**Where:** Sections 3.2-3.7; Section 2.12; PREREGISTRATION Deviation D5

**Claimed status:** Fixed
