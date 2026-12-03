# Response to Reviewer R36

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; HEAD 77ad438b6). The review was written against v6. All changes come from amendment A7 (registered at commit e81cefe2c before any A7 run), as summarised in response_R34.md.

Tables and figures were not regenerated for v7, so the v7 numbers are in the text only. The back-matter placeholders remain for the human authors.

Thank you for this review. Your points on inference (R36-3) and on tuning asymmetry (R36-4) fed directly into amendment A7.

Claimed status (for the independent verifier): fixed 4, limitation 0, open 12.

## R36-1 (FATAL)

> Manuscript is not in a submittable or accountable state: the Generative AI statement says no human has verified data, code, numbers, figures or citations; author contributions, funding, model name, repository URL and Zenodo DOI are placeholders; the AI chose the topic and wrote its own 'peer reviews'

**Response:** This is not resolved. It needs the human authors. All placeholders remain in manuscript/build/matter.json:
- authors;
- CRediT;
- funding;
- model name and version, and the end date;
- repository URL and Zenodo DOI;
- the human-verification sentence. The AI statement still says that no human verification has taken place.

v7 discloses AI use in three places:
- Section 2.13, which says that the agent selected the topic and journal and generated the simulated reviews.
- Section 2.11, which says that the reviews were generated "by large-language-model agents of the same AI system".
- The Acknowledgments.

*Where:* Front and back matter; Sections 2.11, 2.13. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* eec84501d. *Claimed status:* open (human authors required).

## R36-2 (MAJOR)

> Every registered confirmatory test of the new claims failed or could not be run (RQ2 bAcc, RQ3, A1 fresh tasks, A5-H1, A6-H2); the title claims rest on post hoc training-CV and simulation analyses, and the one robust real-data finding (discarding 78% of labels, which removes the resistant tail, hurts) is expected

**Response:** v7 is presented as exploratory throughout:
- The title no longer makes claims ("… an exploratory re-analysis").
- The Abstract and Section 1 state that the registered hypotheses were not supported and that the reported analyses were added afterwards.
- Section 5 calls the findings "hypotheses for confirmation on independent data".

On the discard finding, Section 3.2 no longer attributes it to loss of the resistant tail. Amendment A7/W1 shows that most of the penalty came from tasks in which exact-only sets lost susceptible readings (24 tasks, 50%) or became nearly single-class (8 tasks, 26%). Only 25% came from tasks that lost non-susceptible readings. Section 3.2 also cites Hammel et al. (2003), noting that the bias from excluding censored MICs "is not new". With six genera, the discard penalty is "not established" after Holm correction (F1 0.170, CI 0.056 to 0.285, Holm p 0.087).

No confirmatory test was possible without independent data.

*Where:* Title; Abstract; Section 1; Section 3.2; Section 5. *Evidence:* results/a7/statistics_a7.json (F, W1). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R36-3 (MAJOR)

> The primary inference (percentile two-stage bootstrap over 7 species clusters, with C. coli and C. jejuni counted as separate clusters) is anti-conservative; the repository's own species-level t-intervals and sign-flip tests (S5) do not support several claims reported as supported (hierarchical classifier > rule, size share, external and independent discard penalty, AFT vs constant on external, E6 with 4 species where the smallest possible p is 0.125)

**Response:** The primary inference is now genus-level (A7/W0; Section 2.10):
- six genera, with Campylobacter merged;
- a t-interval over genus means;
- Holm correction over F1–F8;
- a uniform "supported" rule.

The species-cluster bootstrap is described as anti-conservative and secondary. Consequences for the claims you list:

| Claim | v7 treatment |
|---|---|
| Hierarchical classifier > rule | +0.024 (CI −0.002 to +0.050); "we do not treat it as a finding" |
| External discard penalty | 0.153, Holm p 0.125, not established |
| Independent discard penalty | 0.152 (CI 0.033 to 0.270), not among F1–F8 |
| AFT vs constant, external (F8) | −0.243, Holm p 0.138, not established |

Residue: Section 3.6 still says that the AFT model "beat" the own-edition-tuned CLSI 2020 classifier (+0.042, species-cluster CI +0.012 to +0.070, 11 tasks in 4 species). It adds that this "rests on 11 tasks in 4 species" and was not confirmed externally, but it has not been re-analysed at the genus level. The size share (26%) is still quoted with its original CV interval.

*Where:* Section 2.10; Sections 3.2–3.6; Abstract. *Evidence:* results/a7/statistics_a7.json (F; V1 hier_rule|tprev|v7); results/a7/labboot.json. *Commit:* fd1976b49, 77ad438b6. *Claimed status:* fixed.

## R36-4 (MODERATE)

> Hyperparameters differ between treatments: in E1 the collapse is fitted with the configuration (including sigma) tuned for the interval likelihood, yet S4 shows the configuration alone moves the real-data contrast from +0.028 to +0.001; in E2 the all-records configuration was selected on the same folds it is scored on, and the subsamples get untuned configurations

**Response:** Partly addressed. Amendment A7/W2 refitted the E2 and S4 comparisons with each arm using the configuration tuned for its own data handling. Genus-level results:
- all minus exact-only: 0.154 (CI 0.071 to 0.236);
- interval minus collapse: +0.015 (CI −0.008 to +0.038), with exact EA −0.139.

Both are reported in Sections 3.2 and 3.3.

Three gaps remain:
- **Nested tuning is incomplete.** The sensitivity analysis completed only 10 tasks in 2 genera (interval − collapse +0.007, CI −0.074 to +0.088). It is mentioned in Section 2.12 but not reported in the Results.
- **The E1 synthetic re-censoring experiment was not re-run** with own-tuned configurations, so the +0.143 straddling gain still uses the interval-tuned configuration for the collapse.
- **Same-fold selection.** Configurations are still selected on the same folds on which they are scored.

*Where:* Sections 2.12 (A7), 3.2, 3.3. *Evidence:* results/a7/sym/; results/a7/nested/; results/a7/statistics_a7.json (W2_sym, W2_nested). *Commit:* 5e20f63b0, 40c614834, 77ad438b6. *Claimed status:* open (E1 not re-tuned; nested tuning incomplete).

## R36-5 (MODERATE)

> Results at the training-prevalence threshold are reported selectively: the AFT model is below the rule (-0.031) and below the CLSI classifier (-0.032) in all 7 species (sign-flip p 0.016) and below every hierarchical learner, which goes unreported while hierarchical classifier > rule is reported; AFT probabilities rest on a fixed sigma hyperparameter rather than an estimated one, so its ECE and re-thresholding are not meaningful

**Response:** Partly addressed. Section 3.5 reports that the AFT model was not non-inferior to the CLSI classifier at the training-prevalence threshold (−0.032, CI −0.085 to +0.001), and that the hierarchical AFT model was below the hierarchical classifier there. Under the corrected truth, AFT − rule at this threshold is −0.027 (genus CI −0.061 to +0.008; results/a7/statistics_a7.json, V1 locked_test|all|aft_rule|tprev|v7). Neither that value nor the earlier −0.031 appears in the text. The fixed-σ point for ECE and re-thresholding is not discussed: Section 3.3 discusses σ only for exact EA, and Table 2 still reports AFT ECE without a caveat.

*Where:* Section 3.5; Table 2; Section 3.3 para 3. *Evidence:* results/a7/statistics_a7.json (V1 tprev); results/a4/statistics_a4.json (S7). *Claimed status:* open.

## R36-6 (MODERATE)

> The code's major-error rate counts susceptible isolates called non-susceptible (including S->I minor errors under CLSI), but Methods define ME as S called R; the acceptance-limit counts (5/53, 8/53) and Figure 7B therefore misapply Humphries 2018, and minor errors are never reported, although MIC models can give three categories

**Response:** Not addressed. src/bpdrift/experiment.py evaluate() still computes `me_std = pp[c3 == "S"].mean()`. Here pp is the binary non-susceptible prediction, so S→I calls count as major errors. Section 2.9 still defines ME as "susceptible isolates called resistant". Minor errors are not reported, and the acceptance-limit counts (5/53, 8/53) and Figure 7B are unchanged.

*Where:* Section 2.9; Section 3.5; Figure 7B. *Evidence:* src/bpdrift/experiment.py (evaluate, line 144). *Claimed status:* open.

## R36-7 (MODERATE)

> Headline subsets are small and noisy: external set has 15/50 tasks with <20 minority isolates (some with 1-2 R; Salmonella 37 isolates); independent locked subset median 61 records/task, median minority 15, 14 tasks <10; the '3,334 independent isolates' pools locked and external sets; tasks are equally weighted

**Response:** Partly addressed. The pooled "3,334" is replaced by per-set counts (948 locked-test, 2,290 external; amendment A7/V3), and medians over tasks are reported next to means. Three things are not done:
- per-task minority counts for the external and independent subsets are not reported;
- tasks are still weighted equally within genera;
- no minimum-count rule was introduced.

*Where:* Sections 2.5, 3.5, 3.8. *Evidence:* results/a7/statistics_a7.json (V1_subsets); results/a7/rescore_task_level.csv. *Commit:* 64b914afc, 528e3c53d. *Claimed status:* open.

## R36-8 (MAJOR)

> The determinant-effect claim (title; 'appropriate tool' recommendation) exceeds the evidence: the only real-data check (A6 T2) is inconclusive; the real-data E9 reference is unidentified (31/155 shifts >8 dilutions, up to 18.7); S1 generates its truth from interval-model fits clipped at 8; exact-only vs interval is never tested on real data

**Response:** The determinant claim has been removed from the title. The recommendation now says that "determinant effects estimated from collapsed or exact-only MICs should be read as lower bounds", and that the interval likelihood is "the more defensible estimator, although its own estimates beyond the panel are uncertain".

A non-circular simulation (A7/W3) replaces S1 as the main evidence. Its truth comes from no fit, its shifts run from 0 to 10 dilutions without clipping, its effects are sub-additive and its residuals are empirical:
- collapse bias −2.44;
- exact-only bias −3.40;
- interval bias +0.10 (CI −0.54 to +0.75);
- absolute-error advantage 1.46 dilutions, Holm p 0.010.

Section 3.4 reports T2 as not showing an advantage, states that the 31/155 estimates beyond eight dilutions are non-identified and treats them as lower-bounded. Section 4 states that "the size of the advantage on real data is therefore unknown".

Exact-only versus interval was not tested on real exact MICs.

*Where:* Title; Abstract; Section 3.4; Section 4 paras 3 and 7. *Evidence:* results/a7/statistics_a7.json (W3, F.F7). *Commit:* 7e9f258a0, 528e3c53d. *Claimed status:* fixed.

## R36-9 (MODERATE)

> Clinical breakpoints are applied where CLSI advises against reporting: Salmonella gentamicin and cefoxitin (aminoglycosides and cephamycins are not clinically effective for Salmonella), i.e. 2 of 6 Salmonella tasks; this adds to human breakpoints applied to animal and food isolates

**Response:** Not addressed. Both tasks remain in the task set. v7 does not mention that CLSI advises against reporting these agents for Salmonella, and there is no sensitivity analysis excluding them. The general limitation of human breakpoints for animal and food isolates is stated in Section 4.

*Where:* Sections 2.4–2.5; Table 1; Section 4. *Evidence:* data/splits/task_selection.csv. *Claimed status:* open.

## R36-10 (MODERATE)

> The comparators are weak: discarding all censored MICs is a weak baseline, and the collapse rule '>x -> 2x' turns readings below the breakpoint into susceptible labels; there is no sensible alternative (treat indeterminate readings as missing for categorical labels, an offset substitution, or a Tobit model with estimated sigma), so the E1 gains are measured against a coding no careful analyst would use

**Response:** Partly acknowledged in the text, but no new comparators were run:
- Section 4 para 1 now names the classifier trained on categories of all isolates as "the comparator that matters in practice". That classifier excludes indeterminate readings from its labels.
- Section 3.3 calls the straddling gain "partly true by construction" of the collapse rule.
- Section 3.3 para 3 reports the AFT model with σ chosen by validation likelihood.

There is no offset substitution, no Tobit model with estimated σ, and no "indeterminate as missing" arm in E1.

*Where:* Sections 2.7, 2.12, 3.3, 4. *Claimed status:* open.

## R36-11 (MINOR)

> The off-series QC is described as fixing lost decimal points, but of the 1,515 removed records 289 are E-test half-dilution readings (1.5, 0.75, 0.38, ...) that should be rounded up, and reversed TMP-SMX strings (9.5/0.5, 19/1, 304/16) were dropped rather than parsed

**Response:** Not addressed in this respect. Section 2.2 still describes the 1,515 removed records as lost decimal points, and E-test half-dilution readings were not re-included. A7/V1 added a component-ratio check for TMP-SMX, which excludes readings whose ratio is not 1:19 from all metrics. That check does not parse reversed strings.

*Where:* Section 2.2. *Evidence:* src/bpdrift/ (QC); results/a7/truth_change_counts.csv. *Commit:* f378ae254. *Claimed status:* open.

## R36-12 (MINOR)

> AMRFinderPlus reference database versions differ by split (2025 DB: train 29%, locked 50%, external 0.9%), which is a feature-shift confounder and is not reported

**Response:** Now reported. Section 2.2 states that "genotypes had been called with 6 AMRFinderPlus database versions, which differ between splits; we used the deposited calls and did not re-genotype". Section 4 lists this as a possible shift in features such as the number of determinants. The modal-version shares are in results/a7/statistics_a7.json (desc): train 38%, locked 50%, external 46%. Per-split shares are not quoted in the text, and re-genotyping with a single version was not done.

*Where:* Section 2.2; Section 4 limitations. *Evidence:* results/a7/statistics_a7.json (desc). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R36-13 (MINOR)

> The breakpoint lookup ranks site preference before taxonomic rank, which contradicts 'most specific organism level' in Methods; the number of tasks or editions affected is not reported

**Response:** Not addressed. src/bpdrift/breakpoints.py lookup() is unchanged, Section 2.4 still says "most specific organism level", and the affected tasks and editions have not been counted.

*Where:* Section 2.4. *Evidence:* src/bpdrift/breakpoints.py. *Claimed status:* open.

## R36-14 (MINOR)

> Small data-reporting inconsistencies: split file gives 19,414/7,926/3,135 isolates against 19,394/7,924/3,126 in the text; platform shares merge or omit spelling variants (Sensititer, Microscan)

**Response:** Not addressed. Section 2.5 still gives 19,394 / 7,924 / 3,126 without reconciling these with the split file, and the platform shares in Section 2.2 are unchanged.

*Where:* Sections 2.2, 2.5. *Evidence:* data/splits/isolate_splits.csv. *Claimed status:* open.

## R36-15 (MINOR)

> Figure 3A shows the key straddling/determinate triangles without CIs and labels the x axis with nominal rather than realised censoring fractions; the Figure 3C axis is dominated by unidentified estimates down to -17 dilutions

**Response:** Not addressed. Figure 3 was not regenerated for v7. The text (Section 3.3) now gives the realised fractions (22% at nominal right 25%, 58% at nominal two-sided 40%), but the figure axis, the missing CIs and the Figure 3C scale are unchanged.

*Where:* Figure 3; Section 3.3. *Evidence:* figures/Figure3_censoring_mechanism.png (last changed bb9cb091a). *Claimed status:* open.

## R36-16 (MODERATE)

> The paper reads as an amendment and deviation log (A1-A6, D1-D14, E1-E9, S1-S8, T1-T2, 2,730 logged test accesses) rather than a focused article; the Methods are mostly study history, and a microbiology reader cannot tell which result is confirmatory

**Response:** Partly addressed. The Abstract, Section 1 and Section 5 now state plainly that nothing is confirmatory, and Section 2.10 defines the eight contrasts that carry the conclusions. However, the Methods remain a study history, now extended by A7, W1–W3 and V1–V3, with no timeline or glossary.

*Where:* Sections 2.10–2.12. *Claimed status:* open.
