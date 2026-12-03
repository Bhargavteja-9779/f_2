# Response to Reviewer R42 (competing researcher)

Manuscript version answered: v7 after the cycle-4 author-mode commits 8662c396d (R45-1, D16), 02b5421d3 (R45-2), a17f8ae3b (R44-2, D17) and db2a72919 (reframing). Quotations are from manuscript/rendered/manuscript.md, which is rendered into manuscript/Final_Manuscript.pdf (checked with pdftotext). Numbers are quoted from the current text or from the results files named; no new experiments were run for this response.

Claimed status (for the independent verifier; the authors do not close issues): fixed 2, limitation 7, open 2.

## R42-1 (MAJOR)

> F7, the only contrast that survives Holm, mostly reflects the chosen 0-10 dilution shift prior: collapse-minus-interval MAE is 0.27 dilutions for shifts <=4 and 2.6 for shifts >=6; 94% of simulated families fall in the >=50% right-censored stratum against 54% of real families

**Response:** We agree, and the manuscript now says so wherever F7 appears, but the requested re-run with an empirical shift distribution or a swept maximum shift was not done. Sec 3.4 reports the regime and the dependence on shift size: "208 of the 221 simulated families (94%) had at least half of their carriers right-censored, against 83 of 155 real families (54%)"; "The collapse–interval gap in absolute error also depends on the chosen shift range: it was 0.27 dilutions for shifts up to four and 2.60 for shifts of six or more, with collapse biases of −0.53 and −4.21". The section title is now "collapsing censored MICs understated determinant shifts by an amount set by the simulated shift sizes". The Abstract gives the 94% vs 54% comparison, and the Discussion repeats the 0.27/2.60 gap and states that "the size of the collapse bias on real public data is therefore unknown". The binned values come from a descriptive re-analysis of existing W3 output (scripts/a7_r45_descriptives.py), not from a new design.

*Where:* Abstract; Sec 3.4 para 1; Sec 4 para 3 and limitations ("The determinant-shift simulations were designed by us, W3 after two earlier designs, and their results depend on the chosen shift distribution, which censored carriers more heavily than the real data"). *Evidence:* results/a7/r45_descriptives.json (W3band, W3regime); results/a7/w3_family_level.csv; commit db2a72919. *Claimed status:* limitation. Remaining: no empirically grounded shift prior and no F7 curve over maximum shift.

## R42-2 (MAJOR)

> The interval likelihood's near-zero W3 bias (+0.10) averages out errors that depend on shift size (+0.89 at shifts 5-6, -0.54 at 9-10); describing it as close to the complete-data estimate overstates its accuracy

**Response:** Done as requested for shift size. Sec 3.4: "That near-zero mean averages shift-dependent errors of opposite sign: over all family–replicates, the interval likelihood's bias was +0.17 dilutions for generating shifts up to four, +0.45 for five or six, +0.25 for seven or eight and −0.71 for nine or ten (means of genus means of task means)". The phrase "close to the complete-data estimate" no longer appears in the manuscript (checked by text search). The Discussion says: "The interval likelihood's near-zero mean bias averaged errors of opposite sign". Our values differ from the reviewer's replicate-level values (+0.57, +0.89 ...) because they are means of genus means over different bins. Bias by censoring share is given only as the ≥50% right-censored stratum; no finer split (for example >90%) is reported.

*Where:* Sec 3.4 para 1; Sec 4 para 3. *Evidence:* results/a7/r45_descriptives.json (W3band.*.bias_interval); commit db2a72919. *Claimed status:* fixed.

## R42-3 (MAJOR)

> The synthetic re-censoring (E1, S2/W4) fits interval and collapse with the same configuration, tuned for the AFT on real data (a3_traincv best(task,'aft_xgb')), yet the Introduction says each treatment was tuned for its own data; S4 already showed that a shared configuration changes the gain (+0.028 vs +0.001)

**Response:** The incorrect Introduction statement is corrected. It now reads "a controlled re-censoring experiment, in which the interval likelihood and the collapse were both fitted with the configuration tuned for the AFT model on the real training data". Sec 2.12 (A7 paragraph) says the own-tuning change "did not extend to two earlier analyses: the synthetic re-censoring of E1 (and its re-analysis S2 ...) still fits the interval likelihood and the collapse with the configuration tuned for the AFT model on the real training data (scripts/a3_traincv.py)". Sec 3.3 reports the S4 sensitivity, "a shared configuration changed the likelihood's bAcc gain from +0.028 ... to +0.001 ... so the synthetic gains below may partly reflect tuning", and ends with "the synthetic re-censoring was not repeated with own-tuned configurations". The Figure 3A legend says the same. The requested re-run with each arm tuned on its own synthetically censored folds was not done.

*Where:* Sec 1 last paragraph; Sec 2.12; Sec 3.3 para 2; Figure 3 legend; Sec 4 para 2. *Evidence:* scripts/a3_traincv.py; results/a7/w4_s2.json; commit db2a72919. *Claimed status:* limitation. Remaining: own-tuned or nested-tuned E1/S2 re-run.

## R42-4 (MAJOR)

> F7 uses a t-test and Holm correction on simulator output; the 'supported' verdict is a property of the designer's prior and replicate count, not evidence about populations, and should not sit in the same inferential family as the empirical contrasts

**Response:** We kept F7 in the family because amendment A7 registered it there; removing it after the results would be a further deviation. Its meaning is now stated everywhere it appears. Sec 2.10: "F7 is kept in the family as registered, but a significance test over simulation replicates measures the simulation design (the chosen shift distribution and the number of replicates), not an effect in any population, so its Holm-adjusted p is not evidence about real data and is not used to support any recommendation". The same caveat is in the Table 8 caption, Sec 3.4 ("this p-value describes the design rather than an effect in any population") and Sec 4 ("The registered test of the simulation contrast (F7) measures the simulation design"). The Abstract no longer reports a p-value for the simulation.

*Where:* Sec 2.10; Sec 3.4; Sec 4; Table 8 caption; Abstract. *Evidence:* tables/Table8_amendment_A7.md; commit db2a72919. *Claimed status:* limitation. Remaining: F7 still carries a "supported" verdict in Table 8.

## R42-5 (MAJOR)

> The discard penalty mainly reflects bAcc on degenerate exact-only training sets (near single-class sets score 0.5 by construction). E2 also fitted the exact-only arm with the configuration tuned on all records. 'Keep censored records' therefore says little more than 'do not discard about 78% of determinate category labels'

**Response:** Partly addressed. On the configuration point, F1/F2 and the W2 cross-validation now tune each arm for its own data, giving 0.154 bAcc (CI 0.071 to 0.236) in CV. Sec 3.2 also states that the E2/S3 decomposition still uses the shared configuration and the superseded truth, and that the 0.039 difference this makes "is of the same order as the whole size component ... so the share attributed to size is not identified". On degeneracy, Sec 3.2 now says: "Many exact-only fits were nearly degenerate: in 22 of 53 tasks at least one exact-only training fold held fewer than ten records of one category (60 of 252 folds ...), and a model trained on one category scores a bAcc of one half by construction, so much of the penalty may reflect the loss of determinate category labels rather than anything specific to modelling censoring". The "keep censored records" recommendation was removed (Sec 4 last paragraph: "Three hypotheses follow ..."; Abstract and Conclusion). Not done: an exact-only arm with class reweighting, and a binary classifier trained only on exact-record categories.

*Where:* Sec 3.2 paras 1–2; Sec 4 paras 1 and 7; Abstract; Conclusion. *Evidence:* results/a7/statistics_a7.json (W1, W2_sym); results/a7/w1_discard_direction.csv; commit db2a72919. *Claimed status:* limitation. Remaining: reweighted exact-only arm and exact-only classifier.

## R42-6 (MODERATE)

> AFT parity with the binary classifier depends on the threshold: +0.020 at 0.5 (an unweighted classifier on imbalanced data, scored by bAcc) but -0.035 [-0.076,+0.006] at the training-prevalence threshold under the corrected truth. The Discussion quotes only +0.020

**Response:** Both thresholds are now reported. Sec 3.2: "at the training-prevalence threshold the difference was −0.035 (CI −0.076 to +0.006)". Discussion para 1: "Against that classifier no difference was detected (+0.020; 90% CI +0.001 to +0.040, crossing the +0.02 margin), and at the training-prevalence threshold the point estimate favoured the classifier (−0.035)". Sec 2.8 states that classifiers were unweighted. No weighted classifier was fitted. Sec 3.5 gives a second prevalence-threshold value for the same contrast in the non-inferiority sentence (−0.032, CI −0.085 to +0.001). That value comes from a different source (A4 S7 versus A7 V1), and the text does not reconcile the two.

*Where:* Sec 3.2; Sec 4 para 1; Sec 3.5. *Evidence:* results/a7/statistics_a7.json (V1 locked_test_all_aft_binary_tprev_v7); commit db2a72919. *Claimed status:* fixed.

## R42-7 (MODERATE)

> On the locked test under the corrected truth, AFT minus collapse is +0.013 [0.000,+0.025]. The confirmatory family F5 uses training CV instead, and the family was fixed after results had been seen

**Response:** Both are now reported. Sec 3.3 gives the locked-test contrast, "the same AFT loss fitted to collapsed values gave +0.013 (CI +0.0002 to +0.025)", next to the external-set values and F5. Sec 2.10 says the family was fixed "after the results of all but F7 had been seen at task or species-cluster level". The manuscript does not give an explicit reason for preferring a training-CV contrast (F5) over the locked-test contrast in the family. Sec 2.10 only describes F5 as "each tuned for its own data".

*Where:* Sec 2.10; Sec 3.3 para 1; Table 3; Table 8. *Evidence:* results/a7/main_v7.json; tables/Table8_amendment_A7.md. *Claimed status:* limitation. Remaining: explicit rationale for F5.

## R42-8 (MODERATE)

> The registered RQ2b decision rule accepted either bAcc or interval-aware EA. Interval-aware EA counts any prediction beyond a censoring limit as agreeing, which favours models that extrapolate

**Response:** Sec 2.9 now states the leniency: "so any prediction beyond a censoring limit agrees with a censored reading". Sec 3.3 says: "The registered decision rule accepted either bAcc or interval-aware EA, so RQ2b was formally met in the registered analysis on the superseded truth; given the genus-level interval that includes zero and the opposite result on exact MICs, we do not read it as support for the censored likelihood". The Introduction and Abstract say that the registered hypothesis on the censored likelihood "(RQ2b, on balanced accuracy)" was not supported. The reviewer asked us to drop "formally met", and that wording remains in Sec 3.3.

*Where:* Sec 2.9; Sec 3.3 para 5; Sec 1; Abstract. *Evidence:* manuscript/rendered/manuscript.md. *Claimed status:* limitation.

## R42-9 (MODERATE)

> The rule comparator was re-coded after the test results were seen and covers only training codings; no rule tuned on training data with equal effort was reported

**Response:** The test-informed revision is disclosed (Sec 2.11: "a test-informed comparator"). Sec 3.5 reports the rule under three codings on training data (mean bAcc 0.874, 0.838, 0.829). No rule coding was selected by training CV with a tuning budget equal to the learners'. The manuscript does not discuss this lack of equal tuning effort.

*Where:* Sec 2.7; Sec 2.11; Sec 3.5 last sentences. *Evidence:* src/bpdrift/rules.py; results/a4 (S6). *Claimed status:* open. Remaining: training-CV selection among rule codings, or an explicit statement of the asymmetry.

## R42-10 (MINOR)

> Aggregation levels are mixed: biases are genus means, MAEs (1.10/2.69/3.48) are task means; the S2 indeterminate stratum has 25 tasks, not the 32 stated

**Response:** Not fixed. Sec 3.4 still gives "Mean absolute errors were 1.10, 2.69 and 3.48 dilutions" without naming the aggregation level, next to genus-mean biases. Sec 3.3 still says "Recomputed under the corrected truth of amendment A7 (32 tasks in 5 genera ...), where the limit left censored readings on both sides ... +0.119". results/a7/w4_s2.json gives n_tasks = 25 for the indeterminate stratum (32 for the determinate stratum). The Figure 3A title also says 32 tasks.

*Where:* Sec 3.3 para 2; Sec 3.4 para 1. *Evidence:* results/a7/w4_s2.json (indeterminate.bacc.n_tasks = 25). *Claimed status:* open.

## R42-11 (MINOR)

> The oracle is the additive linear-Gaussian projection, which shares its model form with the interval estimator, so the comparison is still partly home turf

**Response:** Disclosed but not changed. Sec 3.4: "the reference ('oracle') is the additive fit of the same design to the complete simulated MICs, which is the quantity the linear interval model estimates". Sec 2.12 describes the sub-additive generating process. No non-additive oracle or estimator was evaluated.

*Where:* Sec 2.12 (A7); Sec 3.4 para 1. *Evidence:* scripts/a7_e9_sim.py. *Claimed status:* limitation.
