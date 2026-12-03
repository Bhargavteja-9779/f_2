# Review R42 (competing researcher)

## Summary of claims
The paper links NCBI antibiograms to AMRFinderPlus genotypes and covers 53 tasks in 6 genera. It claims: (1) discarding censored MICs costs about 0.17 bAcc, which is not established after Holm correction; (2) an interval likelihood does not change bAcc compared with collapse (+0.015) and lowers exact EA; (3) collapse understates determinant shifts, the only contrast that survives Holm (F7, 1.46 dilutions); (4) no learner differs from an AMRFinderPlus rule.

## Overall assessment
The text numbers I checked match results/a7/statistics_a7.json (F1–F8, W2, W3, W4). The problem is that the one "supported" result, and the synthetic re-censoring result that is described as mechanism, come from simulation design and tuning choices rather than from the data. The paper is heavily hedged, but its headline recommendation about determinant effects rests on F7. Recommendation: Major revision, bordering on Reject.

## Issues
**R42-1 MAJOR: F7 effect size is set by the shift prior.** Location: Sec 3.4, Table 8, scripts/a7_e9_sim.py (beta ~ U{0..10}). Evidence: REVIEW/r42_controls/c1_w3_by_beta.py. The collapse MAE minus interval MAE is 0.27 dilutions (genus mean) for beta ≤4 and 2.60 for beta ≥6. By beta bin, the collapse bias runs −0.31, −1.24, −2.50, −4.21, −5.87. In the simulation, 94% of families have ≥50% of carriers right-censored, against 54% in the real E9 data (results/a3/e9_family_level.csv). Real collapse shifts have median 1.7 and 75th percentile 2.9. Why it matters: in the realistic range the advantage is below one dilution, which is assay resolution. Fix: draw shifts from the empirical distribution of real shifts (or sweep the maximum shift), match the real censoring mix, and report F7 as a curve over shift size. New experiment: yes (training only).

**R42-2 MAJOR: the "unbiased" interval estimator is an average of offsetting errors.** At the replicate level, the interval bias is +0.15, +0.57, +0.89, +0.55 and −0.54 across the beta bins, and +0.39 where >90% of carriers are censored. The reported +0.10 is a genus mean over offsetting strata. Fix: report bias by shift size and by censoring share, and drop "close to the complete-data estimate". New experiment: no.

**R42-3 MAJOR: the re-censoring experiment is not own-tuned, contrary to the Introduction.** scripts/a3_traincv.py e1 fits interval, collapse and drop with `pa = best(task,"aft_xgb")`, the configuration tuned for the interval AFT on real data. The A7/W4 rerun (BPD_A3_OUT only) keeps it. Section 1 says the re-censoring experiment has "each treatment tuned for its own data". S4 showed that a shared configuration moves the gain from +0.028 to +0.001. The +0.106 and +0.119 gains (Fig. 3A, Table 4) may therefore partly reflect tuning. Fix: rerun E1/S2 with each arm tuned (or nested-tuned) on its own synthetically censored training folds, and correct the Introduction. New experiment: yes.

**R42-4 MAJOR: Holm/t-test inference applied to simulator output.** Location: Sec 2.10, Table 8. The genus-level t-test on designed replicates measures the prior, not a population effect. Fix: take F7 out of the inferential family and present it as a sensitivity or operating-characteristic analysis. New experiment: no.

**R42-5 MAJOR: the discard penalty partly follows from the metric and the configuration.** bAcc of a near single-class exact-only fit is 0.5 by construction; 8 tasks carry 26% of the penalty. E2 fits exact_only with the all-records AFT configuration (a3_traincv e2, `pa`); for example, A. baumannii amikacin has n_fit 43 and bAcc 0.53. Control c2_discard_threshold.py shows the penalty does survive prevalence re-thresholding (+0.164 locked, +0.175 external), so it is real. What it shows is that discarding determinate labels hurts, not that censoring modelling helps. Fix: add an exact-only arm with class reweighting and its own configuration, and a binary classifier trained only on the categories of exact records. New experiment: yes.

**R42-6 MODERATE: the AFT–classifier comparison depends on the threshold.** Under the corrected truth, AFT minus binary is +0.019 at 0.5 and −0.035 [−0.076, +0.006] at training prevalence (c2). The unweighted classifier at 0.5, scored by bAcc, is a weak baseline. The Discussion quotes only +0.020. Fix: report both thresholds, or a weighted classifier. New experiment: no.

**R42-7 MODERATE: F5 chosen over the locked-test contrast.** On the locked test, AFT minus collapse is +0.013 [0.000, +0.025]. Family F was fixed after results were seen (D15). Fix: justify the choice and report both. New experiment: no.

**R42-8 MODERATE: the RQ2b disjunctive rule and interval-aware EA favour extrapolating models.** The paper acknowledges this but still writes "formally met". Fix: state that RQ2b was not met under a single prespecified metric. New experiment: no.

**R42-9 MODERATE: the rule is test-informed, and the rule baseline was not given equal tuning effort.** Fix: give the rule the same training-only tuning budget, for example by choosing among codings in training CV. New experiment: yes (training only).

**R42-10 MINOR:** aggregation levels are mixed (task-mean MAEs next to genus-mean biases); the S2 indeterminate stratum has 25 tasks, not 32.

**R42-11 MINOR:** the oracle shares the additive Gaussian model form with the interval estimator.

## Checklist against real_reviewer_patterns.md
- A1 censoring and breakpoints: addressed.
- A2 imbalance: partly addressed (bAcc is used, but the classifier is unweighted; see R42-5 and R42-6).
- Leakage, laboratory and lineage: addressed, with the caveat of the 948-isolate subset.
- Baseline strength: weak (R42-6, R42-9).
- External validation: confounded by method, as acknowledged.
- Multiplicity: addressed, except that a simulation is included in the family (R42-4).
- Reproducibility: good.
- Clinical acceptance limits: reported (5/53 tasks).

## Scores
Novelty 4; Rigour 4; Statistics 4; Reproducibility 8; Clarity 5; Journal fit 6.

## Recommendation
Major revision (close to Reject). FATAL 0, MAJOR 5, MODERATE 4, MINOR 2.
