# Response to Reviewer R21

Manuscript version answered: v3 (amendment A3 controlled experiments and re-scoring; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are copied from the current rendered manuscript, tables/ or results/ files. Tables and figures were renumbered in v3: comparators are now Table 5, portability Table 6, hierarchical Table 7, A3 results Table 4, post hoc families Supplementary Table S6, exploratory mechanism Supplementary Table S5, and the breakpoint-distance error analysis is now Sec 3.8 (v2 Sec 3.7).

Note on a related error (no R21 issue depends on it directly): scripts/a3_statistics.py (line ~87) reports the complement of the registered size share for the A3 E2 control. v3's statement that "sample size explained 74%" of the discard penalty is inverted; size explains about 26% (results/a3/statistics_a3.json E2). This is being corrected separately (see responses to R18-3, R19-1 and R20-6).

Claimed status (for the independent verifier; the authors do not close issues): fixed 6, limitation 1, open 13.

## R21-1 (MAJOR)

> Hierarchical representation (main positive result) was motivated by a locked-test error/vocabulary-gap analysis (A1 diagnosis, no committed script, not logged); main text says 'chosen on training-set CV'; headline feature claim rests on post hoc test of a test-informed design

**Response:** The main text now discloses the test-informed origin, and the representation is no longer a headline claim. Sec 2.6: "The hierarchical representation was designed after an error analysis of the first release run that used locked-test predictions, so it is test-informed (Section 2.11)." Sec 2.11: "chosen on training-set cross-validation after an error analysis of the first run's test-set predictions". Sec 3.7: "The representation effect is a post hoc, test-informed observation on the main tasks and remains unconfirmed." The Abstract and Conclusion no longer mention hierarchical features, and Sec 4 does not recommend them. Not done: we did not add or cite a committed script for the A1 diagnosis itself, and the diagnosis is not an entry in the access log.

*Where:* Abstract; Sec 2.6; Sec 2.11; Sec 3.7; Sec 4 para 5; Sec 5. *Evidence:* experiments/PREREGISTRATION.md (A1 diagnosis); manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## R21-2 (MAJOR)

> Untouched one-shot A1 confirmation (A1-H1 +0.031 Holm 0.055; H2 vs reg_exact_hier Holm 0.005) unreported; paper reports second evaluation of same fresh tasks (A2 code, merged Holm family) as 'the registered confirmation'

**Response:** Reported. Sec 3.7: "The registered confirmation of amendment A1 on fresh tasks failed. Its first, untouched evaluation, before the A2 corrections, gave a difference between hierarchical and allele-level AFT of +0.031 (Holm p = 0.055), +0.051 against hierarchical censored-as-exact regression (Holm p = 0.005) and −0.004 against the hierarchical binary classifier (Holm p = 0.22). In the corrected analysis …". The corrected evaluation is described as such, not as the registered confirmation.

*Where:* Sec 3.7 para 2; Sec 4 para 5. *Evidence:* results/statistics_A1.json; tables/Table7_hierarchical.md. *Claimed status:* fixed.

## R21-3 (MAJOR)

> Post-result deviations D5-D10 (learning curve withheld, SHAP comparison dropped, post hoc PH1/PH2, linezolid exclusion, RQ1 CI by records, rank-biserial dropped) absent from Supplementary Material despite claim it contains all deviations

**Response:** The Supplementary Methods now reproduce deviations D5–D11 and amendment A3 (manuscript/Supplementary_Material.docx, "Supplementary Methods: registered protocol, deviations and amendments"). Sec 2.11 says: "the protocol, all amendments and all deviations (D1–D11) are reproduced in the Supplementary Methods". The main text also refers to D5, D6, D8, D9 and D11 where they apply.

*Where:* Sec 2.11; Supplementary Methods; Supplementary Material statement. *Evidence:* manuscript/Supplementary_Material.docx; experiments/PREREGISTRATION.md. *Claimed status:* fixed.

## R21-4 (MODERATE)

> Registered effect size (median diff, task-bootstrap CI, rank-biserial; median-based NI bound) switched in A2 after v1 results to mean with species-cluster CI; abstract headlines larger means (+0.019 vs median +0.002) without disclosure

**Response:** Not adequately disclosed. Sec 2.10 says that the primary inference was "fixed by amendment A3" as the mean paired difference with a species-cluster CI. It does not say that the protocol registered the median difference with a task-bootstrap CI and a median-based non-inferiority bound, or that A2 changed this after the v1 results. D10 covers only the rank-biserial. Tables 3, 5 and 7 give both mean and median (e.g. RQ2 +0.019 mean, +0.002 median), but the Abstract reports only the mean. A sentence in Sec 2.10 and a deviation entry are needed, together with the registered median and the median-based NI result.

*Where:* Abstract; Sec 2.10; Tables 3, 5–7. *Evidence:* experiments/PREREGISTRATION.md (Sec 9, D10, A2, A3); tables/Table3_censoring.md. *Claimed status:* open.

## R21-5 (MAJOR)

> 'Fourteen independent review rounds' that triggered A2 corrections were AI-simulated reviews run by the same agent system with access to test results; described as independent; no list of flagged-vs-acted errors to exclude selective correction

**Response:** The description is corrected in the main text. Sec 2.11: "Fourteen rounds of simulated peer review, generated by large-language-model agents of the same AI system that assisted the analysis (see the Generative AI statement), then found errors that affected these analyses: …". The Generative AI statement: "these were not independent human reviews". Still open: (i) the Supplementary Methods reproduce A2 with "Fourteen independent review rounds" and no note; (ii) no list of all errors flagged by those rounds versus those acted on is provided, so selective correction cannot be ruled out by the reader.

*Where:* Sec 1; Sec 2.11; Generative AI Statement; Supplementary Methods (A2). *Evidence:* manuscript/build/matter.json; manuscript/Supplementary_Material.docx; REVIEW/issues_R00.csv–issues_R13.csv. *Claimed status:* open.

## R21-6 (MODERATE)

> 'Preregistered' rests on agent-authored commits in a private repo with author-set timestamps, no immutable tag or external registry; registration 84 s before first test access; no human approval recorded

**Response:** The term changed from "preregistered" to "protocol-registered" (Abstract, Sec 1, Sec 5), and Sec 2.11 says that "The protocol was registered in the repository before the first release run". v3 does not state that there was no external registry or immutable tag, that the protocol was committed 84 s before the first test access, or that no human approved it. These need a sentence in Sec 2.11 or Sec 4. An external archive (e.g. a Zenodo snapshot) is a human-author item.

*Where:* Abstract; Sec 1; Sec 2.11; Sec 5. *Evidence:* experiments/PREREGISTRATION.md; results/test_access_log.csv. *Claimed status:* open.

## R21-7 (MAJOR)

> Generative-AI statement and back matter not compliant with Frontiers policy: model/version/date/verification placeholders; CRediT template credits humans with conceptualization/analysis/writing contradicting AI statement; AI authorship of protocol, amendments and post hoc choices not stated; data URL/DOI placeholders

**Response:** Not addressed. The Generative AI statement still contains "[AUTHORS: insert exact model name and version]", "[date]" and the unfilled verification sentence. The CRediT field is still the example template. The URL and DOI are placeholders (manuscript/build/matter.json). The statement says that the agent "selected the journal and topic … wrote and ran the code … and drafted the text", but it does not explicitly say that the agent wrote the protocol, the amendments and the post hoc choices. These are human-author items (manuscript/AUTHOR_VERIFICATION_CHECKLIST.md).

*Where:* Back matter (Generative AI Statement, Author Contributions, Data Availability, Funding). *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open.

## R21-8 (MODERATE)

> Registered RQ5/learning curve silently dropped: 212 test accesses spent, v1 results exist (AFT minus classifier +0.045 at 25% vs +0.018 at 100%), comparator set deviated; RQ5 never named

**Response:** The drop is no longer silent. Sec 2.11 reports the 212 accesses ("212 for the registered learning curve") and the comparator deviation: "The registered learning curve was run in the first analysis with censored-as-exact regression and the CLSI 2026 classifier as comparators instead of the registered two strongest comparators, with the hierarchical AFT added after amendment A1; it was not repeated after the corrections and is not reported (Deviation D5), and its output remains in the repository." Not done: the v1 learning-curve values are not reported, and the analysis is not named as RQ5.

*Where:* Sec 2.11; Supplementary Methods (D5). *Evidence:* results/learning_curve.csv; results/test_access_log.csv. *Claimed status:* fixed.

## R21-9 (MODERATE)

> A1 promise 'All v1 results will be reported unchanged' not honoured; Table S3 has 5 rows, omits v1 RQ3, EA, decision-rule outcomes and A1 results

**Response:** Not fixed. Supplementary Table S3 still has the same five rows (RQ2 bAcc ×3, RQ4 ×2). The untouched A1 results are now in Sec 3.7 (see R21-2), but v1 RQ3, EA and decision-rule outcomes are not reported. Sec 2.11 says only that "Superseded results are kept in the repository, and Supplementary Table S3 compares the main first-run and corrected estimates", which does not meet the A1 commitment.

*Where:* Sec 2.11; Supplementary Table S3. *Evidence:* tables/TableS3_v1_to_v2.md; results/statistics.json; experiments/PREREGISTRATION.md (A1). *Claimed status:* open.

## R21-10 (MODERATE)

> Possible label leakage via AMRFinderPlus curation/validation on phenotyped surveillance isolates likely in the locked test (rule and hierarchical subclass features); genotyping DB/software versions (2025-12 to 2026-08; 4.2.5/4.2.7) not in Methods

**Response:** The leakage route is stated as a limitation. Sec 4: "The genotype is the AMRFinderPlus call, whose catalogue has been curated against surveillance phenotypes that overlap our test data, and all determinant-based methods inherit its gaps." It was not tested. The E7 twin removal (Sec 3.8) addresses a different leakage route. Sec 2.1 still names only the catalogue version used for annotations (2026-10-29.1) and does not give the range of AMRFinderPlus database and software versions in the Pathogen Detection genotypes.

*Where:* Sec 2.1; Sec 4 limitations. *Evidence:* data/LEAKAGE_AUDIT.md; data/derived/pd_genotypes.csv.gz. *Claimed status:* limitation.

## R21-11 (MODERATE)

> Post hoc VME claim in abstract unlabelled (hierarchical learners' VME excess n.s. on locked test, Holm 0.17); Discussion wrongly implies AFT representation effect on main tasks is not post hoc

**Response:** The Abstract no longer contains a VME claim. Sec 3.5 labels the remaining VME comparison: "in a post hoc comparison its per-task VME exceeded the rule's by 0.052 (Holm p = 0.002; Supplementary Table S6)". The Discussion now says of hierarchical features that "they were designed after inspecting test-set errors", and Sec 3.7 calls the main-task representation effect "a post hoc, test-informed observation".

*Where:* Abstract; Sec 3.5 para 2; Sec 3.7; Sec 4 para 5. *Evidence:* tables/TableS6_posthoc.md. *Claimed status:* fixed.

## R21-12 (MODERATE)

> No LICENSE for code/derived data; GPL-2 AMR-package and CLSI breakpoint terms unaddressed; NCBI reuse assertion uncited; repository URL/DOI placeholders

**Response:** Not addressed. The repository root has no LICENSE file. The Data Availability statement does not address the AMR package (GPL-2) or breakpoint terms, and the URL and DOI are placeholders. These are listed for the human authors in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md (Sec D).

*Where:* Data Availability; repository root. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md; data/DATASETS.md. *Claimed status:* open.

## R21-13 (MINOR)

> Exploratory censoring-gain analysis text reports only n.s. allele-level pair; hierarchical pair right-censoring rho 0.305 p 0.026 (Table S7) omitted

**Response:** Not fixed. Sec 3.3 reports only the allele-level pair (ρ = 0.01 and 0.22). The hierarchical-pair right-censoring correlation (ρ = 0.305, p = 0.026) is only in Supplementary Table S5 (formerly S7).

*Where:* Sec 3.3 para 1; Supplementary Table S5; Supplementary Figure S1. *Evidence:* tables/TableS5_mechanism_exploratory.md. *Claimed status:* open.

## R21-14 (MINOR)

> '67% within one dilution of breakpoint' computed for steps 0 and +1 only (asymmetric), not +-1

**Response:** Not fixed. scripts/extra_analyses.py still computes `X.dist.between(0, 1)`, and Sec 3.8 still says "67% occurred within one dilution of the susceptible breakpoint".

*Where:* Sec 3.8 para 1. *Evidence:* scripts/extra_analyses.py (part_errors). *Claimed status:* open.

## R21-15 (MINOR)

> Breakpoint-drift text 'reaching 42%' omits higher pairs (C. coli-ciprofloxacin 51.5% n=1426; polymyxin/colistin pairs <200 records); threshold only in figure legend

**Response:** Partly fixed. "Reaching" was removed. Sec 3.1 now gives "for example 42% for K. pneumoniae and polymyxin B … among pairs with enough records" and explains the polymyxin/colistin pairs. The record threshold (200) is still stated only in the Figure 2C legend ("among pairs with enough records" in the text), and C. coli–ciprofloxacin is not mentioned.

*Where:* Sec 3.1 para 2; Figure 2C legend. *Evidence:* results/audit_rq1.json. *Claimed status:* open.

## R21-16 (MINOR)

> Registered Brier score never reported or declared omitted; registered genes-only ablation significant (+0.045, Holm 0.017) but not discussed

**Response:** Not fixed. The Brier score is neither reported nor declared as a deviation. The genes-only ablation is in Table 5 (+0.045, CI +0.014 to +0.128, Holm p = 0.017; external +0.028, CI −0.005 to +0.117) but is not mentioned in the text.

*Where:* Sec 2.9; Sec 3; Table 5. *Evidence:* tables/Table5_comparators.md; experiments/PREREGISTRATION.md (secondary metrics). *Claimed status:* open.

## R21-17 (MINOR)

> Abstract claims non-inferiority to retrained classifiers 'for each edition'; only registered NI test is vs CLSI 2026 classifier on 53 tasks; RQ3ref comparisons are descriptive

**Response:** The claim was removed. The Abstract now says only that "re-reading MIC predictions under new breakpoints did not outperform keeping classifiers per edition". Non-inferiority is stated only for the registered test against the CLSI 2026 classifier (Sec 3.5). Retrained-classifier comparisons are called descriptive (Figure 6 legend).

*Where:* Abstract; Sec 3.5; Sec 3.6; Figure 6. *Evidence:* tables/Table6_portability.md. *Claimed status:* fixed.

## R21-18 (MINOR)

> Access accounting: 657 v1 accesses include 4 duplicates; A2 outputs span seven commits not six; v1 logging logic changed mid-run; statistics_A1.py and statistics_v2.py committed after first release accesses; D5-D8 dates differ from commit times

**Response:** Not addressed in the manuscript. Sec 2.11 itemises the 2,675 accesses but gives "657 in the first release run" without saying that four units were logged twice. That fact is only in D1 (Supplementary Methods). The change in logging logic, the commit timing of the statistics scripts and the D5–D8 dating are not discussed. We have not re-checked the commit history for this response.

*Where:* Sec 2.11; Supplementary Methods (D1, D5–D8). *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md. *Claimed status:* open.

## R21-19 (MINOR)

> Citations: 19/19 spot-checked DOIs plus Zenodo resolve; Tamma 2022 year/volume mismatch; Holt 2026 lacks volume; Shuaibu deposit's leave-one-study-out design not described, novelty sentence overstated; verification covers metadata only

**Response:** Mostly not fixed. The reference list still gives "Tamma … (2022) … Clinical Infectious Diseases 77, 1585-1590" and Holt et al. (2026) without volume. The Shuaibu description in Sec 1 was expanded ("compares bound substitution, discarding, dichotomising and an interval-censored gradient-boosted … (AFT) learner on K. pneumoniae genomes, scoring models by held-out interval-censored log-likelihood"), but its leave-one-study-out design is still not described. Reference verification still covers metadata only.

*Where:* References; Sec 1 para 3; Sec 4 para 2. *Evidence:* manuscript/references/references.md; manuscript/references/verification.csv. *Claimed status:* open.

## R21-20 (MINOR)

> External BioProject overlap 1.8% depends on source (PD bioproject on v1 split); frozen v2 data give 1.95%

**Response:** Not fixed. Sec 2.5 and Sec 4 still give "1.8%". The value has not been recomputed from the frozen v2 data, and the source is not stated.

*Where:* Sec 2.5; Sec 4. *Evidence:* data/splits/isolate_splits.csv. *Claimed status:* open.
