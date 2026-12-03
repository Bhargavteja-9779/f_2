# Amendment A7 decision (generated from results/a7/statistics_a7.json)

Inference: genus means (k = 6), t-interval, Holm over F1-F8; supported iff Holm p < 0.05 and CI excludes 0.

| contrast | mean of genus means | 95% CI | median over tasks | Holm p | verdict |
|---|---|---|---|---|---|
| F1_discard_locked | +0.170 | +0.056 to +0.285 | +0.165 | 0.087 | not established |
| F2_discard_external | +0.153 | +0.035 to +0.272 | +0.135 | 0.125 | not established |
| F3_aft_minus_rule_locked | -0.002 | -0.030 to +0.026 | -0.003 | 0.867 | not established |
| F6_interval_minus_collapse_exactEA_locked | -0.083 | -0.228 to +0.061 | -0.101 | 0.477 | not established |
| F8_aft_minus_constant_exactEA_external | -0.243 | -0.446 to -0.040 | -0.158 | 0.138 | not established |
| F4_aft_minus_binary_locked | +0.020 | -0.004 to +0.045 | +0.002 | 0.346 | not established |
| F5_interval_minus_collapse_bacc_trainCV | +0.015 | -0.008 to +0.038 | +0.000 | 0.477 | not established |
| F7_determinant_abs_collapse_minus_abs_interval_rc>=0.5 | +1.458 | +0.883 to +2.033 | +1.626 | 0.010 | supported |

Other A7 results:
- V1 truth fix: aggregate contrasts change by at most ~0.002 bAcc; NS readings gained: {'external_temporal': 31, 'locked_test': 378, 'train': 325}.
- V1 independent subsets (extended alias rule): locked 948, external 2290; 66% of locked isolates from a training institution.
- W1 discard-penalty direction: loses_S 24 tasks (50% of penalty), near single-class 8 (26%), loses_NS 21 (25%). The 'exact-only sets lose resistant isolates selectively' explanation is withdrawn.
- W3 (non-circular simulation, rc>=0.5): collapse bias -2.44, exact-only -3.40, interval +0.10 dilutions.
- W4: A5 under corrected truth: H1 still not testable (1 eligible straddling cell), H2 equivalent, H3 not supported. E1-H1 (A3) reversed; now reported.
- V2: binary classifiers refitted on corrected labels; AFT - binary not established.

Decision: the paper is reframed as an exploratory re-analysis (title, abstract, intro, results headings, conclusion). The only claim supported after correction is the simulation result on determinant-shift bias; real-data effects are reported with intervals as not established.
