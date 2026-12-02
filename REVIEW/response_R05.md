# Response to reviewer R05 (Data validity and generalisation)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 3, Acknowledged as limitation: 7, Disagree: 0, Open (not addressed): 2

## R05-1 (FATAL)

> **Reviewer:** 457 mis-parsed WRAIR K. pneumoniae MICs ('<=25'/'<=12' deposited S, missing decimal) undetected; no grid/range/category validation; they create the reg_exact collapse behind Sec 3.3 and external RQ2 support (reviewer re-run: Kp imipenem gain 0.30->0.01; mean gain 0.211->0.082; external RQ2 p 0.019->0.41 when excluded)

**Response:** Done; see R04-1. A doubling-series QC step (Section 2.2: "removes records whose decimal point was lost on deposit, such as '≤25' for '≤0.25'"; 1,515 records, 0.4%) was added under Amendment A2 before any re-run. After the re-run the external RQ2 bAcc result is +0.007, Holm p = 0.64 (Section 3.2), consistent with the reviewer's re-analysis. A category-consistency validation against deposited S/I/R was not added beyond the audit.

**Where:** Section 2.2; scripts/make_qc_v2.py; data/QC_V2.md; Section 3.2; Supplementary Table S3

**Claimed status:** Fixed

## R05-2 (MAJOR)

> **Reviewer:** 'Held-out laboratories' not independent: submitter strings split one programme (FDA vs FDA-CVM, NARMS PRJNA292661 3481 test/1707 train Salmonella); 44 shared BioProjects not disclosed; reviewer BioProject-disjoint re-eval keeps relative claim but lowers absolute performance

**Response:** Acknowledged as a limitation. Section 2.5 now states: "Submitter groups are not fully independent: several are partner laboratories of the same surveillance programmes, and 64% of locked-test isolates belong to a BioProject that also has training isolates of the same species, against 1.8% of external isolates." Section 4 (paragraph 5) says the locked test "resembles internal validation more than its name suggests" and that the external set "is the more independent test". The phrase "laboratories it had never seen" is gone. We did not re-run a BioProject-disjoint evaluation.

**Where:** Section 2.5; Section 4 para 5

**Claimed status:** Acknowledged as limitation

## R05-3 (MAJOR)

> **Reviewer:** Cluster-disjoint analysis weak: 51.5% of locked test in train SNP clusters, 39% share cluster AND identical genotype with a train isolate; isolates without PDS cluster counted as disjoint (1965/3845); PDS clusters are not lineages; no ST-held-out evaluation

**Response:** Acknowledged as a limitation. Section 4 (paragraph 5) reports that 52% of locked-test isolates share a SNP cluster with training. The cluster-disjoint analysis is now only a sensitivity check (Section 3.2: "Results on cluster-disjoint isolates were similar") and is no longer used to support any claim. Isolates without a Pathogen Detection cluster are still counted as disjoint, and no ST-held-out evaluation was done.

**Where:** Section 4 para 5 ('52% share a SNP cluster'); Section 2.9; Section 3.2

**Claimed status:** Acknowledged as limitation

## R05-4 (MAJOR)

> **Reviewer:** 'External temporal' set is defined by submission date: 98.6% collected before 2025 (median 2021); also new submitters, non-US (UK/Canada/Brazil), 92% human, newer AMRFinderPlus DB; conflated shifts presented as temporal

**Response:** Acknowledged. The manuscript now says "external set" ("isolates submitted on or after 1 January 2025", Section 2.5), not "external temporal". Section 4 (paragraph 5): "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change." No collection-date-based temporal split was added.

**Where:** Section 2.5; Section 4 para 5

**Claimed status:** Acknowledged as limitation

## R05-5 (MAJOR)

> **Reviewer:** Human systemic clinical breakpoints applied to mostly non-human isolates (locked test 28% human; E. coli 6%, Salmonella 1%); no ECOFF/veterinary interpretation; clinical framing (VME/ME) inappropriate

**Response:** Acknowledged as a limitation, with an added subgroup analysis. Section 2.4: "Human clinical breakpoints were applied to all isolates, including those from animals and food (Section 4)." Section 4 (paragraph 5) discusses ECOFFs (Kahlmeter and Turnidge, 2023). Section 3.7 reports a human-source subgroup: median bAcc 0.853 for AFT and 0.890 for the rule in 40 tasks, vs 0.930 and 0.930 for non-human sources. No ECOFF or veterinary analysis was done.

**Where:** Section 2.4; Section 3.7 para 2; Section 4 para 5

**Claimed status:** Acknowledged as limitation

## R05-6 (MAJOR)

> **Reviewer:** Pooled heterogeneous phenotypes (Sensititre/Vitek/Phoenix/Etest off-grid) confounded with submitter and split; method/lab effects unmodelled; RQ1 2.7% 'inconsistency' conflates breakpoint drift with error

**Response:** Acknowledged. Section 3.1: "The audit cannot separate breakpoint drift from laboratory or deposition error." Section 4 (paragraph 5): "Phenotypes come from several methods and platforms that we could not model." Method and laboratory effects are not modelled or stratified.

**Where:** Section 3.1 para 2; Section 4 para 5

**Claimed status:** Acknowledged as limitation

## R05-7 (MAJOR)

> **Reviewer:** Lab/subgroup heterogeneity hidden: per-held-out-lab AFT bacc 0.44-1.00 (within-task range up to 0.56); Salmonella test 40% not ~20%; tiny NS counts in some tasks; failure tasks (E. coli cefotaxime 0.500, P. aeruginosa imipenem 0.480) not discussed; per-task CIs missing

**Response:** Done in part. Section 3.7 (paragraph 2) now reports: "Performance varied more between held-out laboratories than between methods. Across the 44 tasks with at least two scorable test submitters, the median within-task range of AFT bAcc across submitters was 0.11, and the widest was 0.52 (Supplementary Table S5)." Supplementary Table S2 gives per-task bAcc and AFT isolate-bootstrap CIs, and Table S4 gives results per species. Individual failure tasks are not discussed in the text. The per-species test share is shown in Table 1 (Salmonella 3,937 locked-test of 9,922 isolates), and the text no longer gives the approximate "about a fifth" figure per species.

**Where:** Section 3.7 para 2; Supplementary Table S5; Supplementary Table S2; Supplementary Table S4

**Claimed status:** Fixed

## R05-8 (MODERATE)

> **Reviewer:** Fresh A1 confirmation reuses inspected isolates: 67% of fresh-task test records (100% for 4 species) are isolates from main locked test; linezolid silently dropped; H1 failed (p=0.055)

**Response:** Acknowledged. Section 2.11 states that the fresh task set "is not independent of the first locked test (its locked-test isolates overlap)". Amendment A2 gives the 67% figure. Section 3.5 explains the S. aureus–linezolid exclusion and reports the confirmation as not significant (Holm p = 0.83). No new isolates were used.

**Where:** Section 2.11; Section 3.5 para 3; Deviation D8; Amendment A2 'Runs'

**Claimed status:** Acknowledged as limitation

## R05-9 (MODERATE)

> **Reviewer:** Motivating 58% censoring barely affects categorical labels: median indeterminate share in selected tasks 0.43%

**Response:** Done; see R04-10. Section 4 (paragraph 2) states that in the median task only 0.1% of records were indeterminate under CLSI 2026. It uses this to explain why collapsing censored values loses little on the categorical endpoint. The motivating 58% statistic is still reported (Section 3.1), but it is no longer presented as evidence that censoring changes categories.

**Where:** Section 4 para 2

**Claimed status:** Fixed

## R05-10 (MODERATE)

> **Reviewer:** AMRFinderPlus DB version varies and is confounded with split (locked 50% 2025-12-03.1, external 46% 2026-08-07.1); catalogue circularity not quantified

**Response:** Acknowledged, not quantified. Section 4 (paragraph 5) states that the external set mixes AMRFinderPlus versions and that "The genotype is the AMRFinderPlus call, which is informed by phenotype, and all determinant-based methods inherit its gaps." Database version by split is not tabulated or stratified, and circularity is not quantified (see R01-7).

**Where:** Section 2.1; Section 4 para 5

**Claimed status:** Acknowledged as limitation

## R05-11 (MINOR)

> **Reviewer:** Deduplication only within submitter/date; cross-programme resubmissions and split samples not checked

**Response:** Not addressed. Section 2.2 removes only conflicting duplicate MICs within isolate–drug pairs (1,380 pairs). Cross-programme resubmissions and split samples were not checked. Left open.

**Where:** Section 2.2

**Claimed status:** Open (not addressed)

## R05-12 (MINOR)

> **Reviewer:** data/raw and data/interim git-ignored; make_splits.py depends on unshipped interim file; licence statement incomplete

**Response:** Not resolved. data/raw/ and data/interim/ are still git-ignored (.gitignore lines 1–2), and scripts/make_splits.py still reads data/interim/mic_long.parquet. The README now documents the full regeneration path from download (commit 7e4dbd652), but the interim file itself is not shipped. The Data Availability statement still has the [REPOSITORY URL]/[Zenodo DOI] placeholders (human item). The licence statement in data/DATASETS.md is unchanged.

**Where:** back['Data Availability Statement'] in manuscript/build/matter.json; .gitignore; scripts/make_splits.py; data/DATASETS.md; README.md

**Claimed status:** Open (not addressed)
