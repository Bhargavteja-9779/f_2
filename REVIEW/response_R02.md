# Response to reviewer R02 (Novelty and prior art)

Manuscript version: v2 (Amendment A2 corrected re-analysis). The reviewer's comments were made on v1 (commit 8fbc48fd1). Section, Table and Figure numbers below refer to v2: manuscript/rendered/manuscript.md (the text with the real numbers filled in), manuscript/build/matter.json (back matter and captions), tables/ and figures/. Corrections are registered in experiments/PREREGISTRATION.md (Deviations D1–D8 and Amendment A2) and re-run in results/runs_v2, results/statistics_v2.json and results/posthoc_v2.json. Each response is marked with the status the authors claim; an independent verifier, not the authors, decides whether an issue is closed.

We thank the reviewer. Several issues in this report changed the paper's conclusions. After the corrections, the headline claim of v1, that censoring-aware boosting improves categorical prediction and portability across editions, is no longer supported. The manuscript has been rewritten to say so (title, Abstract, Sections 3–5).

Status summary: Fixed: 8, Acknowledged as limitation: 0, Disagree: 0, Open (not addressed): 4

## R02-1 (MAJOR)

> **Reviewer:** Probable direct prior art (Zenodo 23279195, Oct 2026: interval-censored likelihood + gradient-boosted AFT for genomic MIC prediction, BV-BRC K. pneumoniae, leave-one-study-out) not cited; central novelty claim contradicted

**Response:** Done. The Zenodo deposit is cited as Shuaibu (2026), "Censored MIC values require a censored likelihood: data, code and results" (doi 10.5281/zenodo.23279195, verified in manuscript/references/verification.csv). Section 1 (paragraph 3) describes its design: bound substitution, discarding, dichotomising and an interval-censored gradient-boosted AFT learner on K. pneumoniae from BV-BRC, scored by held-out interval-censored log-likelihood. The contribution is restated as testing whether that advantage carries over to categorical calls and EA "across species and across laboratories that were not seen in training". Section 4 (paragraph 2) compares results: "The censored-likelihood result is narrower than, not contrary to, the argument that censored MICs require a censored likelihood (Shuaibu, 2026)", and explains why. The title no longer claims the method as new.

**Where:** Section 1 para 3; Section 4 para 2; reference list (Shuaibu, 2026, doi 10.5281/zenodo.23279195)

**Claimed status:** Fixed

## R02-2 (MAJOR)

> **Reviewer:** Censored/AFT modelling of MICs presented as new; established in MIC statistics (AFT, censored mixture models, interval regression; adeIJK interval-censored audit 2026)

**Response:** Done. Section 1 (paragraph 3) now opens: "Statistical treatments of censored MICs are well established for describing MIC distributions and their trends, including accelerated-failure-time (AFT) and censored mixture models (van de Kassteele et al., 2012; Zhang et al., 2020; Michael et al., 2020), and interval regression has been used to estimate the MIC effects of resistance determinants ... (Lipworth et al., 2025)." The censored likelihood is no longer presented as new. The study is framed as a test of an established likelihood in a pooled, multi-laboratory predictive setting. The adeIJK interval-censored audit mentioned by the reviewer is not cited.

**Where:** Section 1 para 3

**Claimed status:** Fixed

## R02-3 (MAJOR)

> **Reviewer:** Breakpoint portability is a trivial property of any MIC predictor and stale binary classifiers were not significantly worse (2/3 scenarios ns; third not significant under preregistered Holm family); 'which a fixed binary classifier cannot do' unsupported; no adaptive binary baselines

**Response:** Done. The sentence "which a fixed binary classifier cannot do" has been removed. Holm is now applied over the whole preregistered RQ3 family (Section 2.10). Section 3.6 reports all three stale-classifier comparisons as non-significant: +0.031 (Holm p = 0.29), +0.022 (p = 0.10) and −0.008 (p = 0.87). It concludes that "a single MIC model can serve several editions without retraining, but on these data it offered no accuracy advantage over keeping a classifier per edition". We report classifiers retrained for each target edition as the adaptive binary baseline (+0.025 and −0.004). We did not add threshold-shifting or label-shift-corrected binary baselines.

**Where:** Abstract; Section 3.6; Table 5; Figure 5; Section 4 para 4; Section 5

**Claimed status:** Fixed

## R02-4 (MAJOR)

> **Reviewer:** Batisti Biffignandi 2024 mischaracterised as single-lab constant-limit (abstract: censored within varying ranges, guidelines change over time); Nguyen 2019 temporal stability analysis ignored

**Response:** Not addressed. Section 1 (paragraph 3) still says "single-laboratory studies avoid the problem of varying limits (Batisti Biffignandi et al., 2024)". The reviewer showed this description is inaccurate. The temporal-stability analysis of Nguyen et al. 2019 is still not mentioned. Left open; both sentences need revising.

**Where:** Section 1 para 3 ('single-laboratory studies avoid the problem of varying limits (Batisti Biffignandi et al., 2024)')

**Claimed status:** Open (not addressed)

## R02-5 (MODERATE)

> **Reviewer:** Comparator attribution to Nguyen 2018a (regression) vs 2018b (multiclass) unverified; JCM paper is 2019 in reference list but 2018b in text

**Response:** Done. "Nguyen 2018b" has been removed. The text cites Nguyen et al. 2018 (Sci Rep) and Nguyen et al. 2019 (JCM), matching the reference list and Crossref (manuscript/references/verification.csv). Section 2.7 now describes the regression and multiclass comparators by their form and no longer attributes them to either paper.

**Where:** Section 1 para 2-3 (Nguyen et al., 2018; Nguyen et al., 2019); Section 2.7 (comparators no longer attributed); reference list

**Claimed status:** Fixed

## R02-6 (MODERATE)

> **Reviewer:** Catalogue-hierarchical features claimed without prior art on ontology/class-level AMR features

**Response:** Partly addressed; open on citations. The hierarchical representation is now presented as a feature-engineering effect that helps every learner, not as a contribution of the AFT model. Section 3.5 ("Catalogue-hierarchical features helped every learner") and Section 4 (paragraph 3: "so they belong to the features") say so. Section 2.6 notes that the levels come from the AMRFinderPlus catalogue. We have not cited any prior work using ontology or class-level AMR features, such as CARD ARO or drug-class aggregation. Left open.

**Where:** Section 2.6; Section 3.5; Section 4 para 3

**Claimed status:** Open (not addressed)

## R02-7 (MODERATE)

> **Reviewer:** Aselstyne et al. 2026 undersold: already tested relabelling, CV vs external and phylogeny-aware splits on NCBI AST data

**Response:** Not addressed. Aselstyne et al. 2026 is cited once, in Section 1 (paragraph 4), for the claim that "re-deriving them under current breakpoints changes a noticeable fraction of labels". The text does not say that they also compared cross-validation with external sets and phylogeny-aware with random splits on NCBI AST data, or what this study adds. Left open.

**Where:** Section 1 para 4

**Claimed status:** Open (not addressed)

## R02-8 (MODERATE)

> **Reviewer:** CRyPTIC 2024, Elseifi 2026, McDermott 2016, Kahlmeter 2023 in reference list but uncited; quantitative genome-MIC prior work not discussed

**Response:** Done. Each of these is now cited where it is relevant. McDermott et al. 2016 is cited for rule-based calls in Salmonella and CRyPTIC 2024 for quantitative MIC prediction (Section 1, paragraph 2). VanOeffelen et al. 2021 is cited for public genome–MIC resources (Section 1, paragraph 1) and Elseifi et al. 2026 for inflated estimates (Section 1, paragraph 4). Kahlmeter and Turnidge 2023 is cited for ECOFFs (Section 4, paragraph 5). A script check confirmed that every entry in manuscript/references/references.md is cited in manuscript/rendered/manuscript.md.

**Where:** Section 1 paras 1-4; Section 4 para 5; reference list

**Claimed status:** Fixed

## R02-9 (MINOR)

> **Reviewer:** Lipworth 2025 did test predictive performance and adjusted for population structure; 'not to train predictive models' inaccurate

**Response:** Done in substance. The inaccurate sentence has been removed. Section 1 (paragraph 3) now says that "interval regression has been used to estimate the MIC effects of resistance determinants in one hospital's Escherichia coli collection (Lipworth et al., 2025)", and Section 2.7 uses their linear interval regression as a comparator. The text does not explicitly say that Lipworth et al. also reported predictive accuracy and adjusted for population structure.

**Where:** Section 1 para 3; Section 2.7

**Claimed status:** Fixed

## R02-10 (MINOR)

> **Reviewer:** Hu et al. 2024 paraphrase ('evaluation choices dominate') overstated

**Response:** Not addressed. Section 4 (paragraph 4) still says "consistent with benchmarks in which evaluation choices dominate reported accuracy (Hu et al., 2024)". The paraphrase needs to be softened to what Hu et al. report. Left open.

**Where:** Section 4 para 4 ('consistent with benchmarks in which evaluation choices dominate reported accuracy (Hu et al., 2024)')

**Claimed status:** Open (not addressed)

## R02-11 (MINOR)

> **Reviewer:** Novelty claim of re-interpretation under 32 editions vs 3 actually evaluated

**Response:** Done in the manuscript. The manuscript claims re-reading only under the three editions actually evaluated: CLSI 2020, CLSI 2026 and EUCAST 2026 (Abstract; Sections 2.9 and 3.6). Section 2.1 states only that editions 2011–2026 were available from the AMR package. The internal note literature/novelty_map.md (line 16) still says "32 breakpoint editions". It is not part of the submission, but it must not be used in a cover letter or highlights.

**Where:** Section 2.1; Section 2.9; Section 3.6 (three editions evaluated: CLSI 2020, CLSI 2026, EUCAST 2026)

**Claimed status:** Fixed

## R02-12 (MINOR)

> **Reviewer:** Paidisetty OSF registration labelled [Preprint]

**Response:** Resolved by removal. The Paidisetty OSF registration is no longer cited and is not in the reference list (manuscript/references/references.md). The remaining preprint label (Aselstyne et al., bioRxiv) is correct. The question of how this work relates to that registration is tracked under R00-6.

**Where:** manuscript/references/references.md

**Claimed status:** Fixed
