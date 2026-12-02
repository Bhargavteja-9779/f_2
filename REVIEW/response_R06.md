# Response to reviewer R06 (Compute, deployment and cost-benefit)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 8, Acknowledged as limitation: 1, Disagree: 0, Open (not addressed): 2

## R06-1 (MAJOR)

> **Reviewer:** Cost analysis omits the recommended AFT-hier model and the preregistered prediction-time and memory metrics; fit_eval conflates fit and evaluation; tuning time pseudo-replicated over seeds

**Response:** Done. Supplementary Table S6 now includes hierarchical AFT. Alongside tuning time it reports separate fit time, prediction time per isolate, model size and peak memory for the main models; the fit_eval column is kept separately. Section 3.8 summarises: median tuning 6.3 s for AFT; models about 337 kB, predicting "well under a millisecond per isolate". Tuning time is a per-task median, not summed over seeds. Prediction and memory columns are given for the main models only (NaN for the ablations).

**Where:** Section 3.8; Supplementary Table S6; results/cost_summary_v2.csv; results/pred_cost_v2.csv

**Claimed status:** Fixed

## R06-2 (MAJOR)

> **Reviewer:** With matched hierarchical features a plain binary XGBoost classifier matches or beats AFT-hier (fresh mean BA 0.831 vs 0.827; main median 0.935 vs 0.927; lower VME and ECE); A1-H2 failed; linear interval regression ~= AFT v1

**Response:** Done; we accept the point. Section 3.5 reports that with matched hierarchical features "the AFT model did not differ from censored-as-exact regression (Holm p = 0.18), the binary classifier (Holm p = 0.16), linear interval regression or logistic regression". On the fresh tasks it differed from the hierarchical binary classifier by −0.032. The Abstract and Discussion attribute the gain to the features, not the AFT learner ("they belong to the features").

**Where:** Abstract; Section 3.5 para 1; Table 6; Figure 4B; Section 4 para 3

**Claimed status:** Fixed

## R06-3 (MAJOR)

> **Reviewer:** VME 7-9% (ME ~16% on fresh tasks) for all ML models, far from AST acceptance criteria; fixed 0.5 threshold; no operating-point or abstention analysis

**Response:** Acknowledged; not analysed further. Section 3.4 and Figure 6B report pooled VME and ME against the acceptance limits: only 5 of 53 tasks meet them with AFT, 8 with the rule. Section 4 (paragraph 4) says none of the methods approached them "in more than a handful of tasks", and that the results are retrospective and in silico. The fixed 0.5 threshold is unchanged, and no operating-point or abstention analysis was added.

**Where:** Section 3.4 para 2; Figure 6B; Section 4 para 4

**Claimed status:** Acknowledged as limitation

## R06-4 (MAJOR)

> **Reviewer:** The 'AMRFinderPlus class rule' is a hand-written incomplete DRUG_KEYS map; it predicts a constant for oxacillin, linezolid and kanamycin (BA 0.500), inflating AFT-hier's +0.159 lead on fresh tasks

**Response:** Done. kanamycin, oxacillin (METHICILLIN) and linezolid now have drug keys, and intrinsic genes are excluded (src/bpdrift/rules.py; A2 correction 5). Section 2.7 describes the rule as a catalogue-subclass rule implemented by us ("calls an isolate non-susceptible when any determinant whose catalogue subclass covers the drug is present"). The +0.159 fresh-task lead is no longer reported.

**Where:** src/bpdrift/rules.py (kanamycin, oxacillin, linezolid keys; intrinsic exclusion); Section 2.7; Section 3.5

**Claimed status:** Fixed

## R06-5 (MODERATE)

> **Reviewer:** No logistic-regression baseline; linear interval regression never given hierarchical features; tuning budget not equal (5 vs 12 configs)

**Response:** Done. Amendment A2 added two controls with hierarchical features: L2 logistic regression on CLSI 2026 labels, and linear interval-censored regression (src/bpdrift/models.py LogisticL2; Section 2.7). Section 3.5 and Table 6 report both. The budget difference remains: linear models get five penalty values against 12 configurations for the others. Section 2.8 now states this explicitly.

**Where:** Section 2.7 (L2 logistic regression and linear interval regression with hierarchical features); Section 3.5; Table 6; Section 2.8

**Claimed status:** Fixed

## R06-6 (MODERATE)

> **Reviewer:** Deployability not addressed: mixed AMRFinderPlus DB versions vs a different catalogue for hierarchical features, token-string dependence, unspecified shipped artefact (69 tasks x 10 seeds), no model card or scoring tool

**Response:** Not addressed. We ran no robustness analysis across AMRFinderPlus database versions and did not specify a shipped artefact (seed ensemble or single model). There is no model card, no scoring script and no discussion of retraining cadence. The manuscript now frames the work as a retrospective benchmark, not a deployable predictor (Section 4, paragraph 5: "these are retrospective, in silico results"). Left open.

**Where:** Section 4

**Claimed status:** Open (not addressed)

## R06-7 (MODERATE)

> **Reviewer:** 'Calibrated MICs' unsupported: AFT scale is a fixed hyperparameter tuned on threshold-invariant BA; ECE worse than binary classifiers; no PIT, coverage or reliability diagrams

**Response:** Done by withdrawing the claim; see R04-4. The calibration claim has been removed, and ECE is reported for all methods in Table 2. No PIT, coverage or reliability-diagram analysis was added.

**Where:** Abstract; Section 3.3; Section 4 para 2; Table 2 (ECE_median)

**Claimed status:** Fixed

## R06-8 (MODERATE)

> **Reviewer:** Tuning not reproducible: config sampling seeded with salted Python hash(); release run spans >=14 commits; access count 1,186 in text vs 1,341 rows in log

**Response:** Done for seeding and the access count; see R04-8 and R03-12. The A2 accesses in results/test_access_log.csv come from 6 commits. The manuscript does not state this, and no diff confirming model-neutral code changes is provided.

**Where:** src/bpdrift/experiment.py tune; Section 2.8; Section 2.11; Deviation D1

**Claimed status:** Fixed

## R06-9 (MODERATE)

> **Reviewer:** Learning-curve scaling claim confounded (comparators lack hierarchical features), model capacity never varied, comparators deviate from preregistered 'two strongest'

**Response:** Done by removal. The learning curve and the claim that "broader laboratory coverage, not a larger model" drives performance are gone. Section 2.12 states that "The preregistered learning curve was not repeated after the corrections", and Deviation D5 records that the v1 curve used comparators other than the registered "two strongest".

**Where:** Section 2.12; PREREGISTRATION Deviation D5

**Claimed status:** Fixed

## R06-10 (MINOR)

> **Reviewer:** Numeric inconsistencies: 0.858 vs 0.887 in Sec 3.2; Table 4 means unlabelled; 16 fresh tasks but n=15

**Response:** Done; see R00-5 and R04-9.

**Where:** Sections 3.2-3.5; Table 2 (bacc_median, bacc_mean labelled); Section 3.5 (15 vs 16)

**Claimed status:** Fixed

## R06-11 (MINOR)

> **Reviewer:** Upstream sequencing/assembly/AMRFinderPlus cost and turnaround versus phenotypic AST not discussed

**Response:** Not addressed. Section 3.8 covers model cost only and concludes "Cost does not separate the methods". Upstream sequencing, assembly and AMRFinderPlus cost and turnaround, compared with phenotypic AST, are not discussed. Left open.

**Where:** Section 3.8; Section 4

**Claimed status:** Open (not addressed)
