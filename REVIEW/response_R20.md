# Response to Reviewer R20

Manuscript version answered: v3 (amendment A3 controlled experiments and re-scoring; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are copied from the current rendered manuscript, tables/ or results/ files. Tables and figures were renumbered in v3: comparators are now Table 5, portability Table 6 and Figure 6 (v2 Figure 5), hierarchical Table 7, A3 results Table 4, post hoc families Supplementary Table S6, and exploratory mechanism Supplementary Table S5 (v2 Table S7).

Correction affecting R20-6: scripts/a3_statistics.py (line ~87) reports the complement of the registered size share for the E2 size-matched control. The "74%" that v3 attributes to sample size is the share attributable to the censored labels at fixed size. Size explains about 26% (all − size-matched +0.055 of all − exact-only +0.209; results/a3/statistics_a3.json E2).

Claimed status (for the independent verifier; the authors do not close issues): fixed 7, limitation 4, open 11.

## R20-1 (MAJOR)

> Interval-likelihood MIC models (AFT, hierarchical AFT, linear interval) have exact-MIC EA no better than (or worse than) the majority/constant predictor (AFT 26/26 W/L, mean -0.048); unreported and undermines the MIC/portability premise; the 'metric artefact' explanation is untested

**Response:** Now reported (A3 E3) at abstract level. Abstract: "On exactly measured test MICs, no MIC model reliably beat predicting the training mode, and interval-likelihood models were worse than it on later submissions (−0.158)." Sec 3.3 gives the locked-test value (AFT −0.048, CI −0.231 to +0.194) and the external values for AFT and linear interval regression. The "metric artefact" explanation was replaced by the controlled re-censoring experiment (E1), which shows a real trade-off rather than an artefact (Sec 3.3 para 2). The premise was revised accordingly (Sec 4: "On exact MICs no model reliably beat the training mode, which limits what MIC-level predictions from these public data can be used for"; portability "of little practical value").

*Where:* Abstract; Sec 3.3; Sec 3.6; Sec 4 para 2 and 4; Sec 5; Table 4 (E3). *Evidence:* results/a3/statistics_a3.json (rescore E3_ea_exact); results/A3_DECISION.md (E3). *Claimed status:* fixed.

## R20-2 (MAJOR)

> Hierarchical-feature effect was motivated by test-set error analysis (A1 diagnosis ii), is post hoc on the same locked test, has cluster CIs including zero and failed the registered fresh-task confirmation, yet drives the abstract/conclusion recommendation

**Response:** The hierarchical representation was removed from the Abstract, Conclusion and recommendations. Sec 2.6 now says: "The hierarchical representation was designed after an error analysis of the first release run that used locked-test predictions, so it is test-informed". Sec 3.7: "The representation effect is a post hoc, test-informed observation on the main tasks and remains unconfirmed." Sec 4: "We therefore do not recommend them as a default on this evidence." The Sec 3.7 heading ("helped every learner") is still stronger than the intervals; see R20-5.

*Where:* Abstract; Sec 2.6; Sec 2.11; Sec 3.7; Sec 4 para 5; Sec 5. *Evidence:* tables/Table7_hierarchical.md; tables/TableS6_posthoc.md. *Claimed status:* fixed.

## R20-3 (MAJOR)

> RQ3 confounded: all classifiers are tuned on CLSI 2026 bAcc (incl. stale CLSI 2020/EUCAST models); the EUCAST-trained classifier beats the CLSI-trained one under CLSI 2026 (0.879 vs 0.856), so the RQ3 comparison mostly reflects how easy each label threshold makes the problem, not staleness

**Response:** A3 E6 re-tuned the stale CLSI 2020 and EUCAST 2026 classifiers on their own training edition (44 logged release accesses, Sec 2.11). Sec 3.6: "In the registered analysis these stale classifiers were tuned on CLSI 2026 balanced accuracy. When they were tuned on their own training edition instead (Table 4), the AFT model beat the CLSI 2020 classifier by +0.042 (CI +0.012 to +0.070) on the locked test, but this rests on 11 tasks in 4 species and was not confirmed on the external set …; the EUCAST comparisons were inconclusive at both thresholds." The Figure 6 legend notes the tuning criterion. The observation that the EUCAST-trained classifier is strong under CLSI 2026 (Table 6: 0.879) is consistent with the RQ3 conclusion ("not supported as a general claim"). The manuscript does not discuss label-threshold difficulty explicitly.

*Where:* Sec 2.11; Sec 3.6; Figure 6 legend; Table 4 (E6); Table 6. *Evidence:* results/a3/statistics_a3.json (rescore E6_RQ3_t05/tprev); results/A3_DECISION.md (E6). *Claimed status:* fixed.

## R20-4 (MAJOR)

> Rule and hierarchical features use AMRFinderPlus DB 2026-10-29 (post-dating external set) and a catalogue validated on NARMS phenotypes that form much of the locked test: label/temporal leakage favouring catalogue methods

**Response:** Stated as a limitation, not tested. Sec 4: "the catalogue version used for features and the rule post-dates it" and "The genotype is the AMRFinderPlus call, whose catalogue has been curated against surveillance phenotypes that overlap our test data, and all determinant-based methods inherit its gaps." No analysis with a catalogue version predating the external set was run.

*Where:* Sec 2.1; Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md; data/LEAKAGE_AUDIT.md. *Claimed status:* limitation.

## R20-5 (MAJOR)

> Inconsistent evidentiary standard: Holm p cited as evidence where species-cluster CIs include zero (EA gain, hierarchical gains) but the same pattern dismissed when it favours AFT (external exactified p=0.033); tasks non-independent; 7-cluster bootstrap unreliable

**Response:** One standard is now registered (A3) and stated in Sec 2.10: "A difference is called supported only when this interval excludes zero … The registered task-level Wilcoxon signed-rank tests … are reported as secondary". Sec 3.3 applies it to the interval-EA gain and to the external exactified comparison ("On the external set the differences were +0.007 and +0.018, with species-cluster intervals including zero"). Sec 4 acknowledges the small number of clusters: "The task-level inference rests on seven species, which is why most species-cluster intervals are wide." Not consistent everywhere: Sec 3.5 still reports the deposited-label classifier win by Holm p (+0.020, p = 0.023; CI −0.005 to +0.050), and the Sec 3.7 heading says hierarchical features "helped every learner" although the cluster intervals include zero. No alternative to the 7-cluster bootstrap (e.g. a wild-cluster or permutation method) was added.

*Where:* Sec 2.10; Sec 3.3; Sec 3.5; Sec 3.7; Sec 4. *Evidence:* tables/Table3_censoring.md; tables/Table5_comparators.md; tables/TableS6_posthoc.md. *Claimed status:* open.

## R20-6 (MODERATE)

> Drop-censored comparison is a straw-man confounded by sample size and MIC-range truncation; no size-matched or censored-only control

**Response:** The size-matched control was run (A3 E2, real censoring, 52 tasks), together with a size- and class-ratio-matched control and a controlled re-censoring version (E1-H2). The MIC-range truncation is addressed in Sec 3.2: "Discarding right-censored readings removes resistant isolates selectively, which a random subsample does not." However, v3 misreports the E2 decomposition. It says "size accounted for 74% (64%–86%) of the penalty" and "The answer is that censored records matter mostly by their number". By the registered definition, the share explained by size is (all − size-matched)/(all − exact-only) = 0.055/0.209, about 26%. The larger part (size-matched − exact-only +0.154, CI 0.106 to 0.199; results/a3/statistics_a3.json) is attributable to the censored records at fixed size. The error is in scripts/a3_statistics.py (line ~87). Open until the script and the dependent text (Abstract, Sec 1 contributions, 2.12, 3.2, 4 para 1, 5; Table 4; Figure 3B text) are corrected. No censored-only control was run.

*Where:* Abstract; Sec 2.12; Sec 3.2; Sec 4 para 1; Sec 5; Table 4 (E2); Figure 3B. *Evidence:* results/a3/statistics_a3.json (E2, E1); scripts/a3_statistics.py. *Claimed status:* open.

## R20-7 (MODERATE)

> 'Did not improve' inferred from non-significance; CI upper bound (+0.043) exceeds the effect the paper calls important; no equivalence (TOST) or power analysis

**Response:** An equivalence rule was registered (A3; Sec 2.10: "equivalent when the 90% interval lies within ±0.02 bAcc or ±0.05 EA; otherwise the comparison is inconclusive"). Sec 3.3 applies it: "Neither a difference nor equivalence within ±0.02 was shown (90% CI +0.001 to +0.039)". The Discussion says "a difference neither shown nor excluded". The Abstract ("An interval-censored likelihood did not change balanced accuracy on real data relative to collapsing censored values to exact numbers (+0.019, CI −0.002 to +0.043)") and the Conclusion ("did not change categorical accuracy on real data") still state a null that the equivalence test did not establish. No power analysis was added.

*Where:* Sec 2.10; Sec 3.3 para 1; Sec 4 para 1; Abstract; Sec 5. *Evidence:* tables/Table3_censoring.md; scripts/a3_statistics.py. *Claimed status:* open.

## R20-8 (MODERATE)

> Abstract 'No learner beat the corrected rule' contradicts Sec 3.5/Table S8 (hierarchical AFT +0.036, Holm p=0.018; hierarchical binary p=0.037 on external set)

**Response:** Changed but not resolved. The Abstract now says "A corrected AMRFinderPlus class rule matched every learner on balanced accuracy". Under the A3 primary inference the external hierarchical contrasts are inconclusive (Supplementary Table S6: hierarchical AFT +0.036, CI −0.012 to +0.064; hierarchical binary +0.019, CI −0.060 to +0.055), so they do not contradict the Abstract. However, "matched" implies equivalence, which was not shown. In addition, at a training-prevalence threshold the hierarchical binary classifier beat the rule on the locked test (+0.028, CI +0.006 to +0.056; Sec 3.5). The Abstract does not say that its statement holds only at the registered threshold of 0.5, although the Sec 3.5 heading does.

*Where:* Abstract; Sec 3.5; Sec 5; Supplementary Table S6. *Evidence:* tables/TableS6_posthoc.md; results/a3/statistics_a3.json (E4_bacc_tprev). *Claimed status:* open.

## R20-9 (MODERATE)

> Rule's VME advantage reported without its trade-offs: rule external pooled ME 0.231; in human isolates (where breakpoints apply) the rule beats all allele-level learners; no ECOFF sensitivity analysis for non-human isolates

**Response:** The VME advantage is no longer in the Abstract. Sec 3.5 reports the rule's major-error trade-off at 0.5 ("the rule had the lowest pooled very-major-error rate (0.036) and the highest major-error rate (0.064)") and shows that the VME difference is inconclusive at a prevalence threshold. The external pooled ME of 0.231 is in Table 2 but not in the text. The human-source subgroup is in Sec 3.8 ("median bAcc 0.853 for AFT and 0.890 for the rule, in 40 tasks"). No ECOFF sensitivity analysis was run. Sec 4 states this as a limitation: "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference".

*Where:* Sec 3.5 para 2; Sec 3.8 para 2; Sec 4 limitations; Table 2. *Evidence:* tables/Table2_methods.md; results/subgroup_human_v2.csv. *Claimed status:* limitation.

## R20-10 (MODERATE)

> Held-out-laboratory split is weaker than stated: FDA groups on both sides (unspecified FDA vs FDA-CVM), Salmonella locked test 40% not 'about a fifth', S. aureus locked test one submitter, external SNP-cluster overlap 15% unreported, 59% of S. aureus external isolates from training submitters

**Response:** Mostly disclosed. Sec 2.5 now reports the 21%–40% realised share (Salmonella 40%), "Submitter groups are not fully independent: several are partner laboratories of the same surveillance programmes", and the external SNP-cluster overlap ("external set 15%"). Sec 4: "the locked test of several species comes mainly from one submitter, so the locked test resembles internal validation more than its name suggests". E7 restricted the analysis to the 5 species with ≥2 substantial held-out submitters, and the conclusions did not change (Sec 3.8). Not stated: the FDA/FDA-CVM grouping, and the share of S. aureus external isolates from training submitters.

*Where:* Sec 2.5; Sec 3.8 para 3; Sec 4 limitations. *Evidence:* data/splits/isolate_splits.csv; results/a3/statistics_a3.json (rescore_subsets, E7). *Claimed status:* limitation.

## R20-11 (MODERATE)

> Preregistered decision rule says RQ2 supported (interval-aware EA) but title/abstract argue the opposite; the post hoc reinterpretation is not labelled as such

**Response:** Sec 3.3 now states the registered outcome and our reading of it separately: "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met; given the cluster interval that includes zero and the opposite result on exact MICs, we do not read it as support for the censored likelihood." The title and Abstract describe the trade-off (better categorical calls under heavy censoring, worse exact MICs) and do not contradict the formal outcome.

*Where:* Title; Abstract; Sec 3.3 para 4. *Evidence:* tables/Table3_censoring.md; experiments/PREREGISTRATION.md (Sec 10). *Claimed status:* fixed.

## R20-12 (MODERATE)

> Corrected analysis shaped by reviews that saw test results (2,628 accesses); rule correction flipped the AFT-vs-rule headline (rule mean 0.845 -> 0.889); v1-v2 sensitivity not shown for all headline claims

**Response:** Stated as a limitation. Sec 4: "Both test sets were evaluated before the corrected analysis; the corrections were registered before the re-run and defined by the protocol and clinical standards rather than by their effect on results, and they reduced rather than created the advantages of the censoring model (Supplementary Table S3), but the corrected analysis is not a fresh confirmation." Table S3 shows the rule row (v1 0.845, v2 0.889). Table S3 still has only five rows, so v1–v2 sensitivity is not shown for every headline claim (see R21-9).

*Where:* Sec 2.11; Sec 4 limitations; Supplementary Table S3. *Evidence:* tables/TableS3_v1_to_v2.md; results/test_access_log.csv. *Claimed status:* limitation.

## R20-13 (MODERATE)

> 'Fourteen independent review rounds' were AI-simulated internal reviews; methods wording is misleading

**Response:** Methods and AI statement corrected. Sec 2.11: "Fourteen rounds of simulated peer review, generated by large-language-model agents of the same AI system that assisted the analysis (see the Generative AI statement)". The Generative AI statement: "these were not independent human reviews". Still open: the Supplementary Methods reproduce Amendment A2 verbatim with "Fourteen independent review rounds" and no correcting note (manuscript/Supplementary_Material.docx). A footnote there is needed.

*Where:* Sec 2.11; Generative AI Statement; Supplementary Methods (A2). *Evidence:* manuscript/build/matter.json; manuscript/Supplementary_Material.docx; experiments/PREREGISTRATION.md. *Claimed status:* open.

## R20-14 (MAJOR)

> Not submission-ready: repository URL, DOI, author contributions, funding, AI model name and human verification statement are placeholders; no human accountability

**Response:** Not addressed. These require the human authors. manuscript/build/matter.json still contains "[REPOSITORY URL]", "[Zenodo DOI]", the CRediT and funding templates, "[AUTHORS: insert exact model name and version]" and "Until this sentence is completed by the authors, no human verification has taken place." The items are listed in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.

*Where:* Back matter. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open.

## R20-15 (MODERATE)

> 'AMRFinderPlus class rule' depends on an undocumented hand-curated DRUG_KEYS mapping (amended after test access); needs a supplementary table, renaming and an independent-mapping sensitivity analysis

**Response:** Only disclosure was added. Sec 2.7: "The rule is our own mapping of catalogue subclasses to drugs (drug keys in the code repository) … after review of the first analysis it no longer counts chromosomal determinants". Not done: a Supplementary table of the drug keys, renaming the method, and a sensitivity analysis with an independent mapping.

*Where:* Sec 2.7. *Evidence:* src/bpdrift/rules.py. *Claimed status:* open.

## R20-16 (MINOR)

> Central hypothesis framed against a non-peer-reviewed Zenodo deposit

**Response:** The Introduction now identifies the work as "A recent non-peer-reviewed deposit" and frames the gap independently of it: "What has not been tested is when the censored likelihood helps the quantities that matter in practice … across species and in laboratories not seen in training." The Discussion still refers to the deposit, as a contrast with its evaluation metric.

*Where:* Sec 1 para 3; Sec 4 para 2. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.

## R20-17 (MINOR)

> 'A failure no determinant-based method can avoid' overstated

**Response:** Not changed. Sec 3.8 still reads: "Of its very major errors, 47% were in isolates that carried no determinant the catalogue assigns to the drug, a failure no determinant-based method can avoid".

*Where:* Sec 3.8 para 1. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R20-18 (MINOR)

> Species bookkeeping inconsistent (Enterobacter/Shigella in methods, not in Table 1; 'eight species' means a different set)

**Response:** Sec 2.1 now says "eight taxonomic groups (E. coli/Shigella, … and Enterobacter) … Enterobacter contributed no task". The Abstract and Sec 2.5 say "53 tasks in 7 species", which matches the Table 1 rows with tasks.

*Where:* Abstract; Sec 2.1; Sec 2.5; Table 1. *Evidence:* tables/Table1_data.md. *Claimed status:* fixed.

## R20-19 (MINOR)

> Code bug: MultiClass.p_ns ignores the EUCAST R breakpoint (uses S), corrupting secondary EUCAST metrics for multiclass (mean bAcc 0.782 vs 0.847 CLSI)

**Response:** Not fixed. In src/bpdrift/models.py, MultiClass.predict defines `p_ns(bS, bR=None, standard="CLSI", …)` but computes only from `kS = round(math.log2(bS))`, so the EUCAST R breakpoint is still ignored. EUCAST secondary metrics for the multiclass model remain affected. They are not used in any v3 headline claim, but this has not been stated.

*Where:* not in manuscript. *Evidence:* src/bpdrift/models.py (MultiClass.predict). *Claimed status:* open.

## R20-20 (MINOR)

> Audit text 'reaching 42%' omits higher disagreement pairs (100%, 88%, 76%, 51%) excluded by the n>=200 display filter

**Response:** The "reaching" wording was removed. Sec 3.1 now gives examples "among pairs with enough records" and explains the extreme pairs: "for colistin and polymyxin B the current CLSI edition has no susceptible category, so every historical susceptible call disagrees". The Figure 2C legend states the threshold ("pairs with at least 200 comparable records").

*Where:* Sec 3.1 para 2; Figure 2C legend. *Evidence:* results/audit_rq1.json; manuscript/build/matter.json (captions). *Claimed status:* fixed.

## R20-21 (MINOR)

> Exploratory significant correlation for the hierarchical pair (rho=0.305, p=0.026) omitted from text

**Response:** Not fixed. Sec 3.3 reports only the allele-level pair ("ρ = 0.01, p = 0.95 … or of right-censored records (ρ = 0.22 …)"). The hierarchical-pair value (ρ = 0.305, p = 0.026) is only in Supplementary Table S5.

*Where:* Sec 3.3 para 1; Supplementary Table S5. *Evidence:* tables/TableS5_mechanism_exploratory.md. *Claimed status:* open.

## R20-22 (MINOR)

> Figure 5 retrained rows: 11-task subset not labelled; Holm p shown for rows the legend calls descriptive

**Response:** Not fixed in the renumbered Figure 6. The retrained rows (blue, "descriptive") still show Holm p-values (0.135, 0.810). The legend gives "11 for CLSI 2020 to 2026, 33 for CLSI and EUCAST 2026" but does not say that the "CLSI 2026: vs classifier retrained" row uses the 11-task subset.

*Where:* Figure 6 and legend. *Evidence:* figures/Figure6_portability.png; tables/Table6_portability.md. *Claimed status:* open.
