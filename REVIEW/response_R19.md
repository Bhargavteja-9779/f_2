# Response to Reviewer R19

Manuscript version answered: v3 (amendment A3 controlled experiments and re-scoring; rendered text manuscript/rendered/manuscript.md). The review was written against v2. Numbers below are copied from the current rendered manuscript, tables/ or results/ files. Tables and figures were renumbered in v3: comparators are now Table 5, portability Table 6, hierarchical Table 7, A3 results Table 4, and post hoc families Supplementary Table S6. The former Figure 5 (portability) is now Figure 6.

Correction affecting R19-1: scripts/a3_statistics.py (line ~87) reports the complement of the registered size share for the E2 size-matched control. The "74%" that v3 attributes to sample size is the share attributable to the censored labels at fixed size. Size explains about 26% (all − size-matched +0.055 of all − exact-only +0.209; results/a3/statistics_a3.json E2). Claims that rest on this figure are marked open.

Claimed status (for the independent verifier; the authors do not close issues): fixed 7, limitation 8, open 6.

## R19-1 (MAJOR)

> Headline 0.187 effect comes from a straw-man drop-censored ablation that selects on outcome; other findings null or confirm practice; low significance

**Response:** Partly addressed. The title no longer rests on the drop-censored result ("Censored MICs inform susceptibility calls and determinant effects but not exact-MIC prediction from public genomes"). v3 adds two results that do not depend on the drop arm: the controlled re-censoring trade-off (Sec 3.3) and the attenuation of determinant MIC shifts (Sec 3.4: "mean difference −2.78 log2 dilutions (CI −4.52 to −2.13 …)"). Sec 3.2 acknowledges the prior work: "That excluding censored MICs biases MIC analyses is not new (Hammel et al., 2003)". The size-matched control (E2) that is meant to separate the straw-man effect from information is misinterpreted in v3. The Abstract states "sample size explained 74% of this loss and the censored labels themselves 0.055". The registered share explained by size is (all − size-matched)/(all − exact-only), about 26%. The size-matched-versus-exact-only gap (+0.154, CI 0.106 to 0.199) is the information carried by censored records at fixed size (scripts/a3_statistics.py line ~87 computes the complement). Open until the Abstract, Sec 2.12, 3.2, 4 and 5 and Table 4 are corrected.

*Where:* Title; Abstract; Sec 3.2; Sec 3.4; Sec 4 para 1; Sec 5. *Evidence:* results/a3/statistics_a3.json (E2, E9); scripts/a3_statistics.py. *Claimed status:* open.

## R19-2 (MAJOR)

> MIC models no better than constant on exact MICs (AFT exact EA 0.602 vs majority 0.650; beats it in 26/52 tasks, hier AFT 20/52); all far below 90% EA; undermines MIC portability claims

**Response:** Reported, and the conclusions were changed to match. Sec 3.3: "predicting each task's training-set modal dilution reached exact EA that the interval-likelihood models did not reliably beat on the locked test (AFT −0.048, CI −0.231 to +0.194) and fell short of on the external set (AFT −0.158, CI −0.328 to −0.020; linear interval regression −0.165) … Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model." The Abstract and Conclusion repeat this ("on exact test MICs no MIC model reliably beat a constant predictor"). The portability claims were reduced (Sec 4: "Breakpoint portability, the original motivation for predicting MICs, was of little practical value on these data"). The per-task win counts match results/a3/statistics_a3.json (aft_xgb 26/26, aft_hier 20/32).

*Where:* Abstract; Sec 3.3 para 4; Sec 3.6; Sec 4 para 2–3; Sec 5; Table 4 (E3). *Evidence:* results/a3/statistics_a3.json (rescore E3_ea_exact); results/A3_DECISION.md (E3). *Claimed status:* fixed.

## R19-3 (MAJOR)

> EA-definition claim rests on untested mechanism; exact-only EA selects on outcome (median 21.5% of records), interval EA lenient; ISO 20776-2/CLSI M52 off-scale conventions not cited; need re-censoring/simulation study

**Response:** The requested re-censoring study was run (A3 E1, 32 tasks, training-set CV) and is reported in Sec 3.3 and Figure 3A: "exact EA was lower with the interval likelihood in eight of nine scenarios (from −0.021 at 10% left censoring to −0.126 at 40%)". The remaining mechanistic explanation is labelled as untested: "A plausible reading, which the experiment does not test directly, is …". Sec 2.9 states the selection: "because exact records are a selected subset (in the median task 22% of records), it describes MIC prediction where the panel resolved the MIC, not for all isolates". The leniency of interval EA is described in Sec 2.9 and Sec 4. The on-/off-scale conventions are cited through Humphries et al. (2018). ISO 20776-2 and CLSI M52 themselves are still not cited (see R19-18).

*Where:* Sec 2.9; Sec 3.3 para 2; Sec 4 para 2; Figure 3A; Table 4 (E1). *Evidence:* results/a3/statistics_a3.json (E1); results/A3_DECISION.md (E1). *Claimed status:* fixed.

## R19-4 (MAJOR)

> Wilcoxon over 53 dependent tasks (35 from E. coli/K. pneumoniae) anti-conservative; species-cluster CIs include zero for interval-EA gain, exact-EA loss and all hierarchical gains; abstract leads with p-values

**Response:** The species-cluster bootstrap is now the primary inference (Sec 2.10: "the primary inference, fixed by amendment A3, is the mean paired difference with a 95% confidence interval from a two-stage bootstrap … The registered task-level Wilcoxon signed-rank tests … are reported as secondary; they treat tasks as independent and are therefore anti-conservative."). The Abstract contains no p-values. Sec 3.3 and 3.7 point out the intervals that include zero. Not consistent yet: Sec 3.5 still calls the AFT model "better than … the classifier trained on deposited labels (+0.020, Holm p = 0.023)" with a species-cluster CI of −0.005 to +0.050 (Table 5), and the Sec 3.7 heading says hierarchical features "helped every learner" although all four locked-test intervals include zero (Supplementary Table S6). Sec 4 notes that "The task-level inference rests on seven species, which is why most species-cluster intervals are wide."

*Where:* Abstract; Sec 2.10; Sec 3.3; Sec 3.5; Sec 3.7; Sec 4. *Evidence:* tables/Table5_comparators.md; tables/TableS6_posthoc.md. *Claimed status:* open.

## R19-5 (MAJOR)

> 2,628 test-set accesses, corrections after exposure, test-informed A1 representation, failed confirmation; 'preregistered' label in abstract/conclusion misleading; registered decision rule declared RQ2 supported via interval EA contrary to headline

**Response:** The wording and disclosure changed. The Abstract: "The analysis is a protocol-registered but corrected re-analysis: both test sets had been evaluated before errors were fixed." Sec 2.11 itemises all 2,675 logged accesses (including the A3 additions) and states that the hierarchical representation is test-informed. Sec 3.7 reports the failed confirmation in both its untouched and corrected forms. Sec 3.3 reports that the registered decision rule was formally met and explains why we do not read it as support. A fresh, untouched confirmation was not possible with these data, and Sec 4 states this as a limitation: "Both test sets were evaluated before the corrected analysis; … the corrected analysis is not a fresh confirmation."

*Where:* Abstract; Sec 2.6; Sec 2.11; Sec 3.3; Sec 3.7; Sec 4 limitations; Sec 5. *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md (A1–A3). *Claimed status:* limitation.

## R19-6 (MAJOR)

> Locked test near-internal (64% BioProject, 52% SNP-cluster overlap; Salmonella locked = 40% not a fifth); external set thin (Salmonella 37, C. coli 26 isolates; 10/50 tasks n<50); no lineage-held-out training; SHAP suggests lineage signal

**Response:** Quantified and stated as a limitation, plus two sensitivity analyses. Sec 2.5 now states the realised shares ("the realised share ranged from 21% to 40% (Salmonella)") and the overlaps ("64% … BioProject … (external set 1.8%), and 52% share a SNP cluster with training isolates (external set 15%)"). E7 (Sec 3.8) removed genotype–antibiogram twins (13% of the locked test) and restricted to the 5 species with ≥2 substantial held-out submitters; neither changed the conclusions. Sec 3.8 discusses the lineage signal in SHAP ("the remainder fell on other determinants, such as markers of co-resistance or lineage"). No lineage-held-out training split was added. Sec 4: "the locked test resembles internal validation more than its name suggests". The external per-species sizes are in Table 1, but the thinness of the external set is not discussed explicitly.

*Where:* Sec 2.5; Table 1; Sec 3.8 para 3–4; Sec 4 limitations. *Evidence:* results/a3/statistics_a3.json (rescore E7, rescore_subsets); tables/Table1_data.md. *Claimed status:* limitation.

## R19-7 (MAJOR)

> Rule-vs-learner VME contrast is an operating-point artefact (fixed 0.5 threshold); hierarchical learners PH2 Holm 0.167; acceptance-limit failure (5-8/53 tasks) buried

**Response:** The Abstract no longer makes a VME claim. Sec 3.5 presents the VME contrast as dependent on the operating point and reports that it disappears at a training-prevalence threshold: "the per-task VME differences between learners and the rule were all inconclusive (AFT +0.035, CI −0.014 to +0.064)". The hierarchical PH2 VME family is in Supplementary Table S6 (Holm 0.167 for each). The acceptance-limit result is in Sec 3.5 ("Only 5 of 53 tasks … with the AFT model, and 8 with the rule") and in the Discussion ("None of the methods met the acceptance limits … in more than a handful of tasks"), with Figure 7B.

*Where:* Abstract; Sec 3.5 para 2; Sec 4 para 4; Figure 7B; Supplementary Table S6. *Evidence:* results/a3/statistics_a3.json (E4_vme_std_tprev); tables/TableS6_posthoc.md. *Claimed status:* fixed.

## R19-8 (MAJOR)

> Not genome-based: catalogue calls only; 'AMRFinderPlus class rule' is authors' hand-built DRUG_KEYS mapping revised after test exposure, includes non-causal marR_S3N, weak amox-clav keys, specificity down to 0.18; catalogue-phenotype circularity

**Response:** Partly addressed in the text. Sec 2.7 now says: "The rule is our own mapping of catalogue subclasses to drugs (drug keys in the code repository): it calls an isolate non-susceptible when any determinant whose subclass covers the drug is present, including point mutations of uncertain effect such as marR S3N, and after review of the first analysis it no longer counts chromosomal determinants". Sec 4 states the circularity: "The genotype is the AMRFinderPlus call, whose catalogue has been curated against surveillance phenotypes that overlap our test data, and all determinant-based methods inherit its gaps." Not changed: the name "AMRFinderPlus class rule"; the title still says "from public genomes", although the inputs are catalogue calls; the drug keys are not tabulated in the Supplement; and the rule's low per-task specificity and the weak amoxicillin–clavulanate keys are not reported.

*Where:* Sec 2.7; Sec 4 limitations. *Evidence:* src/bpdrift/rules.py; manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R19-9 (MODERATE)

> 78% USA and 68% from six US federal submitters; human-source accuracy lower; human clinical breakpoints applied to food/animal isolates with no ECOFF endpoint; 'multi-laboratory' overstated

**Response:** Stated as limitations, but not quantified in the text. Sec 4: "Public antibiograms are dominated by a few surveillance programmes and by E. coli and Salmonella" and "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference (Kahlmeter and Turnidge, 2023)". Sec 3.8 reports the human-source subgroup ("median bAcc 0.853 for AFT and 0.890 for the rule, in 40 tasks"). Not done: the country and federal-submitter shares are not given, no ECOFF endpoint was added, and "multi-laboratory comparison" is still used in Sec 1.

*Where:* Sec 2.4; Sec 3.8 para 2; Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md; results/subgroup_human_v2.csv. *Claimed status:* limitation.

## R19-10 (MODERATE)

> Phenotypic methods misdescribed: Vitek 11.5% and Phoenix 10.8% automated systems, 31% unknown platform; off-series QC may remove strip readings; no stratification by platform

**Response:** The description was corrected. Sec 2.2: "By deposited platform, 46% of records came from Sensititre broth microdilution panels, 12% from Vitek and 11% from Phoenix automated systems, and 31% gave no platform; the method was not modelled." Sec 4: "Phenotypes come from broth microdilution panels and automated systems that we could not model". Not done: stratification by platform, and v3 does not say that the off-series QC step may also remove gradient-strip half-step readings (Sec 2.2 mentions only lost decimal points).

*Where:* Sec 2.2; Sec 4 limitations. *Evidence:* manuscript/rendered/manuscript.md; data/QC_V2.md. *Claimed status:* limitation.

## R19-11 (MODERATE)

> Portability weakly motivated (2.8% disagreement), 11 tasks for CLSI 2020->2026; abstract non-inferiority claim exceeds the registered test (median, same edition); undisclosed deviation

**Response:** The Abstract's portability non-inferiority claim was removed. It now reads: "re-reading MIC predictions under new breakpoints did not outperform keeping classifiers per edition". Sec 2.10 gives the restricted task counts ("11 tasks for CLSI 2020 versus 2026, 33 for CLSI versus EUCAST 2026"). Sec 3.6 says that RQ3 "is therefore not supported as a general claim". Sec 4 says that portability "was of little practical value on these data … the revisions that change many categories concentrate in a few drug–species pairs". The only non-inferiority statement left is the registered one against the CLSI 2026 classifier on the same edition (Sec 3.5).

*Where:* Abstract; Sec 2.10; Sec 3.6; Sec 4 para 4. *Evidence:* tables/Table6_portability.md. *Claimed status:* fixed.

## R19-12 (MODERATE)

> Hierarchical gain measured against weak allele baseline (count>=5, tag-fragmented); no family-only comparator; gain concentrated in K. pneumoniae/E. coli; failed confirmation yet conclusion says improved all learners

**Response:** The overclaim was removed: the Conclusion no longer mentions hierarchical features. The Discussion says: "We therefore do not recommend them as a default on this evidence." Sec 3.7: "The representation effect is a post hoc, test-informed observation on the main tasks and remains unconfirmed." No family-only comparator or stronger allele baseline was added, and per-species concentration of the gain is not reported. The Sec 3.7 heading ("helped every learner") still overstates intervals that include zero.

*Where:* Sec 3.7; Sec 4 para 5; Sec 5. *Evidence:* tables/Table7_hierarchical.md; tables/TableS6_posthoc.md. *Claimed status:* limitation.

## R19-13 (MODERATE)

> All methods incl. MIC regressors tuned on CLSI 2026 bAcc; AFT larger space with same 12 configs; AFT scale fixed hyperparameter drives P(NS) and ECE

**Response:** Two of the three points were tested. Edition-specific tuning of the stale classifiers (E6) is reported in Sec 3.6 ("When they were tuned on their own training edition instead (Table 4) …"). The effect of the AFT scale on exact EA and bAcc is reported in Sec 3.3 from E5 ("Exact EA fell from 0.62 at σ = 0.5 to 0.41 at σ = 2 …"). Sec 2.8 states that all methods are tuned on CLSI 2026 bAcc. Not addressed: the AFT search space is larger than the others with the same 12-configuration budget (see R18-5).

*Where:* Sec 2.8; Sec 3.3 para 3; Sec 3.6; Table 4 (E5, E6). *Evidence:* results/a3/statistics_a3.json (E5, rescore E6). *Claimed status:* fixed.

## R19-14 (MAJOR)

> Simulated AI review rounds described as 'independent review'; back matter placeholders (model name, authors, funding, URL, DOI, verification statement)

**Response:** The Methods wording is corrected. Sec 2.11: "Fourteen rounds of simulated peer review, generated by large-language-model agents of the same AI system that assisted the analysis (see the Generative AI statement)". The Generative AI statement says: "these were not independent human reviews". Still open: the reproduced Amendment A2 text in the Supplementary Methods keeps the registered wording "Fourteen independent review rounds" without a note, and all back-matter placeholders remain (authors, contributions, funding, URL, DOI, model name and version, human verification sentence; manuscript/build/matter.json).

*Where:* Sec 2.11; Generative AI Statement; back matter; Supplementary Methods (A2). *Evidence:* manuscript/build/matter.json; manuscript/Supplementary_Material.docx. *Claimed status:* open.

## R19-15 (MINOR)

> Inconsistent counts: eight species vs Table 1 (no Enterobacter, Campylobacter split); protocol vs manuscript split sizes; 'about a fifth' wrong for Salmonella

**Response:** Sec 2.1 now lists eight taxonomic groups and states "Enterobacter contributed no task". The Abstract and Sec 2.5 refer to "53 tasks in 7 species", which matches the seven Table 1 rows with tasks (C. coli and C. jejuni separate; P. aeruginosa has A1 tasks only). Sec 2.5 replaced "about a fifth" with "until it held at least a fifth … the realised share ranged from 21% to 40% (Salmonella)" and gives "19,394 training and 7,924 locked-test isolates".

*Where:* Abstract; Sec 2.1; Sec 2.5; Table 1. *Evidence:* tables/Table1_data.md; data/splits/isolate_splits.csv. *Claimed status:* fixed.

## R19-16 (MINOR)

> Same contrast in several Holm families with different p; Majority inside RQ4 family; ECE reported for deterministic rule

**Response:** Not addressed. AFT versus censored-as-exact regression has Holm p = 0.187 in Table 3 (RQ2) and 0.281 in Table 5 (RQ4). In Table 7 the same hierarchical contrasts have different p under "A1 (registered)" and "A2 controls (descriptive)" (e.g. 0.155 vs 0.311). Majority is still in the RQ4 family (Table 5), and Table 2 reports ECE for the rule (0.088).

*Where:* Tables 2, 3, 5, 7. *Evidence:* tables/Table3_censoring.md; tables/Table5_comparators.md; tables/Table7_hierarchical.md; tables/Table2_methods.md. *Claimed status:* open.

## R19-17 (MINOR)

> Per-task n, R/S/I and exact-record counts and absolute per-task performance missing from main text

**Response:** Not addressed. Per-task bAcc and test n are only in Supplementary Table S2. No table gives per-task R/S/I or exact-record counts.

*Where:* Supplementary Table S2. *Evidence:* tables/TableS2_per_task_bacc_locked_test.md. *Claimed status:* open.

## R19-18 (MINOR)

> Missing ISO 20776-2, CLSI M23/M52, FDA guidance, NARMS concordance and E. coli MIC-prediction refs; main foil is a non-peer-reviewed Zenodo deposit; verify unusual DOI prefix 10.64898

**Response:** Partly addressed. The Zenodo deposit is now identified as "A recent non-peer-reviewed deposit" (Sec 1), and the gap statement no longer depends on it. ISO 20776-2, CLSI M23/M52, FDA guidance and NARMS concordance references were not added (manuscript/references/references.md). The 10.64898 DOI (Aselstyne et al., 2026, bioRxiv) is still cited, and we have not documented a separate check of it beyond scripts/verify_refs.py.

*Where:* Sec 1 para 3; References. *Evidence:* manuscript/references/references.md; manuscript/references/verification.csv. *Claimed status:* open.

## R19-19 (MINOR)

> Preregistered learning curve, SHAP-vs-published comparison and rank-biserial dropped

**Response:** Not done, but disclosed as deviations in the text and in the Supplement. Sec 2.11: "The registered learning curve was run in the first analysis … it was not repeated after the corrections and is not reported (Deviation D5), and its output remains in the repository." Sec 2.12: "The planned comparison of SHAP values with published single-site effect estimates was not done (Deviation D6)." D10 (rank-biserial not reported) is in experiments/PREREGISTRATION.md and the Supplementary Methods.

*Where:* Sec 2.11; Sec 2.12; Supplementary Methods (D5, D6, D10). *Evidence:* experiments/PREREGISTRATION.md; results/learning_curve.csv. *Claimed status:* limitation.

## R19-20 (MINOR)

> Token count and AMRFinderPlus assembly tags may proxy submitter/pipeline despite stated exclusion

**Response:** Acknowledged in part, not tested. Sec 3.8: "The count of determinants carried, a non-specific feature, was among the ten leading features in 45 tasks (median rank 4) … Such features predict susceptibility only as long as the population structure of the training data holds." No ablation removing the count or the annotation tags was run, and Sec 2.6 still says that no submitter or pipeline information was given to any model.

*Where:* Sec 2.6; Sec 3.8 para 4. *Evidence:* results/shap_top10_aft_hier_v2.csv. *Claimed status:* limitation.

## R19-21 (MINOR)

> Abstract dense with Holm p-values and in-house jargon; confirmatory and post hoc results interleaved

**Response:** The Abstract was rewritten. It contains no p-values, reports species-cluster CIs, and no longer includes post hoc hierarchical-feature or VME results. Sec 2.12 separates prespecified analyses from those "Not prespecified and labelled post hoc".

*Where:* Abstract; Sec 2.12 para 2. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* fixed.
