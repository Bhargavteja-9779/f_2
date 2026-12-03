# Response to Associate Editor (R43)

Manuscript version answered: v7 after the cycle-4 author-mode commits 8662c396d (D16), 02b5421d3, a17f8ae3b (D17) and db2a72919 (reframing). Quotations are from manuscript/rendered/manuscript.md, which is rendered into manuscript/Final_Manuscript.pdf (checked with pdftotext), and from its back matter in the PDF. No new experiments were run for this response.

Claimed status (for the independent verifier; the authors do not close issues): fixed 3, limitation 6, open 7.

## R43-1 (FATAL)

> Submission not compliant with Frontiers requirements: no title page/authors/affiliations/article type; Author Contributions, Funding, repository URL and Zenodo DOI are placeholders; Generative AI statement has unfilled model name/date and states no human verification has taken place; AI agent selected topic and journal, so no human accountability

**Response:** These items need human authors and cannot be completed by the analysis agent. The PDF title page still shows "[Author One]1, [Author Two]2*" and "[Department, Institution, City, Country]". Author Contributions and Funding are bracketed templates. The Data Availability Statement reads "[REPOSITORY URL] and archived at [Zenodo DOI]". The Generative AI Statement contains "[AUTHORS: insert exact model name and version]" and "[date]", and still says "Until this sentence is completed by the authors, no human verification has taken place." The article type ("Original Research") is set in manuscript/build/matter.json but is not printed in the PDF. Sec 2.13 still says the agent "selected the journal and the topic". A human checklist is in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.

*Where:* Title page; back matter (Data Availability, Author Contributions, Funding, Generative AI Statement); Sec 2.13. *Evidence:* manuscript/Final_Manuscript.pdf; manuscript/build/matter.json. *Claimed status:* open (HUMAN).

## R43-2 (MAJOR)

> Headline recommendation (keep censored records) rests on F1/F2, which are not established after the authors' own Holm correction, and on a straw-man comparator (exact-only model) that the Discussion admits no one would deploy; against the relevant comparator (classifier on all categories) there is no difference

**Response:** The normative recommendation was removed. The Abstract now reports F1 as "associated with lower balanced accuracy" with Holm p 0.087, follows it directly with the classifier comparison (F4, "+0.020, CI −0.004 to +0.045"), and ends: "Whether keeping censored MICs helps against deployable alternatives remains untested on independent data." The Sec 3.2 title is "Training on exact MICs only was associated with lower accuracy, but the realistic comparator showed no detectable difference", and the section ends: "That keeping censored MICs helps is therefore a hypothesis relative to exact-only training, not a demonstrated advantage over a deployable classifier." The Discussion has "Three hypotheses ... none of which rests on an established contrast" and says "these data do not favour censoring-aware MIC models for categorical calls". The Conclusion ends: "These findings are hypotheses for confirmation on independent data."

*Where:* Abstract; Sec 3.2; Sec 4 paras 1 and 7; Sec 5. *Evidence:* tables/Table8_amendment_A7.md (F1, F2, F4); results/a7/statistics_a7.json; commit db2a72919. *Claimed status:* fixed.

## R43-3 (MAJOR)

> The only supported contrast (F7) is a simulation near-tautological by design: shifts 0-10 dilutions push 208/221 families beyond the panel, oracle is an additive linear fit of the same form as the interval estimator, collapse '>x as 2x' is known to be biased; advantage not reproduced on re-censored real MICs (A6/T2); novelty over Hammel 2003 and standard censored regression minimal

**Response:** Three of the four requested changes were made in the text: F7 is presented as confirming known theory, T2 is given equal weight in the Abstract, and the role of the design is reported. The new experiment was not run. Abstract: "there collapse understated shifts (bias −2.4 dilutions), increasingly with shift size, as expected for substitution estimators, and the interval likelihood's advantage was not reproduced on re-censored real MICs". Sec 3.4 cites Greene (1981), Helsel (2006) and Hammel et al. (2003), states that "their results are properties of the designs we chose", gives the 208/221 regime and the oracle form ("which is the quantity the linear interval model estimates"), and reports the dependence on shift size (0.27 vs 2.60 dilutions). Discussion: "What this study adds is an illustration of the attenuation in heterogeneous public data, not a measurement of it." No empirically grounded shift distribution (for example from CRyPTIC) was simulated, and bias by right-censored share is given only for the ≥50% stratum.

*Where:* Abstract; Sec 3.4; Sec 4 para 3 and limitations; Table 8 caption. *Evidence:* results/a7/r45_descriptives.json (W3band, W3regime); results/a7/statistics_a7.json (W3, F); commit db2a72919. *Claimed status:* limitation.

## R43-4 (MAJOR)

> Forking paths and test-set reuse: 2,838 test-set accesses, 7 amendments in 5 days, 15 deviations, inference unit/estimand switched after results (D15), rule recoded and hierarchical features designed after seeing test results, amendments driven by LLM-simulated reviews and an internal 'novelty benchmark'; registration only in own repository; no confirmatory value

**Response:** We accept that the study has no confirmatory value, and the manuscript now says so. Title: "an exploratory re-analysis". Abstract: "The study is exploratory: the registered hypotheses ... were not supported, both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards." Sec 2.11 discloses the full history: 2,845 logged accesses (including six logged retrospectively, D16), seven amendments "within five days, in the project repository rather than in an external registry", the benchmark motivation of A1, A3, A4 and A5, the test-informed rule and hierarchical features, and that the analyses carrying the title "were therefore added after the registered hypotheses ... had not been supported". Sec 2.10 states that the genus-level switch was post hoc (D15) and that family F was fixed after results were seen. Not done: external registration, evaluation on an untouched collection, and moving the history to the Supplement.

*Where:* Title; Abstract; Sec 1 last paragraph; Sec 2.10; Sec 2.11; Sec 4 limitations. *Evidence:* results/test_access_log.csv (2,845 data rows); experiments/PREREGISTRATION.md (A1–A7, D1–D17); commits 8662c396d, 02b5421d3. *Claimed status:* limitation.

## R43-5 (MAJOR)

> Clinical-safety message understated: AFT pooled VME 7.7% vs rule 3.6% (post hoc Holm p 0.002); only 5/53 tasks meet CLSI acceptance limits (rule 8); on 948 independent locked isolates the rule beats AFT in all 6 genera (-0.046, CI -0.080 to -0.011, sign-flip p 0.031 = minimum attainable); at prevalence threshold AFT-rule -0.027 with all genera favouring the rule (not reported); abstract says only 'no learner shown to differ'

**Response:** The Abstract now says: "On independent locked-test isolates the AFT model fell below an AMRFinderPlus rule in all six genera (−0.046, CI −0.080 to −0.011; outside the correction family), but matched it on related isolates (+0.001); its pooled very-major-error rate was 7.7% (rule 3.6%)." The Sec 3.5 title is "Learners matched the AMRFinderPlus rule on isolates related to training but fell below it on independent isolates". The section gives the sign-flip p of 0.031 as "the smallest attainable", the related-vs-independent interaction (−0.041, CI −0.067 to −0.015), and the prevalence-threshold result "−0.027 (CI −0.061 to +0.008), with the genus mean below zero in 6 of 6 genera (sign-flip p 0.031)". Sec 3.5 ends: "the AFT model therefore missed resistance about twice as often as the rule at the registered threshold, and neither approach met acceptance limits in most tasks". Residual gaps: the 5/53 vs 8/53 acceptance-limit count is in Sec 3.5 and the Discussion but not in the Abstract; there is no main table with all genus-level learner–rule contrasts at both thresholds (Table 4 has species-cluster E4 rows only); and VME, ME and the acceptance counts remain on the superseded truth (D17).

*Where:* Abstract; Sec 3.5; Sec 4 para 4. *Evidence:* results/a7/r45_descriptives.json (rule); results/a7/statistics_a7.json (V1 locked_test_all_aft_rule_tprev_v7); tables/Table2_methods.md; commit db2a72919. *Claimed status:* fixed.

## R43-6 (MAJOR)

> Held-out sets are not independent and lineage confounding is not controlled: 64% BioProject and 52% SNP-cluster overlap, 66% same institution, S. aureus locked test from 1 lab; external set confounded with EUCAST (66% vs 7%), platform and single submitters; no ST/clade-blocked evaluation; SHAP shows determinant count and lineage markers among top features

**Response:** No lineage-blocked split was run. The overlap and the external-set confounding are now stated where readers need them. The Abstract states that 66% of locked-test isolates came from training institutions and only 948 were independent. Sec 2.5: "The locked test is therefore a split by submitter group within species, not a test on unseen laboratories". The Discussion limitations repeat the overlap figures, note single-submitter test sets (Campylobacter and Salmonella external; S. aureus locked), give the 66% vs 7% EUCAST and 53% vs 34% automated-system shares, and conclude that "method and set are therefore confounded, and the external results should not be read as a test of temporal drift". Sec 3.8 discusses the SHAP shares and the determinant count ("Such features predict susceptibility only as long as the population structure of the training data holds"). The independent subset (948 isolates) is reported. The external set was not renamed, and the external results were not stratified by AST standard.

*Where:* Abstract; Sec 2.5; Sec 3.5; Sec 3.8; Sec 4 limitations. *Evidence:* results/a7/rescore_subsets.json; results/a7/method_mix.json; data/splits. *Claimed status:* limitation.

## R43-7 (MAJOR)

> Inference with k=6 genera has negligible power and arbitrary weighting (S. aureus: 2 tasks, 1 test lab, weighted equal to E. coli: 20 tasks); verdicts depend on the test chosen (t-test vs sign-flip vs wild bootstrap p 0.002 vs Wilcoxon); no power analysis or random-effects/meta-analytic model justifying the choice

**Response:** A power statement and the dependence on the test are now given. Sec 2.10: "Power is low: ... the smallest F1 effect detectable with 80% power is 0.256 bAcc at the first Holm step (α/8) and 0.157 without adjustment, against an observed 0.170"; and "With Holm adjustment over the family, p was below 0.05 for F7 under the t-test, for F1, F2, F7 under the wild cluster bootstrap and for none under the exact sign-flip test". Sec 2.10 also reports that 12 cross-genus submitter groups supplied 77% of locked-test isolates, so "the genus-level intervals are probably too narrow". The Discussion states that the genus approach "weights genera equally regardless of their numbers of tasks and test laboratories". No random-effects or hierarchical model was fitted, and the equal weighting is acknowledged but not justified.

*Where:* Sec 2.10; Sec 4 limitations; Table 8 caption. *Evidence:* results/a7/r45_descriptives.json (mde, holm, xgenus); commit db2a72919. *Claimed status:* limitation.

## R43-8 (MODERATE)

> Label validity: human clinical breakpoints applied to animal/food/environmental isolates (much of Salmonella/Campylobacter); ECOFFs not used; AST platform (46% Sensititre, 12% Vitek, 11% Phoenix, 31% unknown) not modelled although censoring limits are platform-determined, so censoring is confounded with method and laboratory

**Response:** Stated as limitations, and two subgroup analyses are reported, but no ECOFF analysis and no platform adjustment were done. Sec 2.2 gives the platform mix and "the method was not modelled". Sec 2.4: "Human clinical breakpoints were applied to all isolates, including those from animals and food (Section 4)". Discussion: "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference ... Phenotypes come from broth microdilution panels and automated systems that we could not model". Sec 3.8 reports the Homo sapiens subgroup and a broth-microdilution-only analysis (0.211, CI −0.008 to 0.430). The specific point that censoring limits are set by the platform, so that censoring is confounded with method, is not stated in the text.

*Where:* Sec 2.2; Sec 2.4; Sec 3.8; Sec 4 limitations. *Evidence:* results/a7/rescore_subsets.json. *Claimed status:* limitation.

## R43-9 (MODERATE)

> Class balance and per-task counts missing from main text: Table 1 is per species only; no per-task S/NS/censored counts; prevalence shifts unreported (E. coli-cefotaxime 93% NS in training, 74% locked, 15% external); no MCC/F1/precision-recall; ECE listed as a metric but never reported in Results

**Response:** Only partly addressed. The E. coli–cefotaxime prevalence shift is reported in Sec 3.8 (93%, 74%, 15%). There is still no main-text per-task table of n, %NS, %censored and %indeterminate per split, and MCC and PR-AUC are not reported. ECE remains a declared secondary metric (Sec 2.9) that appears only in Table 2 (superseded truth) and is not discussed in Results.

*Where:* Sec 2.9; Sec 3.8; Table 1; Table 2. *Evidence:* results/a7/ecoli_cefotaxime_diag.json. *Claimed status:* open. Remaining: per-task class-balance table, MCC/PR-AUC, and discussion of calibration.

## R43-10 (MODERATE)

> MIC-level prediction is not fit for purpose and this should lead: AFT exact EA median 0.613 vs 0.825 for exact-only training; below training-mode constant on external set (-0.243); interval-aware EA counts any prediction beyond a censoring limit as agreement and is lenient by construction; RQ3 (the motivation for MIC prediction) failed

**Response:** The Abstract states: "On the external set, AFT exact essential agreement was below a constant training-mode prediction (−0.243, CI −0.446 to −0.040)." The Conclusion repeats this. Sec 3.3 ends: "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model." Sec 2.9 states the leniency of interval-aware EA ("so any prediction beyond a censoring limit agrees with a censored reading"). The Abstract does not use interval-aware EA. The Discussion notes that breakpoint portability, "the original motivation for predicting MICs, offered little on these data".

*Where:* Abstract; Sec 2.9; Sec 3.3; Sec 4 paras 2 and 4; Sec 5. *Evidence:* tables/Table8_amendment_A7.md (F8); tables/Table2_methods.md. *Claimed status:* fixed.

## R43-11 (MODERATE)

> Readability: manuscript is an audit trail (A1-A7, D1-D15, E1-E9, S1-S8, T1-T2, W0-W4, F1-F8); Figures 4-6 display superseded pre-correction truth and species-cluster intervals with legends telling readers to disregard their verdicts; mixed truths across tables/figures

**Response:** Partly addressed. Figures 4 and 5 and Tables 3 and 5 were regenerated under the corrected truth with genus-level intervals, and the instruction to disregard their verdicts was removed (D17, commit a17f8ae3b). Figure 6 is still mostly on the superseded truth (open markers, labelled v2). Table 2 error rates, Table 6 and parts of Table 7 also remain on v2. The amendment, deviation and experiment labels remain throughout Methods and Results, and the history was not moved to the Supplement.

*Where:* Figures 4–6 legends; Tables 2–7; Sec 2.11–2.12; Sec 3. *Evidence:* experiments/PREREGISTRATION.md D17; results/a7/main_v7.json. *Claimed status:* open. Remaining: rewrite around one corrected analysis; move history and superseded estimates to the Supplement; remaining v2 rows.

## R43-12 (MODERATE)

> Genotype heterogeneity: features come from 6 AMRFinderPlus database versions that differ between splits, while the rule and hierarchy use DB 2026-10-29.1; no re-genotyping, so rule/feature mismatch and split-specific feature drift (e.g. determinant count) are uncontrolled

**Response:** Stated as a limitation; no re-genotyping or modal-version sensitivity analysis was done. Sec 2.2: "genotypes had been called with 6 AMRFinderPlus database versions, which differ between splits; we used the deposited calls and did not re-genotype". Discussion: "genotypes were called with several AMRFinderPlus database versions that differ between splits, which may shift features such as the number of determinants", and "the catalogue version used for features and the rule post-dates it".

*Where:* Sec 2.2; Sec 4 limitations. *Evidence:* data/derived/pd_genotypes.csv.gz. *Claimed status:* limitation.

## R43-13 (MODERATE)

> No head-to-head comparison with published genome-to-MIC predictors on the same NCBI/NARMS data (e.g. Nguyen et al. 2018/2019 XGBoost, ResFinder); key censored-MIC prior work is a non-peer-reviewed Zenodo deposit; standard survival/Tobit literature under-cited

**Response:** Partly addressed. Standard censored-regression literature is now cited (Greene, 1981; Helsel, 2006; Hammel et al., 2003) in Sec 1, Sec 3.4 and Sec 4. The Shuaibu (2026) deposit is still cited, with the caveat that it is "a non-peer-reviewed data deposit whose accompanying manuscript we could not access". No published MIC predictor and no ResFinder was re-run on our splits, and the manuscript does not state the absence of such a benchmark as a limitation.

*Where:* Sec 1 para 3; Sec 3.4; Sec 4. *Evidence:* manuscript/references/references.md. *Claimed status:* open.

## R43-14 (MINOR)

> Internal inconsistencies: deviations stated as D1-D14 but D15 cited; Tables list omits Table 8 (the key inference table); Figure 3B 52 tasks vs 53; Figure 1 legend mentions only A3; genus-level locked-test AFT minus constant exact EA (-0.074, CI -0.403 to +0.256) not reported

**Response:** Partly fixed. The deviation range is now D1–D17 in Sec 2.11, in the Supplementary Material note and in the Supplementary PDF, and Table 8 is in the PDF table section. Still open: the Figure 3B legend says 52 tasks against 53 elsewhere, without explanation. The Figure 1 legend still mentions only amendment A3. The genus-level locked-test AFT minus constant exact-EA value is not reported (Sec 3.3 gives the species-cluster value −0.048, CI −0.231 to +0.194).

*Where:* Sec 2.11; back matter; Figure 1 and 3 legends; Sec 3.3. *Evidence:* manuscript/Final_Manuscript.pdf; manuscript/Supplementary_Material.pdf. *Claimed status:* open.

## R43-15 (MINOR)

> Figure quality: Figure 3 panel B/C titles overlap the axes and y-axis label is clipped; Figure 2C legend threshold (>=200 records) not verifiable from figure

**Response:** Not fixed. figures/Figure3_censoring_mechanism.png was last changed in commit c55012fb8, before this review. In the current image the panel B title runs into the plot area and the panel C y-axis label overlaps panel B. Figure 2 was not changed, and its panel C does not show n per entry (the legend gives the ≥200 threshold).

*Where:* Figures 2 and 3. *Evidence:* figures/Figure3_censoring_mechanism.png; figures/Figure2_audit.png. *Claimed status:* open.

## R43-16 (MINOR)

> Description of LLM-generated simulated peer-review rounds in Methods is out of place and undermines the reader's confidence; belongs in the AI statement only

**Response:** Not changed. Sec 2.11 still describes the simulated review rounds, because they explain why amendments A2–A7 exist and which errors they corrected. The Generative AI Statement also mentions them. The reviewer's request to keep this only in the AI statement was not followed. The authors (HUMAN) should decide whether to move it.

*Where:* Sec 2.11; Sec 2.13; Generative AI Statement. *Claimed status:* open.
