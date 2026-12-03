# Response to Reviewer R41 (data validity and generalisation)

Manuscript version answered: v7 after the cycle-4 fixes (manuscript/source/manuscript.md as of commit db2a72919, rendered with `make paper`; numbers quoted from manuscript/rendered/manuscript.md and results/a7/). The review was written against v7 before commits a17f8ae3b and db2a72919. Section numbers refer to the current manuscript.

Thank you for rebuilding the central contrasts from the stored predictions. Your relatedness interaction (R41-1) has been reproduced from the same files and is now reported in the Abstract and Results (results/a7/r45_descriptives.json, "rule"). Most of your other requests have not yet been carried out, and we mark them open.

Claimed status (for the independent verifier): fixed 1, limitation 0, open 10.

## R41-1 (MAJOR)

> AFT−rule bAcc is 0.041 lower on independent than on related locked-test isolates (CI −0.067 to −0.015, p 0.012, 5/5 genera negative); parity holds only on related isolates; non-USA −0.021; Abstract "no learner differs" overstated.

**Response:** Adopted in the Abstract, Results, Discussion and Conclusion.
- **Abstract:** "On independent locked-test isolates the AFT model fell below an AMRFinderPlus rule in all six genera (−0.046, CI −0.080 to −0.011; outside the correction family), but matched it on related isolates (+0.001)".
- **Section 3.5 heading:** "Learners matched the AMRFinderPlus rule on isolates related to training but fell below it on independent isolates".
- **Section 3.5 body:** reports the related-isolate estimate (+0.001, CI −0.035 to +0.037), the paired within-task interaction ("−0.041 (CI −0.067 to −0.015, p 0.012), negative in all 5 genera with both kinds of isolate"), the independent external value (−0.036) and the whole external set (−0.042, −0.128 to +0.044). It concludes "Parity with the rule therefore held only on isolates related to training".
- **Discussion and Conclusion:** the Discussion lists "learned models match catalogue rules only on isolates related to their training data" as a hypothesis for testing. The Conclusion says the AFT model "matched it only on related isolates".
- **Test-access log:** this re-scoring is logged as a test-set access (Section 2.11).

Not done:
- the binary-classifier-minus-rule interaction and the non-USA stratum;
- a laboratory-clustered interval for the interaction;
- including the contrast in family F;
- a clade-level holdout (see R41-8).

*Where:* Abstract; Section 3.5; Section 3.8; Section 4 paras 4, 7; Section 5. *Evidence:* results/a7/r45_descriptives.json (rule); results/a7/statistics_a7.json (V1); results/test_access_log.csv. *Commit:* db2a72919. *Claimed status:* fixed.

## R41-2 (MAJOR)

> The locked test is called "held-out submitters" but 71% of task records come from an institution in training, 83% share a BioProject, only 893 task isolates independent; Abstract and Figure 1 must re-describe it.

**Response:** Partly fixed.
- **Abstract:** "Testing used a split by submitter group, in which 66% of locked-test isolates came from institutions represented in training and 948 were independent of it".
- **Section 2.5:** "The locked test is therefore a split by submitter group within species, not a test on unseen laboratories; the independent subset is the part of it that tests transfer to new institutions and lineages".
- **Figure 1 legend:** now says that most locked-test isolates "came from institutions, BioProjects or SNP clusters also represented in training".

What remains:
- **Figure 1 graphic.** The graphic itself (figures/Figure1_overview.png) still labels the box "Locked test / held-out submitters".
- **Table 8.** Only the AFT-minus-rule contrast and the discard penalty are reported on the independent subset (Sections 3.5, 3.8). Table 8 does not report all F contrasts on that subset.
- **Overlap measures.** The manuscript gives isolate-level shares (66%, 64% same-species BioProject), not your record-level 71% or any-species 83%.

*Where:* Abstract; Section 2.5; Figure 1 legend and graphic; Section 4 (limitations). *Evidence:* results/a7/rescore_subsets.json. *Commit:* db2a72919. *Claimed status:* open.

## R41-3 (MAJOR)

> Genus-level inference weights single-lab genera equally; external tasks with 1–2 minority isolates scored (Salmonella ceftriaxone F3 = −0.486); external F1 and F3 shift substantially under a minimum-count rule.

**Response:** Only partly disclosed.
- **Discussion:** names the single-submitter cells ("its Campylobacter and Salmonella parts each come from a single submitter (1 and 1), as does the locked test of S. aureus").
- **Section 2.10:** says that genus means share laboratories and that intervals are probably too narrow.

Not done:
- a minimum minority-count rule and a sensitivity analysis to it;
- disclosure of the tasks with 1–2 minority isolates;
- contrasts that exclude single-laboratory cells;
- a laboratory-weighted estimate;
- a statement that the external set has fewer than six effective units.

*Where:* Section 2.10; Section 4 (limitations). *Claimed status:* open.

## R41-4 (MAJOR)

> Method, standard, host and country are confounded with all splits (locked 3.7% automated vs 34% train; Phoenix 34,110 train vs 1 locked record; human 28/11/83%); only the external contrast reported; missing platform counted as non-automated; MicroScan classified inconsistently.

**Response:** Not addressed.
- **What the manuscript reports:** overall platform shares (Section 2.2) and the external-versus-training contrast only ("66% … EUCAST … and 53% on automated systems, against 7% and 34% in training"; Discussion).
- **Missing from the manuscript:** the locked-test method mix, the Phoenix imbalance, and the host composition by split.
- **Code:** the inconsistent MicroScan classification between scripts/a7_method_mix.py and the bmd_only subset of scripts/a7_rescore.py is unchanged, and missing platform is still counted as non-automated.
- **Analysis:** no contrasts are reported within platform or standard strata.

*Where:* Section 2.2; Section 4 (limitations). *Evidence:* results/a7/method_mix.json. *Claimed status:* open.

## R41-5 (MODERATE)

> The discard penalty on exactly measured test MICs is +0.068 (CI −0.003 to +0.139) vs +0.182 on censored test records; the 0.17 magnitude depends on the test panels' off-scale share and is not transportable.

**Response:** Not addressed. F1 is not stratified by whether the test reading is censored. The Abstract, Section 3.2 and the Discussion still give 0.170 without this qualification. The Discussion's own description of the penalty (a loss of susceptible "≤ x" readings and of category balance) is consistent with your explanation, but the dependence on panel range is not stated.

*Where:* Abstract; Section 3.2; Section 4 para 1; Section 5. *Claimed status:* open.

## R41-6 (MODERATE)

> Salmonella gentamicin and cefoxitin tasks are labelled with Enterobacterales breakpoints although CLSI M100 says aminoglycosides and cephamycins must not be reported susceptible for Salmonella; human clinical breakpoints applied to 72% of training and 89% of locked non-human isolates without ECOFF sensitivity.

**Response:** Only the general point is disclosed.
- **Disclosed:** Section 2.4 and the Discussion state that human clinical breakpoints were applied to animal, food and environmental isolates, for which ECOFFs are often appropriate.
- **Not disclosed or changed:** the two Salmonella tasks are not flagged, dropped or re-scored, and the M100 restriction is not mentioned.
- **Not done:** no ECOFF-based re-scoring, and no human-only contrasts per test set.

Because a clinically invalid label enters the primary metric without disclosure, this item is open.

*Where:* Section 2.4; Section 4 (limitations); Table 1. *Claimed status:* open.

## R41-7 (MODERATE)

> 23/53 tasks have one submitter >50% of training (Acinetobacter 88–91% WRAIR-MRSN); grouped CV degenerate; E. coli cefotaxime 93% NS from a selective veterinary collection; training prevalence used for thresholds is a sampling artefact.

**Response:** Not addressed.
- **Partly described:** Section 3.8 describes the E. coli cefotaxime task (93% non-susceptible in training against 74% in the locked test and 15% in the external set), and Section 4 notes that a few surveillance programmes dominate.
- **Not reported:** the top-submitter share and the effective number of groups per task.
- **Not done:** cross-validation controls on tasks where no submitter dominates, and flagging of phenotype-selected collections.
- **Not stated:** the training-prevalence threshold is still not qualified as a property of how isolates were deposited.

*Where:* Section 2.5; Section 2.8; Section 3.8; Section 4. *Claimed status:* open.

## R41-8 (MODERATE)

> Lineage control only at PDS SNP-cluster/twin level (31% of locked records lack a cluster and count as independent); no ST/clonal-complex holdout.

**Response:** Not addressed.
- **Not done:** no MLST or clonal-complex stratification or holdout.
- **Not disclosed:** the manuscript does not say that isolates without a PDS cluster are counted as not sharing one, and it does not name lineage control above the SNP-cluster level as a limitation.
- **What is there:** Section 3.4 reports that the one-isolate-per-SNP-cluster refit changed shift magnitudes by 1.4 dilutions, and Section 3.8 notes that some SHAP mass falls on lineage markers.

*Where:* Section 2.5; Sections 3.4, 3.8; Section 4. *Claimed status:* open.

## R41-9 (MINOR)

> No per-task × edition breakpoint table; lookup sorts site preference before taxonomic rank; AMR-package values not cross-checked.

**Response:** Not addressed. There is no supplementary breakpoint table. src/bpdrift/breakpoints.py is unchanged, although the reviewer verified that no current task is affected. The values have not been cross-checked against M100 or the EUCAST tables (this is also item B in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md).

*Where:* Section 2.4; Supplementary Material. *Claimed status:* open.

## R41-10 (MINOR)

> The human-host subgroup pools the locked and external sets (3,451 isolates) with opposite method mixes; the overall external AFT−rule (−0.042) is not reported.

**Response:** Half fixed.
- **Fixed:** the overall external AFT-minus-rule is now in Section 3.5 ("on the whole external set −0.042 (−0.128 to +0.044)").
- **Not fixed:** the human-host subgroup in Section 3.8 is still pooled across both test sets ("3,451 test isolates, 41 tasks").

*Where:* Section 3.5; Section 3.8. *Commit:* db2a72919 (external value). *Claimed status:* open.

## R41-11 (MINOR)

> Per-task S/NS/indeterminate counts per split absent; minority counts of 1–7 undisclosed.

**Response:** Not addressed. Table 1 is per species. Table S2 gives n_test_AFT and bAcc confidence bounds but no S/NS/indeterminate counts per task and split.

*Where:* Table 1; Supplementary Table S2. *Claimed status:* open.
