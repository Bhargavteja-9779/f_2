# Response to reviewer R04 (ML methods and code audit)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 10, Acknowledged as limitation: 1, Disagree: 0, Open (not addressed): 2

## R04-1 (FATAL)

> **Reviewer:** Reported censoring gains (Sec 3.3, external-set RQ2) are artefacts: comparator mis-coding plus ~457 mis-parsed WRAIR '<=25'/'<=12' K. pneumoniae records; after correction mean gain on top tasks falls 0.211->0.082 and carbapenem/cipro gains vanish; excluding 7 affected tasks external RQ2 p 0.019->0.41

**Response:** Done. Both causes are corrected under Amendment A2 (corrections 1 and 2).
- MIC values more than 0.15 log2 from the doubling series are removed: 1,515 records, including the WRAIR "≤25"/"≤12" values. See scripts/make_qc_v2.py, data/QC_V2.md and Section 2.2.
- Censored-as-exact comparators now code "> x" as 2x: src/bpdrift/models.py RegExact.fit and src/bpdrift/experiment.py exactify.
After the full re-run the reviewer's finding holds. Section 3.2: AFT vs censored-as-exact regression +0.019 (Holm p = 0.19) on the locked test and +0.007 (Holm p = 0.64) on the external set. Section 3.2 (paragraph 3) states that the v1 right-censoring effect "did not persist after mis-parsed MICs were removed and the '> x' coding was made consistent". Supplementary Table S3 compares v1 and v2, and the title and abstract were rewritten around the null result.

**Where:** Section 2.2 (off-series QC, 1,515 records); Section 2.7 ('> x as 2x'); src/bpdrift/models.py RegExact.fit; src/bpdrift/experiment.py exactify; scripts/make_qc_v2.py; Section 3.2; Supplementary Table S3

**Claimed status:** Fixed

## R04-2 (MAJOR)

> **Reviewer:** reg_exact and abl_aft_exactified code '>x' as 4x (and '>=x' as 2x), contradicting Sec 2.8 '> x as 2x'

**Response:** Done. RegExact.fit now uses y = a for right-censored records, where parse_mic stores "> x" with lower bound 2x. exactify no longer doubles a second time. Both now match Section 2.7 ("≤ x as x, > x as 2x"), and tests/test_a2_fixes.py covers them (Amendment A2 correction 2).

**Where:** src/bpdrift/models.py RegExact.fit; src/bpdrift/experiment.py exactify; Section 2.7; tests/test_a2_fixes.py

**Claimed status:** Fixed

## R04-3 (MAJOR)

> **Reviewer:** Holm applied per compare() call not per preregistered RQ family; RQ3 EUCAST->CLSI 'win' (p=0.039) does not survive; RQ3 decision rule fails so portability claim unsupported

**Response:** Done; see R03-3. Holm is applied within the preregistered families (Section 2.10; scripts/statistics_v2.py), and RQ3 is reported as not supported (Section 3.6; Table 5). The v1 error is declared as Deviation D2.

**Where:** Section 2.10; Section 3.6; Table 5; scripts/statistics_v2.py; Deviation D2

**Claimed status:** Fixed

## R04-4 (MAJOR)

> **Reviewer:** 'Calibrated MICs' contradicted: exact-MIC EA of AFT 0.551 vs 0.725 reg_exact (p=1.6e-6), unreported; interval EA lenient; ECE not better; sigma tuned by bacc

**Response:** Done. The phrase "calibrated MICs" no longer appears. Section 3.3 reports the exact-EA deficit of AFT vs censored-as-exact regression (−0.146, Holm p < 0.001; median exact EA 0.613 vs 0.776), and the Abstract repeats it. Table 2 reports ECE for every method; the AFT median ECE is 0.064. Sigma is still tuned by inner-CV bAcc (Section 2.8). We now describe AFT predictions only in terms of category and EA, not calibration.

**Where:** Section 3.3; Table 2 (EA_exact_median, ECE_median); Abstract; Section 4 para 2

**Claimed status:** Fixed

## R04-5 (MAJOR)

> **Reviewer:** AMRFinderPlus rule baseline is a straw man: counts intrinsic genes (blaEC, blaOXA-51 family, oqxAB) so predicts all NS in several tasks; missing kanamycin/oxacillin/linezolid keys

**Response:** Done. Intrinsic determinants are excluded, and kanamycin, oxacillin and linezolid now have drug keys (src/bpdrift/rules.py; Amendment A2 correction 5; Section 2.7). The corrected rule had mean bAcc 0.889, numerically above the AFT model (−0.015, Holm p = 0.49; Section 3.4, Table 4). The manuscript now treats it as the bar to beat (Section 4, paragraph 4). The class-level cefoxitin mapping remains (see R01-5).

**Where:** src/bpdrift/rules.py (INTRINSIC_FAMILIES; kanamycin/oxacillin/linezolid keys); Section 2.7; Section 3.4; Table 4

**Claimed status:** Fixed

## R04-6 (MAJOR)

> **Reviewer:** Non-standard VME/ME (I folded into NS); no minor errors; AFT has highest VME among ML methods (0.090) and this is not discussed

**Response:** Done. Standard VME and ME on the three-category truth are reported (see R01-4). Section 3.4 (paragraph 2) discusses error profiles directly: the rule has the lowest pooled VME (0.036), AFT has 0.077, and in a post hoc comparison "the AFT model's per-task VME rate exceeded the rule's by a mean of 0.052 (Holm p = 0.002)". Table 2 shows that the multiclass model now has the highest pooled VME among allele-level learners (0.090). Minor errors are not reported separately.

**Where:** Section 2.9; Table 2; Section 3.4 para 2; Figure 6B

**Claimed status:** Fixed

## R04-7 (MODERATE)

> **Reviewer:** Tuning not equal: edition-specific classifiers tuned on CLSI 2026; no class weighting/threshold tuning for binary models; AFT larger space same 12 draws; linear gets 5

**Response:** Not addressed. Every method, including binary_clsi2020 and binary_eucast2026, is still selected by inner-CV bAcc under CLSI 2026 (src/bpdrift/experiment.py tune: evaluate(..., editions=[PRIMARY_EDITION])). Section 2.8 states this generally. No class weighting or threshold tuning was added. Linear models still get five penalty values; Section 2.8 states this, so the text no longer claims that budgets are identical in count. No sensitivity analysis with a larger budget was run. Left open.

**Where:** Section 2.8; src/bpdrift/experiment.py tune (editions=[PRIMARY_EDITION])

**Claimed status:** Open (not addressed)

## R04-8 (MODERATE)

> **Reviewer:** Config sampling seed uses salted Python hash(); PYTHONHASHSEED never set so tuning search is not reproducible

**Response:** Done. Configuration sampling is now seeded with zlib.crc32("method|species|drug") instead of the salted hash() (src/bpdrift/experiment.py tune; Amendment A2 correction 6). All methods were re-tuned in the A2 run. Section 2.8: "Configuration sampling was seeded deterministically from the method and task names."

**Where:** src/bpdrift/experiment.py tune (zlib.crc32 seed); Section 2.8; Amendment A2 correction (6)

**Claimed status:** Fixed

## R04-9 (MODERATE)

> **Reviewer:** Numbers/claims inconsistent with results: 0.858 is a mean; 'all Holm p>0.3' false; EA in 'dilutions'; 'numerically above' false (median -0.0003); AFT-hier 'median' 0.827 is mean; linezolid silently dropped; access count 1186 vs 1341

**Response:** Done. The text was regenerated, and every number is inserted from results files (scripts/collect_values.py) and checked by scripts/check_numbers.py.
- 0.858: the sentence has been removed.
- "All Holm p > 0.3": removed.
- EA "dilutions": EA is now a proportion.
- "Numerically above": removed. Section 3.6 gives explicit means.
- AFT-hier "median" 0.827: removed.
- Linezolid: explained in Section 3.5 and Deviation D8.
- Access count: 2,628, matching results/test_access_log.csv (Section 2.11).

**Where:** Sections 2.11, 3.2-3.6; scripts/check_numbers.py; Deviation D8

**Claimed status:** Fixed

## R04-10 (MODERATE)

> **Reviewer:** Categorical evaluation drops indeterminate records (median 0.43% in selected tasks) so censoring barely affects labels; RQ3 editions compared on different record subsets

**Response:** Partly done. Section 4 (paragraph 2) now uses the reviewer's point to explain the null categorical result: "a censored reading usually lies entirely on one side of the breakpoint (in the median task only 0.1% of records were indeterminate under CLSI 2026)". The source is results/audit_rq1.json, selected_tasks_median_indeterminate_clsi2026 = 0.0006. Section 2.4 states that indeterminate records are excluded per edition. The RQ3 comparisons were not restricted to records determinate under both editions, and no interval log-score was added.

**Where:** Section 4 para 2 ('in the median task only 0.1% of records were indeterminate under CLSI 2026'); Section 2.4

**Claimed status:** Fixed

## R04-11 (MODERATE)

> **Reviewer:** Tasks treated as independent despite shared species/isolates/submitters; degenerate median CIs; per-task CIs (prereg) not reported

**Response:** Done; see R03-1 and R03-2. The analysis now uses a species-cluster bootstrap of the mean difference and leave-one-species-out p-values, and reports mean and median side by side. Supplementary Table S2 gives per-task CIs for the AFT model. No mixed model was fitted.

**Where:** Section 2.10; Tables 3-6; Supplementary Table S2

**Claimed status:** Fixed

## R04-12 (MODERATE)

> **Reviewer:** A1 amendment designed from test-set inspection; 67% of fresh-task test records are isolates already in main locked test; failed primary H1 (p=0.055) upgraded via secondary subset

**Response:** Acknowledged; cannot be fixed without new data. Section 2.11 states that A1 was chosen after the error analysis of the first run and that the fresh set "is not independent of the first locked test (its locked-test isolates overlap)". Section 3.5 reports the A1 confirmation as not significant, and the 53-task effect is labelled post hoc (Section 2.12). Section 4 (paragraph 3) says the effect "needs confirmation on independent data before it is used as a default". Section 4 (paragraph 5) says the corrected analysis "is not a fresh confirmation". No post-freeze confirmation set was collected.

**Where:** Section 2.11; Section 3.5 para 3; Section 4 paras 3 and 5

**Claimed status:** Acknowledged as limitation

## R04-13 (MINOR)

> **Reviewer:** Undocumented interval rules for >= and <; off-grid Etest handling; ad hoc multiclass straddle; in-sample residual SD; n_amr_tokens leaks unseen alleles; DB version mismatch; learning curve confound

**Response:** Partly addressed.
- Done: off-series gradient-strip values are removed by the QC step (Section 2.2).
- Done: the confounded learning curve is no longer reported (D5).
- Not done: Section 2.3 still defines intervals only for "= x", "≤ x" and "> x". The multiclass straddle rule and the in-sample residual SD of reg_exact are still undocumented. The token-count feature (N:n_tokens in src/bpdrift/hierfeat.py; "plus the number of determinants" in Section 2.6) still counts out-of-vocabulary tokens. The unmatched-token rate against catalogue 2026-10-29.1 is not reported.

**Where:** Section 2.3; Section 2.2; Section 2.6; src/bpdrift/hierfeat.py (N:n_tokens)

**Claimed status:** Open (not addressed)
