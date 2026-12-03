# Response to Reviewer R32 (statistics)

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; repository HEAD 59751c892, which includes the v7 corrections from the response audit: D14 counts and relaxed H3, the ME definition, exploratory headings, the 3.8 subset wording). The review was written against v6 (manuscript/source/manuscript_v6.md). Amendment A7 was registered before any A7 run (experiments/PREREGISTRATION.md, A7; commit e81cefe2c). Its statistical parts respond directly to this review:
- **W0:** genus as the unit, t-interval, Holm over the fixed family F1–F8, sign-flip and wild cluster bootstrap as sensitivity analyses (scripts/a7_statistics.py; results/a7/statistics_a7.json key F).
- **V3:** a genus → test-laboratory bootstrap (results/a7/labboot.json; 64b914afc).
- **W1:** the discard-penalty direction.
- **W2:** own-tuned configurations (results/a7/sym; nested tuning incomplete, results/a7/nested).
- **W3:** a non-circular determinant simulation.
- **W4:** E1-H1 and A5-H3 reporting, and the A5 re-run under the corrected truth (results/a7/a5/statistics_a5.json).

Manuscript v7: 5fa169941, 528e3c53d, eec84501d, de82003d6, 77ad438b6.

We thank the reviewer for a detailed statistical review. v7 adopts the core recommendations: a fixed multiplicity family, genus-level inference, symmetric tuning, reporting of the reversed E1-H1, and an exploratory framing. With these, almost every headline contrast becomes "not established". Several specific points remain open: Table 4 verdicts, nested tuning, the S3 decomposition, the RQ1 CI, non-inferiority, and "averaged over scenarios".

Claimed status (for the independent verifier): fixed 4, limitation 1, open 12.

## R32-1 (MAJOR)

> Held-out-submitter split and inference ignore crossed test-submitter clustering; submitter normalisation incomplete (jcvi vs j craig venter institute; FDA centres; NARMS groups split across train/test); A. baumannii and S. aureus locked tests are effectively one submitter; only 18 scorable test submitters overall

**Response:** Partly addressed. The split itself cannot be rebuilt without yet another test-set evaluation.
- **Inference:** Amendment A7/V3 adds a two-stage bootstrap over genera and, within genera, test laboratories, using an extended alias rule that merges "jcvi" with "j craig venter institute", all FDA centres and all LSU units (Section 2.10). It gives similar results: F1 discard penalty 0.170, laboratory-clustered CI 0.081 to 0.243; AFT − rule −0.025 to +0.033; AFT − classifier +0.001 to +0.047 (results/a7/labboot.json).
- **Disclosure, Section 2.5:** with name variants merged, "66% of locked-test isolates came from an institution that also contributed training isolates of the species". Only 948 locked-test and 2,290 external isolates were independent of training in institution, BioProject and SNP cluster (results/a7/statistics_a7.json V1_subsets: 0.657, 948, 2,290).
- **Disclosure, Discussion:** "the locked test of several species comes mainly from one submitter, so the locked test resembles internal validation more than its name suggests".
- **Not changed:** The submitter groups that define the split were not re-normalised. V3 shows one laboratory for Staphylococcus in the locked test. The count of scorable test submitters is not stated.

*Where:* Sections 2.5, 2.10, 3.2, 3.5, 4 (limitations). *Evidence:* results/a7/labboot.json; results/a7/statistics_a7.json (V1_subsets, V3_labboot). *Commit:* e81cefe2c, 64b914afc, 5fa169941. *Claimed status:* limitation.

## R32-2 (MAJOR)

> No multiplicity control in the primary species-cluster inference after A3 (~850 contrasts in results/*.json); headline secondary claims (rule better on independent isolates; hierarchical classifier beats rule at training prevalence) are 5 'supported' out of 80 uncorrected learner-vs-rule S7 contrasts

**Response:**
- **Fixed family:** Amendment A7/W0 defines the eight contrasts that support Abstract or Conclusion statements: F1 and F2 discard penalty (locked and external), F3 AFT − rule, F4 AFT − CLSI 2026 classifier, F5 interval − collapse bAcc with own-tuned configurations, F6 interval − collapse exact EA, F7 determinant-shift simulation, F8 AFT − constant exact EA (external).
- **Verdict rule:** Holm correction runs over this family. "Supported" requires Holm p < 0.05 and an interval that excludes zero (Section 2.10).
- **Result:** Only F7 is supported (Holm p 0.010). The others are not established: F1 Holm p 0.087, F2 0.125, F3 0.867, F4 0.346, F5 0.477, F6 0.477, F8 0.138.
- **The two secondary claims are withdrawn.** Section 3.5 says the earlier rule-better-on-independent-isolates result "rested on the species-cluster bootstrap and on pooling both test sets, and is not established". The hierarchical classifier minus rule at training prevalence (+0.024, CI −0.002 to +0.050) "is one of many learner–rule contrasts examined, so we do not treat it as a finding". Neither appears in the Abstract, Discussion recommendations or Conclusion.

*Where:* Section 2.10; Abstract; Sections 3.2–3.5; Section 4; Section 5. *Evidence:* scripts/a7_statistics.py; results/a7/statistics_a7.json (F; V1 locked_test|all|hier_rule|tprev|v7). *Commit:* e81cefe2c, 77ad438b6, 528e3c53d. *Claimed status:* fixed.

## R32-3 (MAJOR)

> Outcome-dependent switching between primary cluster CI and secondary Holm-Wilcoxon: exact-EA loss on locked test (-0.146, cluster CI -0.252 to +0.006) and deposited-label comparator (+0.020, CI -0.005 to +0.050) reported as findings via Holm p; Abstract states discard cost holds on independent isolates although S5 verdict is 'task level only' (sign-flip p 0.0625)

**Response:** Partly addressed.
- **Done:**
  - Section 2.10 fixes one verdict rule (genus t-interval and Holm over F1–F8). It labels the task-level Wilcoxon/Holm tests and the species-cluster intervals as "secondary and ... anti-conservative".
  - The Abstract no longer claims that the discard cost holds on independent isolates.
  - Section 3.3 now gives the genus-level exact-EA contrast next to the old one: "−0.083 (−0.228 to +0.061)" (F6, Holm p 0.477).
- **Still open:**
  - Section 3.3 para 4 still opens with "with exact EA the difference was −0.146 (8/44 tasks; Holm p < 0.001)".
  - Section 3.5 para 1 still states that the AFT model "was better than the multiclass MIC model (+0.027, Holm p = 0.017) and the classifier trained on deposited labels (+0.020, Holm p = 0.023)" on the strength of the task-level Holm-Wilcoxon p alone.

Some findings are therefore still worded from the secondary test.

*Where:* Section 2.10; Section 3.3 para 4; Section 3.5 para 1; Abstract. *Evidence:* results/a7/statistics_a7.json (F.F6); results/statistics_v2.json. *Commit:* 528e3c53d. *Claimed status:* open.

## R32-4 (MAJOR)

> Train-CV experiments (E1, E2/S3, S4, E5) reuse the aft_xgb configuration selected on the same submitter-grouped folds: winner's-curse optimism favours the 'all'/'interval' arms; S4 shows config choice alone moves interval-collapse from +0.028 to +0.001; E5 bAcc contrast is tautological

**Response:** Partly addressed.
- **Symmetric tuning, done:** Amendment A7/W2 gave each arm the configuration tuned for its own data handling: all records and interval use aft_xgb, exact-only uses abl_aft_drop_censored, collapse uses abl_aft_exactified (Section 2.12). Under that scheme:
  - all − exact-only bAcc: 0.154 (genus CI 0.071 to 0.236);
  - interval − collapse bAcc: +0.015 (−0.008 to +0.038; median +0.000; F5 Holm p 0.477).

  Section 3.3 reports the S4 dependence ("+0.028 and +0.001") and explains that this is why A7 tuned each treatment for its own data.
- **Nested tuning, incomplete:** The registered nested-tuning sensitivity analysis (4 configurations × 2 inner folds) is not finished. results/a7/nested holds 13 task files, and statistics_a7.json W2_nested covers only 10 tasks in 2 genera. Interval − collapse bAcc there was +0.007 (CI −0.074 to +0.088). The manuscript mentions nested tuning in Section 2.12 but does not report it.
- **Other experiments, not done:** E1 (re-censoring), S3 and E5 were not re-run with symmetric tuning. The E5 point (σ tuned on bAcc, so the bAcc contrast is tautological) is not addressed in the text.

*Where:* Section 2.12; Sections 3.2–3.3. *Evidence:* results/a7/sym/; results/a7/nested/; results/a7/statistics_a7.json (W2_sym, W2_nested). *Commit:* 5e20f63b0, 40c614834, 77ad438b6. *Claimed status:* open (nested tuning incomplete).

## R32-5 (MAJOR)

> A5: 'confirmed equivalence elsewhere' rests on 22 tasks/3 species left by an eligibility rule; unreported D14 relaxation (37 tasks, 5 species) loses equivalence (90% CI +0.0004 to +0.0216) and supports H3 (rho 0.33, CI 0.07-0.75); percentile bootstrap over 3 clusters; no power planning

**Response:** Partly addressed.

**Done:** A5 was re-run under the corrected truth (A7/W4; results/a7/a5/statistics_a5.json).
- **Abstract and Conclusion:** neither now claims "confirmed equivalence".
- **Section 3.3:**
  - A5-H1 "could therefore not be tested" (1 eligible cell in 1 task).
  - Registered H2 gives +0.002 (90% CI −0.006 to +0.007; 22 tasks, 3 species).
  - A5-H3 is reported as not shown (ρ = 0.27, CI −0.24 to 0.75).

**Still open:**
- **Fixed in commit 59751c892:** Section 3.3 now reports the D14 relaxation correctly: "the eligible straddling cells, one in each of 4 Escherichia coli tasks, favoured the likelihood (+0.071 on average), and across all 86 included cells the difference rose with the indeterminate share (ρ = 0.34, CI 0.05 to 0.75); these exploratory results come from one species and cannot be generalised". The earlier hard-coded "three" cells no longer appears.
- **Not reported:** the relaxed H2 under the corrected truth (+0.005, 90% CI +0.0002 to +0.0099; 36 tasks, 5 species).
- The registered H2 interval is still a percentile bootstrap over 3 species clusters.
- No power planning is reported.

*Where:* Section 3.3 para 2; Abstract; Section 5. *Evidence:* results/a7/a5/statistics_a5.json; results/a7/a5/cell_level_D14.csv. *Commit:* eec84501d, 528e3c53d, 59751c892. *Claimed status:* open.

## R32-6 (MODERATE)

> Registered E1-H1 outcome (SPLIT; registered EA dose-response opposite to prediction, rho -0.24 to -0.30) is not reported in the manuscript

**Response:** Done (A7/W4). Section 3.3 para 2 now states: "The registered dose–response hypothesis of amendment A3 (E1-H1), that the gain grows with the censored fraction, was contradicted: across task–scenario combinations the gain fell as censoring increased (Spearman ρ = −0.29 for right, −0.30 for left and −0.24 for two-sided censoring; p 0.003 to 0.020)." Section 4 para 2 repeats that "the registered dose–response hypothesis went the other way".

*Where:* Section 3.3 para 2; Section 4 para 2. *Evidence:* results/a3/statistics_a3.json (E1.dose_response); experiments/PREREGISTRATION.md (A7 W4). *Commit:* 528e3c53d. *Claimed status:* fixed.

## R32-7 (MAJOR)

> Breakpoint-straddling mechanism (S2) was formed after E1 results were seen, is near-tautological for the >x->2x collapse, fails the paper's own species-level rule (+0.143, t-CI -0.009 to +0.321, sign-flip p 0.0625), and was not confirmed on real editions, yet heads Section 3.3 and drives a Discussion recommendation

**Response:** Partly addressed.
- **Caveats added to Section 3.3:** It now says the analysis "was post hoc (amendment A4, S2)". It says the result "is partly true by construction: the collapse maps '> x' to 2x ... at the genus level the gain was not established". It says "Real breakpoint revisions did not confirm the mechanism" and "The breakpoint-straddling explanation therefore rests on synthetic re-censoring".
- **Discussion:** para 2 calls it "close to a property of the collapse rule itself; it was never shown on real censoring". The recommendations no longer mention it.
- **Still open:** The mechanism still appears in the heading of Section 3.3 ("its synthetic gain was confined to readings straddling the breakpoint") and in the Abstract. We have not removed it from those positions.

*Where:* Section 3.3 heading and paras 2–3; Abstract; Section 4 paras 2 and 7. *Evidence:* results/a4/statistics_a4.json (S2); results/a7/a5/statistics_a5.json. *Commit:* 528e3c53d, 5fa169941. *Claimed status:* open.

## R32-8 (MODERATE)

> Species-level tools are poorly calibrated: two-stage percentile bootstrap undercovers with 7 unbalanced clusters (reviewer simulation 0.89-0.92 at nominal 0.95); sign-flip p has a floor of 0.0625 with 5 species and loses resolution when a species difference is exactly 0 (C. jejuni); verdicts contradict the reported t-intervals

**Response:** Partly addressed.
- **Done:** Amendment A7/W0 replaced the primary tool with a t-interval over six genus means (Campylobacter merged). Section 2.10 states that the earlier two-stage bootstrap "under-covers with this few clusters". It states that the sign-flip "cannot give p below 0.031" with six genera. Sign-flip and wild cluster bootstrap p-values (Webb weights) are reported only as sensitivity analyses.
- **Still open:**
  - Table 4 still prints species-cluster percentile intervals with "supported" verdicts (24 rows; tables/Table4_amendment_A3.md unchanged since 87511a753).
  - Sections 3.3–3.7 still quote species-cluster intervals and species-level sign-flip p-values (0.062, 0.016, 0.031).

Verdicts derived from the old tool therefore remain in the paper.

*Where:* Section 2.10; Table 4; Sections 3.3–3.7. *Evidence:* scripts/a7_statistics.py; results/a7/statistics_a7.json; tables/Table4_amendment_A3.md. *Commit:* e81cefe2c, fd1976b49, 77ad438b6. *Claimed status:* open.

## R32-9 (MODERATE)

> Estimand changed from registered median to task-weighted mean after results (A3); E. coli+K. pneumoniae = 35/53 tasks; species-weighted discard cost 0.144 vs 0.187; independent-subset rule advantage -0.056 unweighted vs -0.033 isolate-weighted, median -0.016, 14/47 tasks with <10 isolates of one class

**Response:**
- **Registration:** The mean-vs-median switch is listed among the reasons for amendment A7 ("Why", item viii). A7/W0 registers the new estimand: the mean over genera of genus-mean task differences (equal weight per genus), with the median over tasks always reported alongside.
- **Discard penalty:** on the locked test it is now 0.170 as a mean of genus means, with a median over tasks of 0.165. Section 3.2 also gives the task-weighted mean from Table 3 (0.187; 0.189 under the corrected truth in statistics_a7.json).
- **Independent-subset rule advantage:** −0.046 genus-weighted with a median of −0.020. It is called not established, and the corresponding claim was withdrawn (Section 3.5).
- **Not reported:** isolate-weighted estimates, and the small-task sensitivity.

*Where:* Section 2.10; Sections 3.2, 3.5. *Evidence:* experiments/PREREGISTRATION.md (A7 W0, W4); results/a7/statistics_a7.json (F.F1; V1). *Commit:* e81cefe2c, 5fa169941, 528e3c53d. *Claimed status:* fixed.

## R32-10 (MODERATE)

> E9/S1b uses determinant family (155) as unit, unlike A6 (task), ignoring within-task dependence; means dominated by unidentified estimates; the 'about two dilutions' figure comes from simulations whose truth is generated by interval fits, while the model-agnostic T2 test gives a collapse bias whose species t-CI includes 0

**Response:** Partly addressed.
- **Headline estimate, done:** The Abstract, Discussion and Conclusion now take the determinant-shift figure from A7/W3. That simulation's truth comes from no fit, its unit is the task, and it uses genus-level inference. In families with at least half of carriers right-censored (50 tasks), collapse bias was −2.44 (CI −3.25 to −1.64), interval bias +0.10 (−0.54 to +0.75), and the absolute-error contrast 1.46 (0.88 to 2.03; Holm p 0.010). T2 is reported as not showing an interval advantage (+0.14, CI −0.48 to +0.76).
- **Still open:** Section 3.4 para 2 still reports the E9/S1b real-data means over 155 families (−2.78, species-level sign-flip p 0.016). It still contains the sentence "We therefore read the size of the collapse bias from the simulations, about two dilutions where carriers are mostly right-censored", which refers to the S1 simulation whose truth is an interval fit. The family-level analysis has not been re-expressed with task as the unit.

*Where:* Section 3.4 paras 1–3; Abstract; Section 5. *Evidence:* results/a7/statistics_a7.json (W3; F.F7); results/a4/statistics_a4.json (S1b); results/a6/statistics_a6.json (T2). *Commit:* 7e9f258a0, 528e3c53d. *Claimed status:* open.

## R32-11 (MODERATE)

> Forking-path cascade: six amendments, four triggered by a failed internal novelty gate, produced the analyses that carry the title; the title and Abstract present these post hoc training-CV results as established findings

**Response:**
- **Title:** It is now neutral: "... an exploratory re-analysis".
- **Abstract:** It states that "the registered hypotheses on the censored likelihood and on breakpoint editions were not supported, both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards". Under Holm correction it reports each claim as not established, except the simulation contrast F7. It ends with "these are hypotheses for confirmation on independent data".
- **Section 2.11:** It states that amendments A1, A3 and A4 were also motivated by the internal benchmark (novelty gate). It states that the analyses carrying the title "were therefore added after the registered hypotheses ... had not been supported".

The cascade itself cannot be undone. Its presentation now matches what it is.

*Where:* Title; Abstract; Section 1 last paragraph; Section 2.11; Section 5. *Evidence:* manuscript/rendered/manuscript.md; experiments/PREREGISTRATION.md (A1–A7). *Commit:* 5fa169941, 528e3c53d, de82003d6. *Claimed status:* fixed.

## R32-12 (MODERATE)

> S3 decomposition is sequential and order-dependent; the '74% from losing isolates beyond the panel' also contains class-balance (~0.06) and label-type effects; 'laboratory mix none' holds only for bAcc (interval-EA composition -0.010, CI -0.024 to -0.001, sign-flip p 0.016)

**Response:** Partly addressed.
- **Done:** The "74% from losing isolates beyond the panel" statement is gone. Section 3.2 now reports the class-balance part explicitly, using A7/W1: 24 tasks that lost susceptible readings carry 50% of the penalty, 8 near-single-class tasks carry 26%, and 21 tasks that lost non-susceptible readings carry 25%. The penalty follows |Δ NS share| (ρ = 0.42) more than its direction (ρ = 0.19). The size-and-ratio-matched remainder is 0.098.
- **Still open:** The text does not state that the decomposition is sequential and order-dependent. It still says that matching submitter counts "changed nothing (−0.001 ...)" without giving the interval-EA composition effect.

*Where:* Section 3.2 para 2; Section 4 para 1; Section 5. *Evidence:* results/a7/w1_discard_direction.csv; results/a7/statistics_a7.json (W1); results/a4/statistics_a4.json (S3). *Commit:* 40c614834, 528e3c53d. *Claimed status:* open.

## R32-13 (MINOR)

> RQ1 audit CI resamples records (D9) yet is still printed as a 95% CI in main text; needs a submitter- or isolate-cluster bootstrap or should be removed

**Response:** Not addressed. Section 3.1 still reads "2.8% disagreed (95% CI 2.7%–2.8%, records resampled; Deviation D9)".

*Where:* Section 3.1 para 2. *Evidence:* scripts/audit_rq1.py; manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.

## R32-14 (MINOR)

> Independent subset size 3,334 is pooled over locked and external sets; denominators in results (7,926/3,135) differ from the text (7,924/3,126); per-set and per-task counts are not reported

**Response:** Partly addressed.
- **Done:** Under the extended alias rule of A7/V3, Section 2.5 and Section 3.5 report the independent subsets per set: 948 locked-test and 2,290 external isolates. The denominators in results/a7/rescore_subsets.json (n_locked 7,924, n_external 3,126) match the text.
- **Not done:** Per-task counts of the independent subsets are not reported in the manuscript or in the Supplement.

*Where:* Section 2.5; Section 3.5 para 1. *Evidence:* results/a7/rescore_subsets.json; results/a7/statistics_a7.json (V1_subsets). *Commit:* c508ce774, 5fa169941. *Claimed status:* open.

## R32-15 (MINOR)

> 'Averaged over scenarios' is wrong: +0.109, +0.063 and +0.002 are single-scenario estimates (both 40%, right 25%, left 25%)

**Response:** Not addressed. Section 3.3 para 2 still opens with "Averaged over scenarios, the interval likelihood improved bAcc ... (+0.109 at 40% ...) ... (+0.063 at 25%) ... (+0.002)".

*Where:* Section 3.3 para 2. *Evidence:* results/a3/e1_contrasts.csv. *Commit:* none. *Claimed status:* open.

## R32-16 (MINOR)

> Non-inferiority estimand changed from the registered one-sided 97.5% CI of the median (Holm-adjusted) to a species-cluster CI of the mean without a deviation entry; NI fails at the training-prevalence threshold, so the operating point used for the claim should be fixed in advance

**Response:** Not addressed. experiments/PREREGISTRATION.md has no deviation entry for the non-inferiority estimand (D1–D14 and A7 do not cover it). Section 3.5 still reports non-inferiority with a "species-cluster interval of the mean difference −0.002 to +0.032". It does say that non-inferiority was not shown at the training-prevalence threshold (−0.032, CI −0.085 to +0.001). The F4 genus-level contrast (+0.020, CI −0.004 to +0.045, Holm p 0.346) is reported, but it is not framed as a non-inferiority test at a pre-fixed operating point.

*Where:* Section 3.5 para 1; Section 2.10. *Evidence:* experiments/PREREGISTRATION.md (section 9; D-list); results/statistics_v2.json; results/a7/statistics_a7.json (F.F4). *Commit:* none. *Claimed status:* open.

## R32-17 (MINOR)

> Holm family RQ4 includes the trivially significant majority comparator; SHAP from seed 0 only; no head-to-head comparison with external published tools (ResFinder/published MIC models) on these data

**Response:** Not addressed.
- **RQ4 family:** It is unchanged, as registered.
- **SHAP:** It still uses seed 0 only (Section 2.12).
- **External tools:** No ResFinder or published MIC model was run on these data. Re-genotyping with other callers was out of scope for A7, and v7 does not list this gap as a limitation.

*Where:* Sections 2.10, 3.5, 3.8. *Evidence:* manuscript/rendered/manuscript.md. *Commit:* none. *Claimed status:* open.
