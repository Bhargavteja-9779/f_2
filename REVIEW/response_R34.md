# Response to Reviewer R34

Manuscript version answered: v7 (manuscript/source/manuscript.md; numbers from manuscript/rendered/manuscript.md; HEAD 77ad438b6). The review was written against v6 (manuscript/source/manuscript_v6.md). Relevant changes are in amendment A7, which was registered before any A7 run (experiments/PREREGISTRATION.md, commit e81cefe2c). It covers:
- V1, the binary truth fix (f378ae254, c508ce774);
- W0, genus-level inference with Holm correction over F1–F8 (scripts/a7_statistics.py; results/a7/statistics_a7.json);
- W1, the direction of the discard penalty;
- W2, symmetric own-tuned configurations;
- W3, a non-circular determinant simulation (5e20f63b0, 7e9f258a0);
- W4, the A5 re-run (eec84501d);
- the v7 text (5fa169941, 528e3c53d, eec84501d, de82003d6, 77ad438b6).

Thank you for this review. Your point on simulation circularity (R34-1) directly shaped amendment A7/W3, and your point on sign-flip floors (R34-3) shaped W0. Two caveats apply to every answer below:
- **Tables and figures were not regenerated for v7.** The last commits touching tables/ and figures/ predate v6, so Figure 3 and Table 4 still show the v6-era (species-cluster) quantities. The v7 numbers are in the text only.
- **Some items cannot be fixed with the data at hand.** No new independent data set was available, and nested tuning is incomplete.

Claimed status (for the independent verifier): fixed 6, limitation 2, open 0.

## R34-1 (MAJOR)

> A4/S1 and A6/T1 determinant-shift simulations are circular: data generated from an interval-Gaussian linear model (ridge interval fit + normal/logistic/t residuals) and estimated by the same family, so near-zero interval bias is built in; T1 perturbs only residual tails, never the mean/link; true shifts clipped to [0,8] so collapse can only understate. Headline 'understated by ~2 dilutions / interval unbiased' not evidence likelihood is needed; only real-MIC test (T2) is inconclusive.

**Response:** We agree and added a simulation whose truth comes from no fitted model (A7/W3, scripts/a7_e9_sim.py). It works as follows:
- Family shifts were drawn uniformly from 0–10 dilutions and not clipped.
- Submitter offsets were drawn from N(0,1).
- Effects were combined sub-additively (the largest shift plus half of the others), so the mean structure is misspecified for the additive estimators.
- Residuals were resampled from exactly measured training MICs around submitter × genotype means.
- The reference was the additive "oracle" fitted to the complete, uncensored simulated MICs.

The simulation covered 221 families in 53 tasks with 20 replicates. In the 208 families with at least half of their carriers right-censored (50 tasks), the results were:

| Fit | Bias (dilutions) | 95% CI | Mean absolute error |
|---|---|---|---|
| Collapse | −2.44 | −3.25 to −1.64 | 2.69 |
| Exact records only | −3.40 | — | 3.48 |
| Interval likelihood | +0.10 | −0.54 to +0.75 | 1.10 |

The interval likelihood's absolute error was smaller by 1.46 dilutions (genus-level CI 0.88 to 2.03; Holm p 0.010; F7). This is the only contrast in the F family that is supported.

The text no longer calls the interval estimator "unbiased" on the basis of S1/T1. Section 3.4 says the S1 simulation "favours the interval model by construction". It also says that on real re-censored exact MICs (A6/T2) the advantage was not shown (+0.14, CI −0.48 to +0.76), and that the size of the advantage on real data is therefore unknown (Abstract; Section 4 para 3).

Remaining caveat: the W3 estimand is still an additive linear shift, and the estimators are still Gaussian-likelihood linear fits.

*Where:* Abstract; Section 2.12 (A7 paragraph); Section 3.4 paras 1 and 3; Section 4 para 3; Section 5. *Evidence:* results/a7/statistics_a7.json (W3; F.F7); results/a7/w3/; results/a7/w3_family_level.csv; scripts/a7_e9_sim.py. *Commit:* e81cefe2c, 5e20f63b0, 7e9f258a0, 40c614834, 528e3c53d. *Claimed status:* fixed.

## R34-2 (MAJOR)

> Breakpoint-straddling explanation (central to 3.3) rests entirely on synthetic re-censoring. Registered real-edition test (A5) had 0 eligible straddling cells; exploratory relaxation is 3 Escherichia coli cells dominated by a single +0.236 task; real data median 0.1% indeterminate. The 'when the likelihood helps' claim is unfalsified on real data.

**Response:** We agree, and we cannot test this on real data without a new data set. A5 was re-run under the corrected truth (A7/W4; results/a7/a5/statistics_a5.json):
- Only 11 of 127 cells had at least 5% indeterminate training records.
- Only 1 of these, in 1 task, met the registered eligibility rule, so A5-H1 remains untestable.
- A5-H2 (equivalence where readings were determinate) was shown: +0.002, 90% CI −0.006 to +0.007.
- A5-H3 was not supported (ρ 0.27, CI −0.24 to 0.75).

Section 3.3 now says explicitly:
- "The breakpoint-straddling explanation therefore rests on synthetic re-censoring."
- The mechanism is "partly true by construction".
- At the genus level the gain is not established.

The Abstract says the gain "was confined to readings straddling the breakpoint, a situation that is rare in these data". The claim is presented as a hypothesis, not as a demonstrated real-data mechanism.

There is a remaining inconsistency. The text describes "three eligible straddling cells … (+0.071)", but the D14 block of the re-run file reports 4 cells in 4 tasks with mean +0.071. The text count needs correction.

*Where:* Abstract; Section 3.3 para 2; Section 4 para 2. *Evidence:* results/a7/a5/statistics_a5.json; results/a7/a5/cell_level.csv. *Commit:* eec84501d, 528e3c53d. *Claimed status:* limitation.

## R34-3 (MAJOR)

> Species-level sign-flip 'p-values' are at/above the floor of a 5-7 cluster sign test (5 sp min p=0.0625, 6 sp=0.03125). The straddling gain p=0.062 IS the 5-species floor and is formally non-significant yet cited as mechanism support; many headline p=0.031 are the 6-species floor. S1 bootstrap/Wilcoxon also treat 221 correlated within-task families as independent (p=1e-37): pseudo-replication.

**Response:** Amendment A7/W0 replaced the inference. Section 2.10 now specifies:
- Genera are the independent units (six genera, Campylobacter merged).
- The effect is the mean of genus means, with a t-interval over 5 df.
- Holm correction is applied over the fixed family F1–F8.
- "Supported" requires Holm p < 0.05 and an interval that excludes zero.

The text states that "with six genera an exact sign-flip test cannot give p below 0.031". Sign-flip and wild-cluster-bootstrap p-values are reported only as sensitivity analyses. Under this rule, 7 of 8 contrasts are "not established" and only F7 is supported. For the straddling gain, Section 3.3 now adds "at the genus level the gain was not established". The W3 simulation is analysed with tasks within genera as units, not families: the 1e-37 Wilcoxon on families is gone from the text, and S1 is reported descriptively.

Residue: some legacy species-level sign-flip p-values remain in the text as descriptors (3.3: p 0.062; 3.4: p 0.016 and p 0.031). None of them is used to call an effect supported.

*Where:* Section 2.10; Sections 3.2–3.5; Abstract. *Evidence:* results/a7/statistics_a7.json (F, signflip_min_attainable_p, holm_p, text_verdict); scripts/a7_statistics.py. *Commit:* e81cefe2c, fd1976b49, 77ad438b6, 5fa169941. *Claimed status:* fixed.

## R34-4 (MODERATE)

> Discard-penalty decomposition inflated by class degeneracy: ~21% of exact-only CV folds are effectively one-class (NS prevalence <5% or >95%) and ~34% score bAcc<=0.55 (chance). Dropping right-censored records deterministically removes the resistant class, so the 0.187-0.209 penalty is partly definitional, not 'information beyond number/lab'. Marginal S/NS matching does not restore the missing high-MIC exemplars.

**Response:** Amendment A7/W1 split the penalty by how the exact-only training set changed (results/a7/w1_discard_direction.csv; statistics W1):

| Change in exact-only set | Tasks | Mean penalty | Share of positive penalty |
|---|---|---|---|
| Lost susceptible readings | 24 | 0.190 | 50% |
| Nearly single-class (minority <5%) | 8 | 0.284 | 26% |
| Lost non-susceptible readings | 21 | — | 25% |

The penalty followed the size of the shift in category balance (Spearman ρ 0.42) rather than its direction (ρ 0.19).

Section 3.2 is now titled "… mostly by unbalancing the training categories". It reports these figures and removes the earlier "information beyond number/lab" and "lose resistant isolates selectively" readings. It keeps the matched-subsample result (0.098, CI 0.030 to 0.131) as an unexplained residual and says only that it "may reflect the genotypes of isolates whose MICs lie off the panel". The Discussion says the relevant comparator is a classifier trained on all isolates (+0.020).

The fold-level percentages you cite (one-class 21%, chance 34%) are not themselves quoted.

*Where:* Section 3.2 heading and para 2; Section 4 para 1; Abstract; Section 5. *Evidence:* results/a7/w1_discard_direction.csv; results/a7/statistics_a7.json (W1, W2_sym). *Commit:* fd1976b49, 528e3c53d. *Claimed status:* fixed.

## R34-5 (MODERATE)

> Rule-vs-learner comparison is test-informed and operating-point-dependent. The 'winning' AMRFinderPlus rule was revised AFTER first-run test results (intrinsic genes removed, drug keys rewritten); learners scored at fixed 0.5 threshold while at a train-prevalence threshold the hierarchical classifier beats the rule (+0.028). 'No learner beat the rule' overstated.

**Response:** The heading and Abstract now read "No learner was shown to differ from the AMRFinderPlus rule". Section 2.11 and Section 4 para 4 call the rule a test-informed comparator. Section 3.5 reports the following:
- The operating-point dependence: the hierarchical classifier exceeded the rule by +0.028 at the training-prevalence threshold, and by +0.024 (CI −0.002 to +0.050) at the genus level under the corrected truth.
- The AFT model minus the rule on 948 independent locked-test isolates: −0.046 (CI −0.080 to −0.011).
- The coding sensitivity on training data: 0.874 / 0.838 / 0.829.

F3 (AFT − rule) is −0.002 (CI −0.030 to +0.026; Holm p 0.867).

*Where:* Section 3.5 heading and paras 1–2; Section 2.11; Section 4 para 4; Abstract. *Evidence:* results/a7/statistics_a7.json (F.F3; V1 hier_rule|tprev|v7; V1 locked_test|independent); results/a4/statistics_a4.json (S6). *Commit:* 528e3c53d, 77ad438b6. *Claimed status:* fixed.

## R34-6 (MODERATE)

> E1 re-censoring is engineered: synthetic panel limits set from training quantiles and deliberately placed across the CLSI 2026 breakpoint; +0.143 gain is the mechanical cost of collapse mislabeling by construction. Nominal vs realised censoring fractions decoupled (22% realised at nominal right-25%). Demonstration, not evidence the regime arises in public data.

**Response:** Section 3.3 now says the following:
- "The nominal fractions are only labels." The realised censored share was 22% at nominal right 25% and 58% at nominal two-sided 40%.
- The straddling gain "is partly true by construction: the collapse maps '> x' to 2x, and when 2x does not exceed the breakpoint it turns a possibly resistant isolate into a susceptible training label".
- On real data such readings are rare (median 0.1%; mean 3.4%; ≥5% in 5 of 53 tasks).
- The gain is not established at the genus level.

The Abstract presents the regime as "rare in these data". Figure 3A still uses nominal x-axis labels (see R36-15).

*Where:* Section 3.3 para 2; Abstract; Section 4 para 2. *Evidence:* results/a3/statistics_a3.json; results/a4/statistics_a4.json (S2). *Commit:* 528e3c53d. *Claimed status:* fixed.

## R34-7 (MODERATE)

> Central analyses (controlled re-censoring, size-matched control, determinant shifts) were added after registered RQ2/RQ3 failed on test sets AND after an internal journal-fit benchmark rated earlier versions low; both test sets evaluated before the corrected re-analysis; 2730 logged test accesses and some pre-A4 re-scorings unlogged. Garden-of-forking-paths/HARKing risk pervades the narrative despite candor.

**Response:** This history cannot be undone, so v7 presents the whole study as exploratory:
- **Title:** "… an exploratory re-analysis".
- **Abstract:** "The study is exploratory: the registered hypotheses … were not supported, both test sets had been evaluated before errors were corrected, and the analyses reported here were added afterwards."
- **Introduction, last paragraph, and Section 5:** every finding is called "a hypothesis for confirmation on independent data".
- **Section 2.11:** keeps the internal-benchmark motivation and the unlogged pre-A4 re-scorings, and updates the access count to 2,838.

*Where:* Title; Abstract; Section 1 last para; Section 2.11; Section 4 limitations; Section 5. *Evidence:* experiments/PREREGISTRATION.md (A7 "Why"); results/test_access_log.csv. *Commit:* 5fa169941, 528e3c53d. *Claimed status:* limitation.

## R34-8 (MINOR)

> Real-data determinant-shift means (-2.78 collapse-minus-interval) are inflated by non-identified interval estimates beyond the panel (31/155 exceed 8 dilutions, largest 18.7) and reported next to the simulation as if comparable; these should be presented only as lower bounds, not magnitudes.

**Response:** Section 3.4 para 2 now says that the real-data means "are larger than the simulated bias because 31 of the 155 interval estimates exceeded eight dilutions (largest 18.7), beyond anything a panel measures and beyond the range of the simulation". It continues: "we therefore read the size of the collapse bias from the simulations … and treat individual interval estimates above the panel as 'at least several dilutions' rather than as point values". The ridge-penalised real-data difference (−1.41) is given alongside. The Abstract, Section 4 para 3 and the Recommendations say that determinant effects from collapsed or exact-only MICs "should be read as lower bounds".

Figure 3C, which is unchanged, still plots the unbounded real-data values (see R35-7).

*Where:* Section 3.4 para 2; Section 4 paras 3 and 7; Abstract. *Evidence:* results/a3/e9/; results/a4/statistics_a4.json (S1b). *Commit:* 528e3c53d. *Claimed status:* fixed.
