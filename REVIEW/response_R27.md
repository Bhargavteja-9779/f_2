# Response to the Associate Editor (R27)

Manuscript version answered: v4 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 48659c3d8). The report was written against v3. Relevant changes: Deviation D12 (6805d85e2); amendment A4 registered before any run (309acd1a0), with S1–S7 results (f5c3ff672, 85d119702, cc26a10d3) and S8 (636f52d23); manuscript v4 (c73f17ea1, d323d4bf2, 9e1c98499, 636f52d23); Figure 3 (bb9cb091a); references (d323d4bf2).

We thank the Associate Editor. Of the two fatal points, the inverted E2 decomposition is corrected. The incomplete mandatory statements can only be completed by the human authors and remain open. Among the major points, the E9 ground truth is now provided and the A3 motivation is disclosed. Inference, the E1 summary, clinical relevance and clarity remain open, and we say where each stands.

Claimed status (for the independent verifier): fixed 5, limitation 0, open 17.

## R27-1 (FATAL)

> The E2 size-matched decomposition is inverted: size explains 26%, not 74%; the code/Methods use the complement of the registered formula; Abstract/3.2/Fig 3B/Discussion/Conclusion are wrong.

**Response:** Corrected as Deviation D12. The code now computes the registered ratio (scripts/a3_statistics.py L81–90; results/a3/statistics_a3.json 0.263 [0.141, 0.360]). The Abstract, Sec 2.12 ("as registered"), Sec 3.2, Figure 3B, Discussion and Conclusion all state 26%. Sec 3.2 and Figure 3B also report the A4/S3 split of the remainder: submitter composition explains none of it, and within-submitter selection accounts for 0.155.

*Where:* Abstract; Sec 2.12; Sec 3.2; Figure 3B; Sec 4; Sec 5. *Evidence:* experiments/PREREGISTRATION.md (D12); results/a3/statistics_a3.json (E2); results/a4/statistics_a4.json (S3). *Commit:* 6805d85e2, bb9cb091a. *Claimed status:* fixed.

## R27-2 (FATAL)

> Mandatory statements are incomplete: authors, affiliations, CRediT, funding, repository URL and DOI are placeholders; the AI statement says no human verification has taken place.

**Response:** Unchanged; this needs the human authors. manuscript/build/matter.json still contains "[Author One]", "[Author Two]", the affiliation, correspondence, CRediT and funding placeholders, "[REPOSITORY URL]", "[Zenodo DOI]", "[AUTHORS: insert exact model name and version]" and "no human verification has taken place".

*Where:* Title page; back matter. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Claimed status:* open (human authors required).

## R27-3 (MAJOR)

> E9 determinant-shift bias is measured against non-identified interval estimates (up to 18.7 log2 dilutions); there is no known-truth simulation; the magnitudes in the abstract/title are unsupported.

**Response:** A4/S1 adds a known-truth simulation with the real designs and panel limits. The interval likelihood was unbiased (+0.01 dilutions, MAE 0.32). Collapse understated shifts by −1.69 overall and −1.95 where at least half the carriers were right-censored. The Abstract and Conclusion now give the simulated magnitude ("−2.0" / "about two dilutions") instead of the real-data mean. Sec 3.4 reports the real-data contrast as mean and median, with ridge-bounded fits (−1.41) and over identified families (−2.77). It says that interval estimates above the panel should be read as lower bounds. The title ("... inform ... determinant effects") is supported by the simulation. The simulation assumes the Gaussian model of the interval likelihood.

*Where:* Abstract; Sec 3.4; Figure 3C; Sec 4 para 3; Sec 5. *Evidence:* results/a4/statistics_a4.json (S1, S1b); scripts/a4_e9_sim.py. *Commit:* f5c3ff672, d323d4bf2, bb9cb091a. *Claimed status:* fixed.

## R27-4 (MAJOR)

> Registered RQ2 (bAcc)/RQ3 failed and the A1 confirmation failed; the narrative was rebuilt from post hoc A3 after repeated test exposure; the A3 motivation (failed novelty gate) is undisclosed.

**Response:** The motivation is now disclosed in Sec 2.11: "Amendments A1, A3 and A4 were also motivated by an internal benchmark of the manuscript against recent articles in the target journal, which rated the earlier versions below that set on novelty and interpretability; the analyses that now carry the title (controlled re-censoring, the size-matched control and determinant shifts) were therefore added after the registered hypotheses RQ2 (on bAcc) and RQ3 had not been supported on the test sets. They use training data only." The failed A1 confirmation is reported in Sec 3.7, including the untouched first evaluation. The Abstract does not mention this history; that point is tracked as open under R29-2.

*Where:* Sec 2.11; Sec 3.7. *Evidence:* manuscript/rendered/manuscript.md; experiments/PREREGISTRATION.md (A3, A4 "Why"). *Commit:* c73f17ea1. *Claimed status:* fixed.

## R27-5 (MAJOR)

> Inference rests on a 7-cluster percentile bootstrap that under-covers; RQ2b is declared formally met via a superseded Wilcoxon rule while the primary CI includes zero.

**Response:** Partly addressed. A4/S5 adds species-level t and sign-flip inference for the Abstract/Conclusion contrasts, and the text quotes several sign-flip p-values. The bootstrap remains primary for all other contrasts. Sec 3.3 still states "RQ2b was formally met", while adding that "we do not read it as support for the censored likelihood". The verdict comes from the registered decision rule, which we have not re-labelled.

*Where:* Sec 2.10; Sec 3.3 para 4; all verdicts. *Evidence:* results/a4/statistics_a4.json (S5). *Claimed status:* open.

## R27-6 (MAJOR)

> E1 re-censoring is over-summarised: realised fractions differ from the nominal labels (8–59%); the median bAcc gain is 0 in 6/9 scenarios; right 40% includes zero; "shows why" is untested.

**Response:** Partly addressed. The mechanism is now tested (A4/S2): the gain is confined to folds where censored readings straddle the breakpoint (+0.143), and it is equivalent to zero otherwise (−0.001). Sec 3.3 gives realised fractions for two scenarios and says nominal fractions "are only labels". Not addressed: per-scenario medians are not reported, the Figure 3 legend still gives nominal fractions as shares of records, and the Abstract's "showed why" rests on a stratum effect whose species-level sign-flip p is 0.062.

*Where:* Abstract; Sec 3.3; Figure 3A; Table 4. *Evidence:* results/a4/statistics_a4.json (S2); results/a3/e1_contrasts.csv. *Commit:* f5c3ff672, c73f17ea1. *Claimed status:* open.

## R27-7 (MAJOR)

> Weak clinical relevance: I is lumped with R (46% error at +1 step); no CLSI M52 CA/minor errors; pooled VME 7.7%; 5/53 tasks meet limits; human isolates AFT 0.853 < rule 0.890.

**Response:** Not addressed beyond the Homo sapiens-only re-analysis in Sec 3.8 (A4/S7: AFT minus rule −0.023, inconclusive). No three-category CA or minor-error analysis was added. The binary NS/S positive class is unchanged.

*Where:* Sec 2.9; Sec 3.5; Sec 3.8; Table 2; Figure 7. *Evidence:* results/a4/statistics_a4.json (S7 human_only). *Claimed status:* open.

## R27-8 (MAJOR)

> Clarity: 5 RQs, A1–A3, E1–E9, D1–D11, 14 display items, an 11-number abstract; the main message is buried under the audit trail.

**Response:** Not fixed. v4 adds A4, S1–S8 and D12–D13. The Abstract still carries about ten numbers. The display-item count is unchanged.

*Where:* Whole manuscript. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R27-9 (MODERATE)

> The locked test is not independent (64% BioProject, 52% SNP-cluster overlap) yet is primary; several claims hold on the locked test only.

**Response:** A4/S7 adds a fully independent locked-test subset (no alias submitter, BioProject or SNP cluster shared with training; 3,334 isolates, 47 tasks), a novel-genotype subset and the independent part of the external set. These are reported in Sec 3.5 and Sec 3.8. The censoring conclusions held on all of them. The learner-versus-rule comparison reversed, and the text now says so (Sec 3.5 heading; Sec 3.8 "does depend on leakage"; Discussion para 4). Claims that hold on the locked test only are flagged as such (e.g. E4 "on the locked test only"; E6 "not confirmed on the external set"). The locked test remains the registered primary set.

*Where:* Sec 2.5; Sec 3.5; Sec 3.8; Sec 4. *Evidence:* results/a4/statistics_a4.json (S7); results/a4/rescore_subsets.json. *Commit:* cc26a10d3, d323d4bf2. *Claimed status:* fixed.

## R27-10 (MODERATE)

> The rule comparator is an in-house mapping modified after v1 test exposure; no ResFinder or standard genotype-phenotype tool is compared.

**Response:** Partly addressed. The rule is now labelled test-informed (Sec 2.11), and its coding sensitivity is reported (A4/S6, Sec 3.5). No standard tool (ResFinder or AMRFinderPlus's own susceptibility calls) was added as a comparator.

*Where:* Sec 2.7; Sec 2.11; Sec 3.5. *Evidence:* results/a4/statistics_a4.json (S6). *Claimed status:* open.

## R27-11 (MODERATE)

> Lineage/non-specific features (count of determinants in the top 10 in 45 tasks; emrD) are not addressed by ablation or within-lineage evaluation.

**Response:** Not addressed beyond disclosure (Sec 3.8 last para). The novel-genotype subset of A4/S7 is not a feature ablation, and no within-lineage evaluation was run.

*Where:* Sec 3.8; Figure 7C. *Evidence:* results/shap_top10_aft_hier_v2.csv. *Claimed status:* open.

## R27-12 (MODERATE)

> The constant predictor's median exact EA (0.649) exceeds the AFT's (0.613) on the locked test; interval-aware EA rewards beyond-limit predictions; the wording is too favourable.

**Response:** The wording is now neutral to negative about MIC-level prediction. Abstract: the likelihood "lowered agreement with exactly measured MICs, on which no MIC model reliably beat predicting the training mode". Sec 3.3 ends: "Exact MIC prediction from catalogue genotypes is weak on these data, whatever the censoring model". Discussion para 2 says that "the interval-aware value rewards predictions beyond the panel limits". The title states that censored MICs do not inform exact-MIC prediction.

*Where:* Title; Abstract; Sec 3.3; Sec 4 para 2. *Evidence:* tables/Table4_amendment_A3.md (E3). *Commit:* d323d4bf2. *Claimed status:* fixed.

## R27-13 (MODERATE)

> Human clinical breakpoints are applied to animal/food isolates without an ECOFF sensitivity analysis; the Campylobacter audit is likely an ECOFF artefact.

**Response:** Not addressed. Sec 4 states the limitation and cites ECOFFs (Kahlmeter and Turnidge, 2023), but no ECOFF analysis was run. Since one is feasible, we do not claim this as a limitation.

*Where:* Sec 2.4; Sec 3.1; Sec 4. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R27-14 (MODERATE)

> The v1 release-run interruptions (3 segments) and 4 duplicate task-method accesses are undisclosed; the A1 timing (8 min after the v1 end) is unexplained.

**Response:** Not addressed in the main text. Deviation D1, which records the three invocations and four duplicate rows, is in the Supplementary Methods only. Sec 2.11 does not mention it or explain the A1 timing.

*Where:* Sec 2.11; Supplementary Methods (D1). *Evidence:* results/test_access_log.csv; experiments/PREREGISTRATION.md (D1). *Claimed status:* open.

## R27-15 (MODERATE)

> Novelty is limited relative to Hammel 2003, Lipworth 2025, Shuaibu 2026 and Pesesky 2016 once E2/E9 are corrected.

**Response:** After the corrections the claims are narrower and are stated as such. Sec 1 para 3 now says what was not tested before. Discussion para 3 says: "Our contribution is not the model but the size of the error ... measured across laboratories and species and checked against a known truth". A4 adds the known-truth simulation and the laboratory-matched control. Whether this is enough novelty is the editor's judgment, so we leave the item open.

*Where:* Sec 1 para 3; Sec 4 paras 2–3. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R27-16 (MODERATE)

> Exact-only/size-matched training sets are tiny in many tasks (~22–43 records); the discard penalty may partly reflect degenerate fits.

**Response:** Not addressed. No analysis by training-set size and no check for degenerate fits were added.

*Where:* Sec 3.2; Sec 2.12. *Evidence:* results/a3/e2_task_level.csv. *Claimed status:* open.

## R27-17 (MINOR)

> The Abstract mixes the test-set loss (0.187) with the training-CV decomposition (0.209).

**Response:** Partly addressed; see R24-13. The share is now labelled as a training-CV quantity, but it is still attached to "this loss", which refers to the 0.187 test-set loss.

*Where:* Abstract. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* open.

## R27-18 (MINOR)

> Locked-test denominator: 7,924 vs 7,926 used for the twin share.

**Response:** Not fixed. Sec 2.5 gives 7,924 locked-test isolates and Sec 3.5 gives "3,334 of the 7,926 locked-test" isolates. The difference has not been reconciled or explained.

*Where:* Sec 2.5; Sec 3.5; Sec 2.12. *Evidence:* results/a4/rescore_subsets.json (n_locked 7926); results/a3/rescore_subsets.json. *Claimed status:* open.

## R27-19 (MINOR)

> Reference errors (HTML entity, Tamma volume/year, meeting abstract, preprints); no line numbers; unclosed parenthesis in 3.4.

**Response:** Partly addressed. The HTML entity in Hammel 2003 is fixed ("Clinical Pharmacology & Therapeutics"), and the parentheses in Sec 3.4 now balance. Not addressed: Tamma et al. (2022) still gives "Clinical Infectious Diseases 77, 1585-1590"; Hammel 2003 is not identified as a meeting abstract; no line numbers were added.

*Where:* References; PDF; Sec 3.4. *Evidence:* manuscript/references/references.md. *Commit:* d323d4bf2. *Claimed status:* open.

## R27-20 (MINOR)

> The SHAP drug-relevant share counts the rule indicator and class aggregates as determinants.

**Response:** Partly addressed. Sec 3.8 now discloses that the shares count the rule indicator, and gives the share without it: "without it the median share was 42% and 30 tasks fell below half" (9e1c98499). The paragraph still opens "relied on drug-relevant determinants", and Figure 7C still includes the indicator. Class-level aggregates are not separated.

*Where:* Sec 3.8 last para; Figure 7C. *Evidence:* results/manuscript_values.json; scripts/collect_values.py; results/shap_top10_aft_hier_v2.csv. *Commit:* 9e1c98499. *Claimed status:* open.

## R27-21 (MINOR)

> RQ/E numbering gaps; the registered learning curve and the SHAP-vs-published comparison were not done.

**Response:** Not changed. The text still uses RQ2–RQ4 without RQ1, and E1–E9 without E8. The omitted registered analyses are declared (D5, D6; Sec 2.11–2.12) but were not done.

*Where:* Sec 1; Sec 2.11; Sec 2.12. *Evidence:* experiments/PREREGISTRATION.md (D5, D6). *Claimed status:* open.

## R27-22 (MINOR)

> The audit CIs bootstrap over records and are far too narrow.

**Response:** Not changed. Sec 3.1 labels the interval as "records resampled; Deviation D9", but no clustered interval was computed.

*Where:* Sec 3.1. *Evidence:* experiments/PREREGISTRATION.md (D9); scripts/audit_rq1.py. *Claimed status:* open.
