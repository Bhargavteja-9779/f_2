# Response to Reviewer R35

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; HEAD 77ad438b6). The review was written against v6. All changes come from amendment A7 (registered at commit e81cefe2c before any A7 run), as summarised in response_R34.md.

Two caveats apply throughout:
- **Tables and figures were not regenerated for v7**, so Figures 2, 3 and 7 and Tables 1, 4 and S2–S4 are as in v6.
- **The back matter still holds placeholders** that only the human authors can complete.

Thank you for this detailed review. Several of your items (R35-2, R35-3, R35-6) shaped amendment A7.

Claimed status (for the independent verifier): fixed 5, limitation 1, open 13.

## R35-1 (FATAL)

> Submission not accountable: Generative AI statement says no human verification has taken place; author list, contributions, funding, repository URL and Zenodo DOI are placeholders; an autonomous agent selected topic and journal

**Response:** This is not resolved, and only the human authors can resolve it. The following placeholders remain in manuscript/build/matter.json:
- authors and affiliations;
- CRediT roles;
- funding;
- the repository URL and Zenodo DOI;
- the exact model name and version, and the end date;
- the sentence confirming human verification. The AI statement still says "Until this sentence is completed by the authors, no human verification has taken place."

v7 does disclose AI use in Section 2.13 ("produced by an autonomous agent … it selected the journal and the topic") and in the Acknowledgments. manuscript/AUTHOR_VERIFICATION_CHECKLIST.md lists what the authors must do.

*Where:* Front matter; back matter (Generative AI Statement, Author Contributions, Funding, Data Availability); Section 2.13. *Evidence:* manuscript/build/matter.json; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. *Commit:* eec84501d. *Claimed status:* open (human authors required).

## R35-2 (MAJOR)

> Confirmatory status lost: registered RQ2 (bAcc), RQ3, A1, A5-H1, E1-H1 and A6-H2 failed or were untestable; the headline analyses were added afterwards to raise novelty; registration is a self-timestamped git file; rule and hierarchical features are test-informed. Paper is exploratory but title and headings present findings as results

**Response:** Mostly addressed:
- **Title:** "Keeping, collapsing or modelling censored MICs in public genome–phenotype data: an exploratory re-analysis".
- **Abstract:** says the study is exploratory and why.
- **Section 1:** treats every finding as a hypothesis.
- **Section 2.11:** keeps the benchmark motivation, the test-informed rule and features, and the statement that registration is "in the project repository rather than in an external registry".
- **Section 5:** opens with "In an exploratory re-analysis …, undertaken after the registered hypotheses … had not been supported".

However, amendment A7 also promised exploratory wording in the Results headings, and several headings still state effects declaratively: 3.2 "Discarding censored records lowered accuracy", 3.4, 3.7 "helped every learner". 3.2 and 3.7 describe effects that are not established. No external registry exists, and no confirmation on independent data was possible.

*Where:* Title; Abstract; Section 1 last para; Section 2.11; Results headings 3.2–3.8; Section 5. *Evidence:* experiments/PREREGISTRATION.md (A7 "Why"). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* open (Results headings not reworded).

## R35-3 (MAJOR)

> Registered hypothesis E1-H1 (interval advantage grows with censored fraction) failed in the opposite direction (Spearman rho -0.24 to -0.30, p<0.02 in results/a3/statistics_a3.json) and is not reported; replaced by post hoc S2 limit-position stratification

**Response:** Now reported (A7/W4). Section 3.3 para 2 states: "The registered dose–response hypothesis of amendment A3 (E1-H1), that the gain grows with the censored fraction, was contradicted: across task–scenario combinations the gain fell as censoring increased (Spearman ρ = −0.29 for right, −0.30 for left and −0.24 for two-sided censoring; p 0.003 to 0.020)." The text then labels the S2 stratification as post hoc. Section 4 para 2 adds that "the registered dose–response hypothesis went the other way". Table 4 has not been extended with an E1-H1 row.

*Where:* Section 3.3 para 2; Section 4 para 2. *Evidence:* results/a3/statistics_a3.json. *Commit:* 528e3c53d. *Claimed status:* fixed.

## R35-4 (MAJOR)

> Breakpoint-straddling mechanism is largely true by construction (collapse maps >x to 2x<=S), is not supported by the authors' own species-level criterion (p 0.062), could not be tested on real editions (A5), and S4 is described as having 'confirmed' it although one configuration gave +0.028 (p 0.062) and the other +0.001

**Response:** Section 3.3 now says the following:
- The mechanism "is partly true by construction" and is not established at the genus level.
- Real breakpoint revisions did not confirm it: A5-H1 is still untestable after the corrected-truth re-run, with 1 eligible cell.
- "The breakpoint-straddling explanation therefore rests on synthetic re-censoring."

The S4 result is no longer described as confirming. It is now given as evidence that the gain depended on the configuration (+0.028 vs +0.001), which motivated own-tuned configurations (A7/W2). With those, interval − collapse was +0.015 (CI −0.008 to +0.038; F5, Holm p 0.477). The Abstract, Section 4 para 2 and Section 5 no longer present the mechanism as established.

*Where:* Abstract; Section 3.3 heading and para 2; Section 4 para 2; Section 5. *Evidence:* results/a7/statistics_a7.json (F.F5, W2_sym); results/a7/a5/statistics_a5.json. *Commit:* 528e3c53d, eec84501d. *Claimed status:* fixed.

## R35-5 (MAJOR)

> Headline discard penalty (0.187) uses a straw-man comparator: exact-only training is selected on the outcome, and the binary classifier that keeps all isolates as categories equals the AFT model, so the title claim that censored MICs 'inform susceptibility calls' means 'do not discard isolates'

**Response:** The title no longer says that censored MICs "inform susceptibility calls". Section 4 para 1 now states: "The comparator that matters in practice is therefore not an exact-only model, which no one would deploy for categorical calls, but a classifier trained on the categories of all isolates; against that classifier the censoring-aware model was neither better nor worse (+0.020)." Section 3.2 attributes the penalty mainly to category imbalance. The Recommendations read "keep censored records, or use classifiers trained on the categories of all isolates". F4 (AFT − CLSI 2026 classifier refitted on corrected labels) is +0.020 (CI −0.004 to +0.045; Holm p 0.346).

*Where:* Title; Abstract; Section 3.2; Section 4 paras 1 and 7. *Evidence:* results/a7/statistics_a7.json (F.F1, F.F4, W1). *Commit:* 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R35-6 (MAJOR)

> Inference rests on 7 unbalanced species clusters (two Campylobacter species share panels/submitters; 2 tasks each for S. aureus and C. jejuni; E. coli + K. pneumoniae = 35/53 tasks); a percentile cluster bootstrap with 7 clusters undercovers, sign-flip min p is 0.016, 'supported' is applied inconsistently, and no multiplicity control spans the 100+ contrasts across A3-A6

**Response:** Amendment A7/W0 (Section 2.10) changed the inference:
- Genera are now the independent units, with Campylobacter merged (six genera).
- The effect is the mean of genus means, with a t-interval (5 df).
- Holm correction is applied over a fixed family F1–F8 covering every contrast that supports an Abstract or Conclusion statement.
- "Supported" is defined uniformly (Holm p < 0.05 and an interval that excludes zero), and the sign-flip floor (0.031) is stated.
- A genus → test-laboratory bootstrap is added as a sensitivity analysis.

Seven of the eight contrasts are "not established", and the text says so.

The many secondary contrasts are not under a family-wide correction. Section 2.10 calls the older species-cluster intervals and Wilcoxon tests "secondary and … anti-conservative", but some of them are still quoted in Sections 3.3–3.7.

*Where:* Section 2.10; Abstract; Sections 3.2–3.5. *Evidence:* results/a7/statistics_a7.json (F); results/a7/labboot.json; scripts/a7_statistics.py. *Commit:* fd1976b49, 64b914afc, 77ad438b6. *Claimed status:* fixed.

## R35-7 (MAJOR)

> Determinant-shift recommendation outruns evidence: real-data re-censoring test (T2) is null, 31/155 interval estimates exceed 8 dilutions (non-identified), the simulation truth is drawn from the interval model's own ridge fit, the registered comparison with published effects (D6) was dropped, and Figure 3C shows -3 to -7 dilution discrepancies at 0% right-censored carriers without explanation

**Response:** Partly addressed:
- A non-circular simulation was added (A7/W3; see R34-1). F7 is the one supported contrast: 1.46 dilutions, Holm p 0.010.
- T2 is reported as null.
- The 31/155 estimates beyond 8 dilutions are now treated as lower-bounded.
- The recommendation is now that collapsed or exact-only estimates "should be read as lower bounds", and Section 4 says "the size of the advantage on real data is therefore unknown".
- The dropped D6 comparison is disclosed.

Figure 3C has not been regenerated, however. Its title still quotes the A4/S1 simulation result, and the large discrepancies at 0% right-censored carriers are still not explained in the text.

*Where:* Section 3.4; Figure 3C and caption; Section 4 paras 3 and 7; Section 2.12 (D6). *Evidence:* results/a7/statistics_a7.json (W3, F.F7); figures/Figure3_censoring_mechanism.png (unchanged since bb9cb091a); manuscript/build/matter.json (captions). *Commit:* 7e9f258a0, 528e3c53d. *Claimed status:* open (Figure 3C not revised or explained).

## R35-8 (MAJOR)

> Limited clinical/surveillance significance: no learner beats the AMRFinderPlus rule, AFT VME 7.7% vs rule 3.6%, 5/53 tasks meet acceptance limits, between-laboratory spread (median 0.11, max 0.52) dwarfs method differences (~0.02); ECOFFs ignored although much of the data are food/animal surveillance isolates

**Response:** We accept that the clinical significance is limited, and v7 now says so. Sections 3.5, 3.8 and 4 report the figures you cite:
- VME 0.077 against 0.036 for the rule;
- 5 of 53 tasks meeting acceptance limits with the AFT model, against 8 with the rule;
- laboratory spread with a median of 0.11 and a maximum of 0.52, larger than the method differences.

Section 4 para 4 states that performance "varied more between held-out laboratories … than between methods".

ECOFF re-scoring was not done. Section 4 states it as a limitation: "Human clinical breakpoints were applied to animal, food and environmental isolates, for which epidemiological cut-offs are often the appropriate reference (Kahlmeter and Turnidge, 2023)."

*Where:* Sections 3.5, 3.8; Section 4 paras 4 and 6; Section 2.4. *Evidence:* tables/Table2_methods.md; tables/TableS7_per_submitter_spread.md. *Commit:* 528e3c53d. *Claimed status:* limitation.

## R35-9 (MODERATE)

> Abstract and Conclusion say no MIC model reliably beat the training-mode constant on exact MICs, but Table 4 shows censored-as-exact regression (+0.098, CI +0.003 to +0.223) and exactified AFT (+0.099, CI +0.003 to +0.219) beat it on the locked test

**Response:** Not changed in v7. Section 3.3 para 4 reports that "Models trained on collapsed values beat the constant on the locked test by +0.098 (CI +0.003 to +0.223) but not on the external set", but that sentence was already in v6. The Abstract ("On exactly measured MICs no MIC model reliably beat predicting the training mode") and Section 5 keep the general wording. We rely on "reliably", since the locked-test advantage was not reproduced on the external set. The Abstract does not qualify this as you request.

*Where:* Abstract; Section 3.3 para 4; Section 5. *Evidence:* tables/Table4_amendment_A3.md (E3). *Claimed status:* open.

## R35-10 (MODERATE)

> Unexplained degenerate task: E. coli cefotaxime has bAcc 0.500 (CI 0.500-0.500) for AFT, exactified AFT, linear interval and binary classifier vs 0.961 for the rule and 0.857 for hierarchical AFT; this suggests a label or indeterminacy problem in a clinically key ESBL task and inflates rule-vs-learner contrasts

**Response:** Not addressed. The degenerate result persists under the corrected truth: AFT locked-test bAcc 0.500 at threshold 0.5 against 0.720 at the training-prevalence threshold (results/a7/rescore_task_level.csv). The manuscript does not explain it, and no sensitivity analysis excluding the task is reported. Table S2 is unchanged.

*Where:* Table S2; Section 3.5. *Evidence:* tables/TableS2_per_task_bacc_locked_test.md; results/a7/rescore_task_level.csv. *Claimed status:* open.

## R35-11 (MODERATE)

> Task rules exclude the cases where the mechanism matters most, e.g. Salmonella ciprofloxacin (minority 2.8%, the classic breakpoint-revision case); P. aeruginosa has no main task; external set has 37 Salmonella and 26 C. coli isolates; generalisation to straddling settings is untested

**Response:** Not addressed. No new tasks or data sets were added: the task set was frozen, no new NCBI antibiograms were deposited after the freeze, and BV-BRC was unreachable. v7 says that the straddling regime is rare in these data and that the explanation rests on synthetic re-censoring. It does not name the excluded cases (Salmonella ciprofloxacin, P. aeruginosa) or state that generalisation to straddling settings is untested.

*Where:* Section 2.5; Table 1; Section 4. *Evidence:* data/splits/task_selection.csv. *Claimed status:* open.

## R35-12 (MODERATE)

> Breakpoint audit conflates label semantics with drift: C. jejuni ciprofloxacin EUCAST 79% disagreement is driven by EUCAST S<=0.001 (wild type categorised I) and colistin has no S category; counting S vs I as disagreement inflates Figure 2C; drug names are not fully normalised (cephalexin/cefalexin, cephalothin/cefalotin, polymyxin/polymyxin b)

**Response:** Not changed since v6. Section 3.1 already noted the polymyxin/colistin category issue and the EUCAST-driven C. jejuni disagreement. It says that "The audit cannot separate breakpoint drift from laboratory or deposition error." None of the following was done:
- re-counting the audit with S/I semantics separated;
- normalising the drug-name variants;
- updating Figure 2C.

*Where:* Section 3.1; Figure 2C. *Evidence:* results/audit_rq1_by_task.csv. *Claimed status:* open.

## R35-13 (MODERATE)

> Readability and structure: Methods is an audit trail of 6 amendments (A6 described before A5), 14 deviations, LLM simulated-review rounds and an internal novelty benchmark; dozens of contrasts per section; readers cannot tell what the paper's main finding is

**Response:** Partly addressed. The main findings now map onto an explicit family of eight contrasts (Section 2.10), and the Abstract and Conclusion state which are established and which are not. However, Section 2.11–2.12 is still an amendment log, now with A7 added. A6 and A7 are still described before A5, and the Results sections still contain many secondary contrasts. No restructuring, timeline or glossary was added (see R37-10).

*Where:* Sections 2.10–2.12; Section 3. *Claimed status:* open.

## R35-14 (MINOR)

> Abstract combines the test-set penalty (0.187) with a CV decomposition of a different quantity (26% of 0.209)

**Response:** Fixed. The v7 Abstract reports the test-set penalty (0.170 locked, 0.153 external) and describes its source qualitatively ("mostly from exact-only training sets that lost one category"). The 26% CV share appears only in Section 3.2, where its CV basis is stated.

*Where:* Abstract; Section 3.2 para 2. *Evidence:* results/a7/statistics_a7.json (F.F1, F.F2). *Commit:* 5fa169941. *Claimed status:* fixed.

## R35-15 (MINOR)

> Platform (Vitek/Phoenix, 23% of records) not analysed as a source of indeterminate, breakpoint-adjacent censoring; no stratification of indeterminate share by platform

**Response:** Not done. Section 2.2 gives the platform shares and says "the method was not modelled". Section 4 lists automated platforms as a limitation. We report a broth-microdilution-only subset (Section 3.8), but there is no stratification of the indeterminate share by platform.

*Where:* Section 2.2; Section 3.8; Section 4. *Claimed status:* open.

## R35-16 (MINOR)

> Acceptance criteria applied to point estimates without CIs or minimum resistant-isolate counts (CLSI M23 / ISO 20776-2 style); per-task resistant/susceptible counts are not in a main table

**Response:** Not addressed. The 5/53 and 8/53 counts are still based on point estimates, with no CIs or minimum counts, and no per-task class counts table was added. The code also computes ME on all S isolates called non-susceptible; see R36-6.

*Where:* Section 3.5; Table 1; Table S2. *Claimed status:* open.

## R35-17 (MINOR)

> Figure 3A straddle/non-straddle triangles have no CIs and no counts of folds per stratum; Figure 3C title compresses simulation result into a label

**Response:** Not addressed. Figure 3 was not regenerated for v7 (last changed in bb9cb091a, before v6). Its caption still refers to species-cluster bootstrap intervals and to the A4/S1 simulation label.

*Where:* Figure 3; caption in manuscript/build/matter.json. *Evidence:* figures/Figure3_censoring_mechanism.png. *Claimed status:* open.

## R35-18 (MINOR)

> Registered analyses omitted: learning curve (D5) not reported, matched-ME VME comparison (D11) not run, SHAP vs published effects (D6) not done

**Response:** Not changed. Each omission is disclosed in the Methods:
- **Learning curve:** run, but not reported after the corrections (Deviation D5; Section 2.11). Its output remains in the repository.
- **Matched-ME comparison:** not run because training out-of-fold predictions were not stored (Deviation D11; Section 3.5).
- **SHAP vs published effects:** not done (Deviation D6; Section 2.12).

None of the three analyses was added.

*Where:* Sections 2.11, 2.12, 3.5. *Evidence:* experiments/PREREGISTRATION.md (Deviations). *Claimed status:* open.

## R35-19 (MINOR)

> Ambiguous denominator: '3,334 of the 7,924 locked-test and 3,126 external isolates' does not say which set the 3,334 belong to; give independent-subset counts per set and per species

**Response:** Partly addressed. Amendment A7/V3 recomputed the independent subset with the extended alias rule and reports it per set: 948 of 7,924 locked-test isolates and 2,290 of 3,126 external isolates (Sections 2.5 and 3.5). The pooled "3,334" figure is gone. Per-species counts are not given.

*Where:* Sections 2.5, 3.5. *Evidence:* results/a7/statistics_a7.json (V1_subsets); results/a7/rescore_subsets.json. *Commit:* 64b914afc, 528e3c53d. *Claimed status:* open (per-species counts missing).
