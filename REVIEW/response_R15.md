# Response to Reviewer 2, novelty and prior art (R15)

Manuscript version answered: v3 (amendment A3 controls and experiments; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are quoted from the current rendered manuscript, tables/ or results/ files. v3 renumbered sections, tables and figures: hierarchical features are now Sec 3.7 (v2 Sec 3.5), the rule comparison Sec 3.5, portability Sec 3.6; v2 Tables 4–6 are now Tables 5–7 (new Table 4 = amendment A3), and v2 Table S8 (post hoc) is now Table S6.

One correction the authors must flag themselves: the size-matched discard control added in response to R15-2 (amendment A3, E2) is misreported in v3. scripts/a3_statistics.py (line ~87) computes `share_size = 1 - mean(all - size_matched) / mean(all - exact_only)`. That is the share of the discard penalty due to the composition of the training set (censored labels at equal size), not the share due to size. By the definition registered in amendment A3, (all − size-matched)/(all − exact-only), size explains 0.055/0.209, about 26%. The "74%" in the Abstract, Sec 2.12, Sec 3.2, Sec 4 and Sec 5 is the composition share. Claims that rest on it are marked open pending correction.

Claimed status (for the independent verifier; the authors do not close issues): fixed 0, limitation 2, open 10.

## R15-1 (MAJOR)

> Title/lead finding (discarding censored MICs harms) is known prior knowledge (Hammel et al. AAC 2003 censored vs standard regression incl. exclusion) and no cited genome-to-MIC study discards censored records; straw-man arm presented as main contribution. Retitle, cite, demote.

**Response:** Partly addressed. The paper was retitled ("Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"). Hammel et al. (2003) is cited in Sec 1 ("That censored and standard regression of MICs can lead to different conclusions was reported two decades ago") and Sec 3.2 ("That excluding censored MICs biases MIC analyses is not new (Hammel et al., 2003)"). The reference list cites it as a 2003 meeting abstract in Clinical Pharmacology & Therapeutics (doi 10.1016/s0009-9236(03)90441-3), not as an AAC article. Still open: (i) the discard result still opens the Abstract and Sec 3.2 and the first recommendation; (ii) the manuscript does not document whether any published genome-to-MIC study discards censored records; (iii) the new framing of the discard result rests on the size decomposition, which is stated the wrong way round (see header).

*Where:* Title; Abstract; Sec 1 para 3; Sec 3.2; Sec 4; Sec 5. *Evidence:* manuscript/references/references.md; scripts/a3_statistics.py; results/a3/statistics_a3.json (E2). *Claimed status:* open.

## R15-2 (MAJOR)

> Discard-censored loss (0.187) is driven by class depletion: exact-only training sets have median 47.5 minority-category isolates, <20 in 20/50 tasks; loss vs minority count Spearman rho=-0.68. Needs size/class-matched subsample and reweighted controls.

**Response:** The requested controls were run on training data (amendment A3, E2; 52 tasks, 7 species). In training-set CV, all records beat exact-only by +0.209 (CI 0.147 to 0.253); a random subsample of all records of the exact-only size beat exact-only by +0.154 (CI 0.106 to 0.199); all records beat that size-matched subsample by +0.055 (CI 0.026 to 0.076); and a subsample matched on both size and susceptible/non-susceptible ratio still beat exact-only by +0.098 (CI 0.030 to 0.131) (results/a3/statistics_a3.json E2.bacc; Table 4). Read correctly, these numbers say that size explains about a quarter of the penalty (0.055 of 0.209) and that most of it remains at equal size, and part of it at equal size and class ratio. v3 states the opposite: Sec 3.2 "so size accounted for 74% (64%–86%) of the penalty", and the Abstract "sample size explained 74% of this loss and the censored labels themselves 0.055". This is a computation error in scripts/a3_statistics.py (line ~87; see header) and must be corrected in the Abstract, Sec 2.12, Sec 3.2, Sec 4, Sec 5 and results/A3_DECISION.md. Not done: a class-reweighted exact-only arm and per-task minority-category counts of the exact-only set.

*Where:* Abstract; Sec 2.12 (E2); Sec 3.2 para 2; Table 4 (E2 rows); Sec 4 para 1; Sec 5. *Evidence:* results/a3/statistics_a3.json (E2); results/a3/e2_task_level.csv; scripts/a3_statistics.py; tables/Table4_amendment_A3.md. *Claimed status:* open.

## R15-3 (MAJOR)

> EA reporting requirement presented as new, but ISO 20776-2, FDA AST guidance (on-scale/evaluable EA) and the MIC R package by cited author Gerada (tolerate_censoring strict/gold_standard/test/both) already define censored-EA variants; none cited.

**Response:** Partly addressed. The two EA definitions are now mapped onto existing conventions. Sec 2.9: "EA was computed in two registered ways, which correspond to the on-scale and off-scale conventions used in evaluations of susceptibility tests (Humphries et al., 2018)", and Sec 4 presents the contribution as showing "how much the choice matters on censored public data". Still open: ISO 20776-2, the FDA AST guidance and the MIC R package (tolerate_censoring) are not cited, and the recommendation in Sec 4 ("essential agreement on censored data should be reported in both its interval-aware and its exact form, next to a constant-predictor baseline") is not explicitly tied to them.

*Where:* Sec 2.9; Sec 4 paras 2 and 7. *Evidence:* manuscript/rendered/manuscript.md; manuscript/references/references.md. *Claimed status:* open.

## R15-4 (MAJOR)

> Rule-vs-ML and representation claims omit overlapping prior work: Pesesky 2016 (Front Microbiol, rules vs ML, gene-family errors), Mahfouz 2020 JAC (rule bAcc/VME/ME), VAMPr 2020 (NCBI antibiograms, gene-family features), MEGARes/CARD ARO hierarchies; Kim 2022 review miscited as benchmark.

**Response:** Partly addressed. Sec 1 now cites "Rule-based and learned predictions have been found close in accuracy on the same isolates (Pesesky et al., 2016), and rule-based accuracy depends on the marker database used (Mahfouz et al., 2020)"; Sec 4 cites Pesesky et al. (2016) for the rule result and VAMPr ("consistent with the use of gene-family-level features in earlier work on NCBI antibiograms (Kim et al., 2020)"). The contribution sentence (Sec 1 last paragraph) no longer claims the rule comparison or the representation as new. Still open: MEGARes, the CARD ARO hierarchy, Lüftinger et al. (2021) and Macesic et al. (2020) are not cited, and Kim et al. (2022), a review, is still cited in Sec 4 under "benchmarks showing that evaluation choices strongly affect reported accuracy (Hu et al., 2024; Kim et al., 2022)".

*Where:* Sec 1 paras 2 and 5; Sec 4 paras 4–5. *Evidence:* manuscript/references/references.md. *Claimed status:* open.

## R15-5 (MAJOR)

> Hierarchical features embed the rule (subclass features plus R:rule_hit), were designed after first-run test error analysis, failed confirmation (p=0.83), CIs include zero; yet Abstract claims gain exceeds any loss choice. Needs family-only and subclass-only ablations.

**Response:** Partly addressed. "More than any choice of loss" was removed; the Abstract and Conclusion no longer mention hierarchical features; Sec 2.6 states that the representation adds "an indicator for any determinant whose subclass covers the drug and the rule's call" and was "designed after an error analysis of the first release run that used locked-test predictions, so it is test-informed"; Sec 3.7 reports that the species-cluster intervals include zero and that the confirmation failed; Sec 4 no longer recommends the features ("We therefore do not recommend them as a default on this evidence"). Still open: the family-only and subclass/class-only ablations were not run, so whether the gain comes from re-encoding the rule's drug map cannot be separated (only the rule indicator was removed: +0.001). Sec 4 also still says "Hierarchical features gave the largest numerical gains of any design choice".

*Where:* Sec 2.6; Sec 3.7; Sec 4 para 5; Table 5 (ablation rows); Table 7. *Evidence:* src/bpdrift/hierfeat.py; tables/Table5_comparators.md; tables/Table7_hierarchical.md. *Claimed status:* open.

## R15-6 (MODERATE)

> Central gap rests on a non-peer-reviewed Zenodo dataset deposit (Shuaibu 2026) as sole source that censored likelihoods are 'the correct way'; Hammel 2003 and Lipworth 2025 precede it; real novelty (first XGBoost-AFT genome-to-MIC test) unstated; deposit-author relation undisclosed.

**Response:** Partly addressed. "Proposed as the correct way" was removed. Sec 1 now cites Hammel et al. (2003) and Lipworth et al. (2025) as prior evidence, says that "Predictive genome-to-MIC models have mostly treated MICs as numbers or classes without a censored likelihood", and describes what the deposit reports: "A recent non-peer-reviewed deposit compares bound substitution, discarding, dichotomising and an interval-censored gradient-boosted accelerated-failure-time (AFT) learner on K. pneumoniae genomes, scoring models by held-out interval-censored log-likelihood (Shuaibu, 2026)." Still open: the manuscript does not state the authors' relationship to the deposit (only the human authors can), the human authors have not yet read the record (AUTHOR_VERIFICATION_CHECKLIST.md, Section C), and the gap statement is now framed around the endpoints rather than as a first application of XGBoost-AFT, which the reviewer asked to be stated or ruled out.

*Where:* Abstract; Sec 1 para 3; Sec 4 para 2. *Evidence:* manuscript/references/verification.csv; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open.

## R15-7 (MODERATE)

> Mechanism of interval-aware vs exact EA reversal is stated as fact in the Discussion but 'not tested directly'; testable from stored predictions (share beyond panel limits, signed step error, EA after clipping).

**Response:** Partly addressed, and the remaining part is stated as untested. Amendment A3 added two training-set experiments on the mechanism (Sec 3.3, Table 4): controlled re-censoring (E1), in which exact EA was lower with the interval likelihood "in eight of nine scenarios", and the AFT scale (E5): "Exact EA fell from 0.62 at σ = 0.5 to 0.41 at σ = 2 … choosing σ by validation likelihood … changed exact EA by a further −0.101 (CI −0.177 to −0.057)". The remaining explanation is labelled as such in Sec 3.3: "A plausible reading, which the experiment does not test directly, is that…". The three quantities the reviewer proposed (share of predictions beyond panel limits, signed step error on exact records, EA after clipping) were not computed from the stored test predictions.

*Where:* Sec 3.3 paras 2–3; Sec 4 para 2; Table 4 (E1, E5). *Evidence:* results/a3/statistics_a3.json (E1, E5); results/A3_DECISION.md. *Claimed status:* limitation.

## R15-8 (MODERATE)

> Novelty claim of testing 'across laboratories not seen in training' undercut: locked test has 64% BioProject and 52% SNP-cluster overlap; only the external set is near-independent, where the primary RQ2 contrast is +0.007 (p=0.64). Make external co-primary; qualify 'multi-laboratory'.

**Response:** Acknowledged as a limitation. The title no longer says "multi-laboratory". Sec 2.5 and Sec 4 give the overlaps and state: "held-out submitter groups are not independent laboratories: 64% of locked-test isolates share a BioProject with training isolates and 52% share a SNP cluster, and the locked test of several species comes mainly from one submitter, so the locked test resembles internal validation more than its name suggests." Sec 3.3 reports the external RQ2 contrasts ("+0.007 and +0.018, with species-cluster intervals including zero"). Not changed: the external set is not made co-primary in the Abstract, and Sec 1 still mentions "a corrected multi-laboratory comparison".

*Where:* Title; Sec 2.5; Sec 3.3; Sec 4 limitations. *Evidence:* tables/Table3_censoring.md; data/splits/isolate_splits.csv. *Claimed status:* limitation.

## R15-9 (MODERATE)

> Breakpoint audit and portability contributions largely replicate Sallam 2025, Aselstyne 2026 and the motivation of Nguyen 2018/VanOeffelen 2021; RQ3 null; added value over those works not stated.

**Response:** Partly addressed. RQ3 is reported as negative: Sec 3.6 "RQ3 is therefore not supported as a general claim", and Sec 4 "Breakpoint portability, the original motivation for predicting MICs, was of little practical value on these data". Edition-specific tuning of the stale classifiers was added (A3, E6). Still open: the manuscript does not say what the audit adds relative to Sallam (2025) and Aselstyne et al. (2026), and the negative RQ3 result is not explicitly set against the Nguyen et al. (2018) / VanOeffelen et al. (2021) motivation.

*Where:* Sec 3.1; Sec 3.6; Sec 4 para 4. *Evidence:* tables/Table6_portability.md; tables/Table4_amendment_A3.md (E6). *Claimed status:* open.

## R15-10 (MODERATE)

> Prior genome-to-MIC studies' handling of censored values is summarised in one sentence; Batisti Biffignandi 2024 censoring/regression-vs-classification guidance and Pataki 2020 not discussed; add table of censoring encodings and EA definitions to justify comparators.

**Response:** Partly addressed. Sec 1 now describes Batisti Biffignandi et al. (2024) as a study that "compared encodings of MICs censored within varying ranges within one species". The collapse convention was also checked in controlled re-censoring (E1 included "≤ x as x/2"; results/A3_DECISION.md: equal bAcc, worse exact EA). Still open: no table of censored-value encodings and EA definitions in prior genome-to-MIC studies was added, and Pataki et al. (2020) is not discussed.

*Where:* Sec 1 para 3; Sec 2.12 (E1). *Evidence:* manuscript/references/references.md; results/A3_DECISION.md. *Claimed status:* open.

## R15-11 (MINOR)

> Data Availability, Generative AI statement, Author Contributions and Funding contain literal placeholders ([REPOSITORY URL], [Zenodo DOI], [AUTHORS: ...]); data deposition unverifiable.

**Response:** Not addressed; these must be completed by the human authors. The placeholders remain in manuscript/build/matter.json ("[REPOSITORY URL]", "[Zenodo DOI]", "[AUTHORS: insert exact model name and version]", the verification sentence, CRediT roles and funding).

*Where:* Data Availability; Generative AI statement; Author Contributions; Funding. *Evidence:* manuscript/build/matter.json. *Claimed status:* open.

## R15-12 (MINOR)

> Overlap of A1 fresh-task test isolates with main locked test (67% per PREREGISTRATION A2) is not quantified in the manuscript.

**Response:** Not addressed. Sec 2.11 still says only "The fresh tasks' locked-test isolates overlap those of the main tasks", without the 67% given in PREREGISTRATION.md amendment A2.

*Where:* Sec 2.11; Sec 3.7. *Evidence:* experiments/PREREGISTRATION.md (A2, Runs). *Claimed status:* open.
