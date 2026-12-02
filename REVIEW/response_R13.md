# Response to Reviewer R13 (busy reader)

Manuscript version answered: v2 (amendment A2 corrected re-analysis; rendered text manuscript/rendered/manuscript.md). The review was written against v1 (commit 8fbc48fd1). Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. Section numbers refer to the v2 manuscript, whose figures and tables were renumbered (v1 Tables 2–5 and Figure 7 no longer exist).

Claimed status (for the independent verifier; the authors do not close issues): fixed 9, open 2.

## R13-1 (MAJOR)

> Title and abstract attribute laboratory and edition transfer to censoring-aware modelling, but the censored loss gave no held-out gain (primary failed) and portability was never compared with re-thresholded MIC regression or linear interval regression

**Response:** The title and Abstract no longer attribute laboratory or edition transfer to censoring-aware modelling. The Abstract states the censored loss "did not improve balanced accuracy" and that re-reading the MIC model "was non-inferior to classifiers retrained for each edition but not better than classifiers left on the old edition". We did not add portability analyses for re-thresholded censored-as-exact or linear interval regression. Since the claim is now only about re-reading an MIC model, not about censoring, we did not run these analyses.

*Where:* Title; Abstract; Sec 3.6; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## R13-2 (MAJOR)

> Abstract and Fig 3B convey a 'confirmed' and 'consistent' hierarchical improvement, but registered A1-H1 p=0.055 (n=15) and the mean vs the hierarchical binary classifier is -0.004; figure gives no p-values

**Response:** Sec 3.5: "The registered confirmation of amendment A1 was not significant. On the fresh tasks (15 with both categories present in the test data; S. aureus and linezolid had only susceptible test isolates), hierarchical AFT differed from allele-level AFT by +0.013 (CI −0.055 to +0.059; Holm p = 0.83) and from the hierarchical binary classifier by −0.032 (Holm p = 0.83)." The former Figure 3B is gone. Every comparison figure (Figures 3–5) now prints wins/losses and Holm-adjusted p-values next to each interval.

*Where:* Abstract; Sec 3.5; Figures 3–4 (p-values shown). *Evidence:* figures/Figure4_features_vs_learners.png; tables/Table6_hierarchical.md. *Claimed status:* fixed.

## R13-3 (MAJOR)

> Fig 5 shows marginal distributions that suggest a 0.04-0.09 advantage over stale classifiers; paired median differences are 0.005-0.012 and not significant under the registered family; 'numerically above' the 2026 classifier is false

**Response:** Figure 5 now shows paired differences (AFT minus classifier) with species-cluster CIs, wins/losses and Holm p, not marginal distributions. Sec 3.6 reports the paired differences and "RQ3 was therefore not supported"; "numerically above" was removed.

*Where:* Figure 5; Sec 3.6; Table 5. *Evidence:* figures/Figure5_portability.png; tables/Table5_portability.md. *Claimed status:* fixed.

## R13-4 (MAJOR)

> Busy reader concludes the censored AFT is the advance; the actual contribution is the data audit, a largely negative loss result and a feature representation that helps all models (Discussion says so)

**Response:** The paper has been reframed accordingly. The contributions paragraph in Sec 1 lists the audit, the test of the censored-likelihood claim, the separation of features, learners and rule, portability and error analysis. The Discussion opens: "keeping censored MICs in training mattered far more than how they were modelled", and the recommendations (Sec 4, last paragraph) do not advocate the AFT model.

*Where:* Title; Abstract; Sec 1 (contributions); Sec 4 para 1; Sec 5. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## R13-5 (MAJOR)

> Fig 6B: 5 of 8 shown features are not drug-relevant (co-resistance or lineage markers) and the rank-3 n_tokens feature is silently removed; contradicts the 'interpretable structure' claim

**Response:** See R09-5. The text now states that the model "relied on drug-relevant determinants, but not exclusively", with 17 of 53 tasks below half. The silent exclusion of the n_tokens feature from the share remains and is tracked as open under R12-4.

*Where:* Figure 6C; Sec 3.7 para 3. *Evidence:* figures/Figure6_errors_and_determinants.png; results/shap_top10_aft_hier_v2.csv. *Claimed status:* fixed.

## R13-6 (MAJOR)

> Abstract and figures report only balanced accuracy and hide that AFT has 3x the very-major-error rate of the AMRFinderPlus rule (0.090 vs 0.029)

**Response:** The Abstract now says "all learners had higher pooled very-major-error rates than the rule". Sec 3.4 gives pooled VME 0.077 (AFT) vs 0.036 (rule). Figure 6B plots VME against ME for the rule and seven learners with acceptance limits.

*Where:* Abstract; Sec 3.4; Figure 6B. *Evidence:* tables/Table2_methods.md; figures/Figure6_errors_and_determinants.png. *Claimed status:* fixed.

## R13-7 (MODERATE)

> 'Gains on later submissions' claimed but no figure shows temporal results; the gain is mainly EA (+0.026 proportion, mislabelled as 'dilution'), with balanced-accuracy median +0.003

**Response:** The claim about gains on later submissions was removed. External-set results are shown in Figure 3B for bAcc, interval-aware EA and exact EA (as proportions) and reported in Sec 3.2–3.3 (e.g. bAcc vs regression +0.007, Holm p = 0.64).

*Where:* Sec 3.2; Sec 3.3; Figure 3B. *Evidence:* figures/Figure3_censoring.png. *Claimed status:* fixed.

## R13-8 (MODERATE)

> Fig 4 (exploratory, does not replicate on fresh tasks with v1 features) and Fig 7 (post hoc, weakest comparators, overlapping CIs) are presented as confirmatory; 'not a larger model' inference is untested

**Response:** The mechanism figure is now Supplementary Figure S1, with a caption beginning "Exploratory, not preregistered". It includes the 15 A1 tasks, so the non-replication is visible. The learning-curve figure and the "not a larger model" inference were removed (Sec 2.12; D5).

*Where:* Supplementary Figure S1 (exploratory); Sec 2.12; PREREGISTRATION.md D3, D5. *Evidence:* figures/FigureS1_mechanism_exploratory.png. *Claimed status:* fixed.

## R13-9 (MODERATE)

> The unseen-allele failure mode motivating amendment A1 appears in no figure or table

**Response:** Not addressed. Sec 4 explains the representation result qualitatively ("Many test isolates carry alleles that are rare or absent in a task's training data"), but no figure or table quantifies unseen alleles. The earlier 15–38% figure was removed because no logged script produced it (R08-5).

*Where:* Sec 4 para 3 (qualitative only). *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R13-10 (MINOR)

> Figure layout: overlapping labels in Fig 3, text overflow and '8 taxgroups' in Fig 1, annotation overlap in Fig 6A, undisclosed clipping at +/-0.3 in Fig 3

**Response:** Partly addressed. Figure 3 (forest plot, no clipping) and Figure 6 (new panels A–C, no overlapping annotations) were rebuilt. Figure 1 still says "8 taxonomic groups", and the right-hand box's line "CLSI 2020 · CLSI 2026 · EUCAST 2026" reaches the box border.

*Where:* Figure 1; Figures 3 and 6. *Evidence:* figures/Figure1_overview.png. *Claimed status:* open.

## R13-11 (MINOR)

> Abstract says 53 tasks across eight species (tasks span seven) and 16 fresh tasks (tests use 15)

**Response:** The Abstract now uses "eight species" only for the linked data set and gives "53 preregistered species–drug tasks" and "15 further tasks". Sec 2.5 states "53 tasks in 7 species".

*Where:* Abstract; Sec 2.5; Sec 3.5. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.
