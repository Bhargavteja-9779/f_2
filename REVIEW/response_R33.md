# Response to Reviewer R33 (data and labels)

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 59751c892, which includes the v7 corrections from the response audit: D14 counts and relaxed H3, the ME definition, exploratory headings, the 3.8 subset wording). The review was written against v6 (manuscript/source/manuscript_v6.md). Amendment A7 was registered before any A7 run (e81cefe2c). It implements several of this review's requests:
- **V1:** the binary-truth fix (I/R-spanning censored readings become non-susceptible) and the fixed-clavulanate and SXT-ratio QC (f378ae254), with all stored predictions re-scored (c508ce774; results/a7/rescore_task_level.csv).
- **V2:** the CLSI-label classifiers refitted on corrected labels (results/runs_a7).
- **V3:** an extended alias rule and laboratory-clustered bootstrap (64b914afc).
- **W1:** the discard-penalty direction (results/a7/w1_discard_direction.csv).

Manuscript v7: 5fa169941, 528e3c53d, eec84501d, de82003d6, 77ad438b6.

We thank the reviewer for a data audit that found two real coding and label defects (R33-4, R33-5) and a misstated mechanism (R33-1). All three are corrected in v7. We did not re-genotype with a single AMRFinderPlus version, rebuild the split or add a representativeness table, platform-stratified results or external genotype callers. Where v7 states these gaps they are listed as limitations; otherwise they are open.

Claimed status (for the independent verifier): fixed 6, limitation 3, open 4.

## R33-1 (MAJOR)

> Mechanism of the discard penalty is misstated: in 24/52 tasks the exact-only training set is depleted of SUSCEPTIBLE (left-censored) isolates and these tasks carry 55% of the penalty; 8 near-single-class exact-only tasks carry 28%; on the locked test 64% of the exact-only model's errors are on <=x readings and its penalty on exactly measured test MICs is only 0.068

**Response:** Corrected (A7/W1).
- **Decomposition:** We split the cross-validated discard penalty by how the exact-only training set changed. Of the 53 tasks:
  - 24 lost susceptible readings and carried 49.5% of the positive penalty;
  - 8 became nearly single-class and carried 25.7%;
  - 21 lost non-susceptible readings and carried 24.8%.

  The penalty correlated with the size of the change in NS share (Spearman ρ = 0.42), not with its direction (ρ = 0.19) (results/a7/statistics_a7.json W1).
- **Text changes:**
  - Section 3.2 is retitled "Discarding censored records was associated with lower accuracy, mostly through unbalanced training categories" (59751c892) and reports these numbers.
  - The Abstract now says "The loss came mostly from exact-only training sets that lost one category, often susceptible isolates, rather than from losing resistant isolates".
  - Discussion para 1 says "Most of the penalty did not come from the selective loss of resistant isolates that we had first proposed".
  - The Conclusion says "mostly by unbalancing the training categories".
- **Exact MICs:** Section 3.2 also reports that on exactly measured validation MICs the exact-only model was the better MIC predictor (exact EA −0.130, CI −0.222 to −0.039).
- **Not reported:** the reviewer's locked-test error split (64% on ≤ x readings; penalty 0.068 on exact MICs).

*Where:* Abstract; Section 3.2 heading and para 2; Section 4 para 1; Section 5. *Evidence:* results/a7/w1_discard_direction.csv; results/a7/statistics_a7.json (W1, W2_sym). *Commit:* e81cefe2c, 40c614834, 528e3c53d, 5fa169941. *Claimed status:* fixed.

## R33-2 (MAJOR)

> Held-out-submitter split leaks through unmerged aliases: 'jcvi' (train) vs 'j craig venter institute' (93/404 = 23% of K. pneumoniae locked test), LADDL spelling variant (25 E. coli); FDA centres put 49% of locked-test isolates under an institution present in training; only 1,044 locked isolates (13%) are independent, and the text's '3,334 of the 7,924 locked-test' pools both test sets

**Response:** Disclosed and analysed, but the split was not rebuilt. Rebuilding it would require yet another evaluation of both test sets, which are already non-confirmatory.
- **Alias rule:** Amendment A7/V3 extended it to merge every spelling of the same institution (for example "jcvi" = "j craig venter institute", all FDA centres, all LSU units).
- **Disclosure, Section 2.5:** "66% of locked-test isolates came from an institution that also contributed training isolates of the species, and only 948 locked-test and 2,290 external isolates were independent of training in institution, BioProject and SNP cluster". The two sets are now reported separately, not pooled (results/a7/statistics_a7.json V1_subsets: 0.657; 948; 2,290).
- **Effect on results:** The discard penalty on independent locked-test isolates was 0.152 (genus CI 0.033 to 0.270). The laboratory-clustered bootstrap gave similar intervals (Section 3.2).
- **Discussion:** "the locked test resembles internal validation more than its name suggests".

*Where:* Section 2.5; Sections 3.2, 3.5, 3.8; Section 4 limitations. *Evidence:* results/a7/rescore_subsets.json; results/a7/statistics_a7.json (V1_subsets, V1 independent keys); results/a7/labboot.json. *Commit:* e81cefe2c, c508ce774, 64b914afc, 5fa169941. *Claimed status:* limitation.

## R33-3 (MAJOR)

> 'Rule better on fully independent isolates' is fragile: 1,044 locked isolates, 3 of 7 species from one laboratory each, median task difference -0.016, CI includes zero once tasks with <20 minority-class isolates are excluded (-0.035, -0.090 to +0.003), external independent -0.003, and the rule was revised after test results

**Response:** The claim is withdrawn.
- **Section 3.5 title:** now "No learner was shown to differ from the AMRFinderPlus rule".
- **Independent-isolate results:** On the 948 independent locked-test isolates, AFT − rule was −0.046 (genus CI −0.080 to −0.011; median over tasks −0.020). On the 2,290 independent external isolates it was −0.036 (−0.102 to +0.029). The text adds: "An earlier version reported the rule as more accurate on independent isolates; that rested on the species-cluster bootstrap and on pooling both test sets, and is not established."
- **Test-informed rule:** Sections 2.11 and 3.5 state that the rule was revised after the first test results.
- **Abstract and Conclusion:** both say only that no learner was shown to differ from the rule. The rule-vs-learner contrast in the fixed family (F3) is −0.002 (CI −0.030 to +0.026; Holm p 0.867).
- **Not run:** the sensitivity analysis excluding tasks with fewer than 20 minority-class isolates.
- **Residual wording:** the limitations paragraph still says that the independent-isolate restriction "reversed the learner-versus-rule comparison". This describes the direction of the point estimate. It does not reinstate the claim.

*Where:* Section 3.5 heading and para 1; Section 3.8 para 3; Section 4 paras 4 and 7; Section 5. *Evidence:* results/a7/statistics_a7.json (V1: locked_test|independent|aft_rule|t05|v7, external_temporal|independent|aft_rule|t05|v7; F.F3). *Commit:* c508ce774, 528e3c53d. *Claimed status:* fixed.

## R33-4 (MAJOR)

> MIC method heterogeneity is unmodelled and corrupts labels: 86% of E. coli and all K. pneumoniae external amoxicillin-clavulanate MICs use fixed 2 mg/L clavulanate (EUCAST method) yet are interpreted with CLSI 2:1 breakpoints (NS prevalence 85-91% vs 21-26%; AFT bAcc 0.683 vs 0.864); impossible SXT ratios (166 locked E. coli records); platform/standard confounded with split (Phoenix 16%/0%, Vitek 8%/56%, EUCAST-tested 11%/50% train/external)

**Response:** The label corruption is corrected (A7/V1). Platform heterogeneity remains unmodelled and is stated as such.
- **Amoxicillin–clavulanate:** Readings with clavulanate fixed at 2 mg/L (deposited as "x/2") are now excluded from CLSI categories and from EA. They are kept under EUCAST.
- **SXT:** Trimethoprim–sulfamethoxazole readings whose component ratio is not 1:19 are excluded from all metrics, including the 166 locked-test E. coli records the reviewer found.
- **Scale and re-analysis:** In total, 3,291 training, 1,060 locked-test and 839 external records were excluded (results/a7/statistics_a7.json V1_counts). For E. coli amoxicillin–clavulanate the exclusions were 3,007, 709 and 581 (results/a7/truth_change_counts.csv). All stored predictions were re-scored, and the CLSI-label classifiers were refitted on the corrected labels (V2).
- **Text:** Section 2.2 describes both checks. The limitations paragraph says that "amoxicillin–clavulanate was tested by two incompatible methods, of which we excluded the fixed-clavulanate readings from CLSI categories".
- **Platform:** Section 2.2 gives platform shares (Sensititre 46%, Vitek 12%, Phoenix 11%, none 31%) and says "the method was not modelled". The Discussion lists unmodelled platforms as a limitation. The split-by-platform confounding figures are not reported (see also R33-11).

*Where:* Section 2.2; Section 2.4; Sections 3.2–3.5 (corrected values); Section 4 limitations. *Evidence:* src/bpdrift/experiment.py; results/a7/truth_change_counts.csv; results/a7/statistics_a7.json (V1_counts); results/a7/rescore_task_level.csv; results/a7/v2_task_level.csv. *Commit:* e81cefe2c, f378ae254, c508ce774, 5fa169941. *Claimed status:* fixed.

## R33-5 (MODERATE)

> Code excludes censored readings that are certainly non-susceptible (interval spans I and R, e.g. >8 with S<=8) from the binary truth: 378 locked, 325 training, 31 external NS records; up to 45% of a task's NS records; contradicts Methods 2.4 and inflates 'indeterminate' shares used in S2/A5

**Response:** Corrected (A7/V1).
- **Code:** truth_ns() in src/bpdrift/experiment.py now calls a CLSI reading non-susceptible whenever its whole interval lies above S, and tests were added (f378ae254).
- **Section 2.4:** It now states the rule and the defect: "Until amendment A7 the code required the interval to lie within a single category of S, I and R and treated such readings as indeterminate (378 locked-test, 325 training and 31 external readings); all results below use the corrected definition, and estimates under both definitions are in results/a7/rescore_task_level.csv." These counts match results/a7/statistics_a7.json (V1_counts.gained_ns).
- **Re-analysis:** All stored predictions were re-scored. The CLSI-label classifiers were refitted on corrected labels (106 logged units). A5 was re-run under the corrected truth (results/a7/a5/statistics_a5.json).

*Where:* Section 2.4; Section 2.11; Section 3.3 (A5); Sections 3.2–3.5. *Evidence:* src/bpdrift/experiment.py; results/a7/truth_change_counts.csv; results/a7/statistics_a7.json (V1_counts); results/a7/a5/statistics_a5.json. *Commit:* f378ae254, c508ce774, eec84501d, 5fa169941, 59751c892. *Claimed status:* fixed.

## R33-6 (MODERATE)

> Genotypes come from six AMRFinderPlus database versions confounded with split (A. baumannii locked 89% 2025-12-03 vs train 89% 2026-08-07); mean determinant count differs by version (E. coli 8.1 vs 13-15.5) while determinant count is a top-10 feature in 45 tasks; not disclosed

**Response:** Disclosed; not re-genotyped. Re-running AMRFinderPlus with a single database version on all 30,444 assemblies was beyond the resources of this revision.
- **Section 2.2:** "genotypes had been called with 6 AMRFinderPlus database versions, which differ between splits; we used the deposited calls and did not re-genotype". By split, the modal version covers 38% of training, 50% of locked-test and 46% of external isolates (results/a7/statistics_a7.json desc).
- **Discussion limitations:** the versions "differ between splits, which may shift features such as the number of determinants".
- **Section 3.8:** the determinant count is among the ten leading features in 45 tasks.

*Where:* Section 2.2; Section 3.8 para 4; Section 4 limitations. *Evidence:* results/a7/statistics_a7.json (desc). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* limitation.

## R33-7 (MODERATE)

> Discussion claim that the likelihood would matter more for unfamiliar panels is contradicted by a natural experiment in the committed data: share of test records with censoring limits unseen in training is unrelated to the AFT-collapse gain (Spearman -0.05 locked, +0.04 external)

**Response:** The claim is removed. The v6 sentence "The likelihood would matter more for panels whose range ends below a breakpoint ..." is no longer in the Discussion. Discussion para 2 now says the synthetic gain "was never shown on real censoring" and that the registered dose–response hypothesis "went the other way". We did not add the reviewer's natural-experiment correlation to the text.

*Where:* Section 4 para 2. *Evidence:* manuscript/source/manuscript_v6.md (line 124) vs manuscript/source/manuscript.md. *Commit:* 528e3c53d. *Claimed status:* fixed.

## R33-8 (MODERATE)

> External set is weak as a temporal/independent check: 63% of external isolates collected no later than the training 90th-percentile year, S. aureus training is collected later than its locked test, Campylobacter and Salmonella external sets are one submitter each (Salmonella 37 isolates), 50% EUCAST-tested

**Response:** Stated as a limitation. The external set cannot be replaced, because no new antibiograms were deposited after the freeze and BV-BRC was unreachable.
- **Discussion:** "The external set is defined by submission date, and most of its isolates were collected earlier, so it combines new laboratories, countries and AMRFinderPlus versions rather than isolating temporal change; the catalogue version used for features and the rule post-dates it."
- **Abstract:** It says "later submissions" rather than calling the set temporal.
- **Not stated in the text:** the A7/V3 laboratory bootstrap records one external laboratory each for Campylobacter and Salmonella (results/a7/labboot.json n_labs), and the EUCAST share is not given.

*Where:* Abstract; Section 2.5; Section 4 limitations. *Evidence:* results/a7/labboot.json; results/a7/statistics_a7.json (desc). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* limitation.

## R33-9 (MODERATE)

> Representativeness not characterised: 78% of isolates from the USA, 70% from US federal/surveillance submitters, host missing for 55% of isolates; no geography/source table; generalisation claims across 'public genomes' overreach

**Response:** Partly addressed.
- **Done:**
  - Section 2.2 states that isolates came "mainly from the USA (78%; 67 countries or missing values in all)".
  - The Discussion gives 86% of training isolates against 23% of external isolates (results/a7/statistics_a7.json desc).
  - Generalisation is hedged throughout: "These findings are hypotheses for confirmation on independent data".
- **Not done:** v7 has no geography/source table. The share of US federal/surveillance submitters and the 55% missing host are not reported.

*Where:* Section 2.2; Table 1; Section 4 limitations; Section 5. *Evidence:* results/a7/statistics_a7.json (desc). *Commit:* 5fa169941. *Claimed status:* open.

## R33-10 (MINOR)

> Headline effect sizes are task-weighted and dominated by E. coli and K. pneumoniae (35/53 tasks); species-equal discard penalty 0.144 locked / 0.132 external vs 0.187 / 0.178; Campylobacter ~0

**Response:** The headline effects are now genus-weighted (A7/W0): each genus mean of task differences receives equal weight, and the median over tasks is given alongside.
- **Discard penalty:** 0.170 on the locked test (task mean 0.189; median 0.165) and 0.153 on the external set (task mean 0.174) (results/a7/statistics_a7.json F.F1, F.F2).
- **Genus means:** Campylobacter's is 0.013 locked and 0.000 external. These are in the results file, and per-species results are in Supplementary Table S4.

The genus weighting differs from the reviewer's species weighting because C. coli and C. jejuni are merged.

*Where:* Abstract; Section 2.10; Section 3.2; Table S4. *Evidence:* results/a7/statistics_a7.json (F); tables/TableS4_per_species.md. *Commit:* e81cefe2c, 77ad438b6, 5fa169941. *Claimed status:* fixed.

## R33-11 (MINOR)

> No platform-stratified results although platform is recorded; re-scoring shows the discard penalty holds per platform (0.127-0.214) but the AFT-collapse gain is confined to records without platform (+0.025 vs +0.001 Sensititre)

**Response:** Not addressed. v7 reports a broth-microdilution-only re-scoring: Section 3.8 gives a discard cost of 0.211 (genus CI −0.008 to 0.430; corrected truth). It has no stratification by platform (Sensititre, Vitek, Phoenix, none), and the AFT − collapse gain is not reported by platform.

*Where:* Section 3.8; Table S4. *Evidence:* results/a7/statistics_a7.json (V1 bmd_only keys). *Commit:* none. *Claimed status:* open.

## R33-12 (MINOR)

> No comparison with established external genotype callers (ResFinder/PointFinder, AMRFinderPlus native element-subclass output) - the only rule is an in-house, test-informed mapping

**Response:** Not addressed. No external caller was run. The rule is still our own subclass-to-drug mapping, described as test-informed in Sections 2.7, 2.11 and 3.5.

*Where:* Section 2.7; Section 3.5. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.

## R33-13 (MINOR)

> Submission incomplete: repository URL and Zenodo DOI are placeholders, author contributions blank, and the Generative AI statement says no human verification has taken place

**Response:** Not resolved (see R30-1 and R30-2). These items need the accountable human authors. manuscript/build/matter.json still contains "[REPOSITORY URL]", "[Zenodo DOI]", the CRediT template and the unfinished verification sentence.

*Where:* Back matter. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* none. *Claimed status:* open (human authors required).
