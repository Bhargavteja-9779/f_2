# Response to Reviewer R48 (statistics)

Manuscript version answered: HEAD 1ee337b3d (cycle-5 commits 8d3200667, 7b3599e1e, 8cb406007, 0f6240834, 5cdeeb1ff, 933ee27b3, 77ed06c8d). Quotations are from manuscript/rendered/manuscript.md and tables/Table8_amendment_A7.md. Statuses were checked against the current files; the authors do not close issues.

Claimed status: fixed 4, limitation 4, open 8.

## R48-1 (FATAL) No real-data contrast is established; MDE ~0.25; test sets accessed 2,846 times; rule, features, family and estimand post hoc; independent confirmation data needed

**Response:** Cannot be fixed without independent confirmation data, which were not analysed; the paper now states the result as it is.
- Abstract: "With genus-level inference and Holm correction over a registered family of eight contrasts, only the simulation contrast passed, and it describes the simulation design rather than real data"; it ends "These are hypotheses for confirmation on independent data." Discussion para 1 and Conclusion: "no real-data contrast was established after correction for multiple contrasts over six genera that share laboratories".
- Sec 2.10 states the sign-flip floor ("cannot give p below 0.031"; "smallest adjusted p 0.25") and power ("0.256 bAcc at the first Holm step and 0.157 without adjustment"), and that the genus-level approach and the family were fixed after results.
- Sec 2.12 states the access count (2,852 task–method accesses; a lower bound), the test-informed rule and that the title-carrying analyses were added post hoc; Sec 2.6 that hierarchical features are test-informed.
- Discussion limitations: "the genus-level approach and the correction family were fixed after results had been seen; and the design was underpowered for effects of the observed size".

Not done: the total number of p-values computed across the project (reviewer: 1,626) is not stated; no independent confirmation set (needs_experiment = y). CABBAGE is named in Sec 1 as a resource that would allow such a test.

*Where:* Abstract; Sec 2.6, 2.10, 2.12; Discussion; Conclusion; Table 8. *Evidence:* tables/Table8_amendment_A7.md; results/a7/statistics_a7.json; results/test_access_log.csv (2,852 rows). *Claimed status:* limitation.

## R48-2 (MAJOR) Wild cluster bootstrap labelled null-imposed used unrestricted residuals

**Response:** Fixed in commit 7b3599e1e. scripts/genus_inference.py (`genus_level`) now uses restricted residuals: `u = g.values.copy()` ("null-imposed (restricted: residuals under H0 mean = 0) wild cluster bootstrap-t") instead of `u = g.values - mean`. results/a7/statistics_a7.json was regenerated, and Table 8's wild_cluster_bootstrap_p column now gives F1 0.015, F2 0.023, F7 0.008 (matching the reviewer's restricted values). Sec 2.10 now reads: "for none under the null-imposed wild cluster bootstrap (Webb weights, 9,999 draws; smallest adjusted p 0.060; an earlier version centred the bootstrap residuals on the estimate instead of imposing the null, which made this test anti-conservative)". No text now claims F1, F2 or F7 pass under the bootstrap; results/A7_DECISION.md makes no bootstrap claim.

*Where:* scripts/genus_inference.py l.27; Sec 2.10 para 2; Table 8. *Evidence:* results/a7/statistics_a7.json; tables/Table8_amendment_A7.md; commits 7b3599e1e, 8cb406007. *Claimed status:* fixed.

## R48-3 (MAJOR) Abstract and Discussion claim the likelihood lowered exact-MIC agreement; F6 not established; claim rests on out-of-family CV contrast

**Response:** Fixed in commit 8d3200667 (same change as R46-7). Abstract: "the likelihood agreed less often with exactly measured MICs in training cross-validation, but the registered test-set contrast was not established (−0.083, CI −0.228 to +0.061)". Sec 3.3: "In cross-validation the likelihood lowered exact EA by −0.139 (CI −0.223 to −0.054), a contrast outside the correction family; the registered test-set contrast (F6, locked test) was −0.083 (CI −0.228 to +0.061; Holm p 0.477; Table 8) and was not established." Discussion para 2 and Conclusion likewise ("seen in cross-validation, was not established on the test set"); the Sec 3.3 heading was changed accordingly.

Residual: Sec 2.10 still says the family "covers the statements in the Abstract and Conclusion", although the Abstract contains two qualitative out-of-family statements (the CV exact-EA direction, and the independent-subset rule contrast, which is labelled "outside the correction family").

*Where:* Abstract; Sec 3.3; Discussion para 2; Conclusion. *Evidence:* tables/Table8_amendment_A7.md (F6). *Claimed status:* fixed.

## R48-4 (MAJOR) Independent-subset AFT − rule (−0.046) is fragile, not replicated externally, Staphylococcus tie, 6/6 vs 5/6 inconsistency, test-informed rule

**Response:** Fixed in commits 5cdeeb1ff and 1ee337b3d. Sec 3.5 para 2 now reports: "the genus mean was below zero in 6 of 6 genera (in Staphylococcus by a negligible amount, so level with the rule; counting it as a tie, the exact sign-flip p over the other 5 genera was 0.062, the smallest attainable)"; the non-replication "On the 2,290 independent external isolates the difference was −0.036 (−0.102 to +0.029)"; the multiplicity status "These subset and threshold analyses lie outside the correction family and are not adjusted for multiplicity"; and the test-informed coding with training-only rule variants. Discussion para 4 now matches ("fell below the rule in five of six genera and was level with it in the sixth (−0.046) ... this subset analysis lies outside the correction family and needs confirmation"). New confounding analysis: independent isolates are a different testing domain (57% EUCAST, 52% automated vs 4% and 1%), and within CLSI non-automated records the difference was −0.056 (CI −0.149 to +0.037; 32 tasks, 3 genera), "so independence of training cannot be separated from laboratory, country, testing standard and genotyping version" (results/a7/c5_independent_strata.json); the Abstract carries this caveat. A8 (results/a8/statistics_a8.json): rules tuned within training folds left AFT − rule at +0.002 (CI −0.033 to +0.037) and +0.001 (CI −0.032 to +0.035).

Not stated: the count of 66 V1 contrasts and the minimum per-task n of the subset (see R49-2).

*Where:* Abstract; Sec 3.5 para 2; Discussion para 4; Conclusion. *Evidence:* results/a7/c5_independent_strata.json; results/a8/statistics_a8.json; scripts/c5_independent_strata.py; scripts/a8_controls.py. *Claimed status:* fixed.

## R48-5 (MAJOR) Genus-equal estimand ignores information; Staphylococcus exact-EA cell rests on 2 isolates; need precision-weighted or mixed model

**Response:** Partly addressed (commit 77ed06c8d); the requested precision-weighted or mixed model was not fitted. Table 8 now has a task_weighted_mean column (F3 −0.012 vs −0.002; F6 −0.143 vs −0.083) and Sec 2.10 says: "Weighting genera equally gives sparse genera the same weight as large ones: Staphylococcus contributes two tasks, and in F6 one of them had only a few exactly measured MICs, so its genus difference is near zero by construction. With tasks weighted equally instead, F3 was −0.012 rather than −0.002 and F6 −0.143 rather than −0.083 (Table 8); no conclusion changes, but the size of the exact-EA difference depends on this choice." Discussion limitations: inference "weights genera equally and probably makes intervals too narrow". Not done: precision- or event-weighted estimator, mixed model, leave-one-genus-out for all contrasts.

*Where:* Sec 2.10 para 1; Table 8; Discussion limitations. *Evidence:* tables/Table8_amendment_A7.md. *Claimed status:* limitation.

## Moderate and minor issues

- **R48-6 (MODERATE)** open: Sec 2.10 still derives the MDE from the F1 SD only and says "most contrasts are reported as not established for lack of power"; Sec 3.2 still says an effect of 0.170 "was below the minimum detectable effect".
- **R48-7 (MODERATE)** open: Sec 2.8 still says "metrics were averaged over seeds"; Table S2 unchanged (mean-of-seed points with ensemble CIs); seed variance not propagated.
- **R48-8 (MODERATE)** open: size-weighted F5 not reported; F5 still +0.015 (CI −0.008 to +0.038).
- **R48-9 (MODERATE)** open: lab-bootstrap F4 interval now reported (Discussion para 1, "+0.0007 to +0.047; external set −0.036 to +0.042"; commit 0f6240834), but the training-prevalence result (Sec 3.2, −0.035) still uses V1 with the pre-refit classifier (scripts/a7_statistics.py V1 block) while F4 uses the refitted one; the mismatch is not disclosed.
- **R48-10 (MODERATE)** open: Sec 3.3 gives right-25% +0.056 (CI −0.013 to +0.124) while cited Table 4 gives +0.063 [+0.014, +0.124]; frameworks/truth versions per table not stated.
- **R48-11 (MODERATE)** open: Abstract now states the RQ2 rule "was met only through interval-aware essential agreement" (fixed part), but no registered-vs-reported table, RQ3 v1 partial support not mentioned, and the change from one-sided 97.5% to 90% NI interval not disclosed.
- **R48-12 (MODERATE)** limitation: Sec 2.10 "The family was fixed after all but the simulation contrast had been seen" and the simulation contrast "is not used to support any recommendation"; per-contrast choice of evaluation set not discussed.
- **R48-13 (MINOR)** open: t-interval assumptions unexamined; Sec 3.2 still calls the lab bootstrap "a similar interval" (degeneracy for Staphylococcus is now stated).
- **R48-14 (MINOR)** fixed: pooled VME/ME re-scored under corrected truth with VME CIs (Sec 3.5; results/a7/c5_safety_v7.json); acceptance counts re-scored; Table 2 caption flags v2 columns. ME CIs and per-task CIs for non-AFT methods still absent.
- **R48-15 (MINOR)** limitation: shift-banded results now beside the headline (Sec 3.4: "0.27 dilutions for shifts up to four and 2.60 for shifts of six or more") and the p-value "describes the design rather than an effect in any population"; F7 still conditions on the post-treatment censoring share.
- **R48-16 (MINOR)** open: task-level Spearman p-values (e.g. p = 0.95, Sec 3.3) unclustered; no multiplicity statement for the 155 shift estimates.
