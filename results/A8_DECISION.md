# A8 decision — independent EBI AMR Portal confirmation (registered before download)

EBI release 2026-07, independent isolates 31,072, records 203,407 (70% censored); 50 of 53 tasks eligible; 500 units (10 methods x 50 tasks, seeds 0-9), each logged once.

| Contrast | EBI mean of genus means | t 95% CI | WCB p | Holm p | NCBI locked mean | task-level Spearman NCBI vs EBI | Verdict |
|---|---|---|---|---|---|---|---|
| C1_aft_minus_drop_censored_bacc | +0.155 | +0.036 to +0.274 | 0.026 | 0.104 | +0.189 | 0.83 (n 50) | not confirmed |
| C2_aft_minus_collapse_bacc | +0.014 | -0.003 to +0.032 | 0.071 | 0.214 | +0.023 | 0.58 (n 50) | not confirmed |
| C3_aft_minus_rule_bacc | -0.032 | -0.116 to +0.052 | 0.456 | 0.457 | -0.012 | 0.35 (n 50) | not confirmed |
| C4_aft_minus_collapse_exactEA | -0.127 | -0.368 to +0.114 | 0.228 | 0.457 | None | - | not confirmed |

Registered verdict: no contrast confirmed (Holm p >= 0.05 for all four). C1 (discard penalty) replicated in size and direction (EBI +0.155 vs NCBI +0.189; non-NARMS +0.157) with unadjusted WCB p 0.026 and per-task agreement rho 0.83, but did not pass Holm over the family with 6 genera. C2/C3/C4 near zero or inconclusive, as on NCBI. Secondary: collapse-trained regression beat the constant on exact EA (+0.165, WCB p 0.037, unadjusted); AFT did not (+0.038).
