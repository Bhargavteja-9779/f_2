# NEGATIVE RESULTS (ideas that failed and why)

## 2026-11-30T04:42:49Z — C1 as originally framed (pure breakpoint-drift audit + concordance consequences) is too close to prior work
- bioRxiv 2026 10.64898/2026.06.28.734076 already relabels NCBI AST data with current CLSI breakpoints ("up to 19% label swap") as ML preprocessing.
- OSF 2026 preregistration 10.17605/osf.io/aeqy9 ("Two clocks") targets breakpoint-edition and catalogue-version effects on genotype–phenotype discordance (E. coli, K. pneumoniae, NCBI PD, EUCAST editions).
- Frontiers in Microbiology 2025 Opinion 10.3389/fmicb.2025.1674968 raises breakpoint drift as a surveillance confounder (conceptual).
- Lancet Microbe 2025 10.1016/j.lanmic.2025.101183 uses interval regression of AMRFinder determinants on E. coli MICs (single centre).
- Consequence: an audit alone would be a combination of known parts → reframed (DECISIONS D3).

## 2026-11-30 — v1 release: censored likelihood not superior on the primary locked test
- AFT vs censored-as-exact regression: median Δ balanced accuracy +0.000 (Holm p = 0.0625, 26/21 tasks); gains concentrated in right-censored K. pneumoniae / levofloxacin tasks. Supported on the external temporal set only. RQ3 portability supported for EUCAST→CLSI only. Reported unchanged.
## 2026-11-30 — monotone constraints (iteration 1) add no gain on inner CV (−0.0019, p = 0.55); dropped from the method, kept as ablation.

## 2026-12-01T22:04:19Z — A2 corrected re-analysis (v2)
- After the A2 corrections, censoring-aware AFT does not beat censored-as-exact regression on balanced accuracy (Holm p = 0.19 / 0.26); v1 advantage was largely driven by the '>x'->4x coding error and WRAIR decimal-loss MICs.
- RQ3 portability gains vs stale-edition binary classifiers are not significant (Holm p >= 0.10).
- AFT exact-only EA is much worse than censored-as-exact regression (-0.15).
- Hierarchical features (A1) do not beat the hierarchical comparators; fresh-task confirmation fails (aft_hier -0.032 vs binary_harmonised_hier).
- Corrected AMRFinderPlus rule baseline is numerically better than aft_xgb (-0.015, n.s.).
- 2026-12-02 (A3/E1, E3, E5): The interval likelihood does NOT improve exact-MIC point prediction. Under controlled re-censoring it is worse than collapse-to-exact on exact EA in 8/9 scenarios; on real exact MICs no MIC model reliably beats a training-mode constant, and AFT/linear-interval models are worse than it on the external temporal set (-0.16 exact EA). Partly due to the AFT scale (E5). See results/A3_DECISION.md.
- 2026-12-02 (A3/E6): Edition-specific tuning does not establish general breakpoint portability: CLSI 2020 -> 2026 gain only on the locked test (11 tasks, 4 species), not confirmed externally; EUCAST scenarios inconclusive.

## 2026-12-03 — Amendment A5 (real breakpoint editions as natural experiment)
Registered H1 (interval > collapse in straddling cells) not testable: all 9 straddling cells failed the >=10-per-class-per-fold rule. H2 equivalence confirmed; H3 not supported. Exploratory D14 relaxation gives 3 E. coli tasks only (mean +0.087), no species replication. The A4 mechanism stays synthetic-only. See results/A5_DECISION.md.

## 2026-12-03 — Amendment A6 T2 (real exact-MIC re-censoring)
The interval likelihood's advantage for determinant-shift estimation was not shown on real exactly measured MICs censored synthetically (all three scenarios inconclusive); both estimators understated shifts. Under misspecified simulated residuals the interval estimator was more accurate but biased upward (+0.24 to +0.61). "Unbiased" claim withdrawn. results/A6_DECISION.md.

## 2026-12-03 A7
- Under genus-level inference with Holm over 8 contrasts, the discard penalty (0.170 locked, 0.153 external) is not established (Holm p 0.087/0.125) despite CIs excluding 0: six genera give little power.
- The proposed mechanism 'exact-only sets lose resistant isolates selectively' is wrong for most tasks: 50% of the penalty comes from tasks whose exact-only sets lose susceptible readings, 26% from near single-class sets.
- Interval vs collapse with own-tuned configurations: +0.015 bAcc, n.s.; the S4 +0.028 depended on the shared configuration.
- A5 under the corrected truth: still untestable (1 eligible straddling cell).
- Registered E1-H1 dose-response (A3) reversed (rho -0.24 to -0.30).
