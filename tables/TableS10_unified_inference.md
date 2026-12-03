| Test set | Metric | Contrast | Tasks | Species | Mean difference | Species-cluster 95% CI, lower | Species-cluster 95% CI, upper | Species-level sign-flip p | Smallest attainable p | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| locked | bAcc, t=0.5 | AFT minus censored-as-exact regression | 53 | 7 | +0.020 | -0.002 | +0.042 | 0.344 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus AFT on collapsed values | 53 | 7 | +0.012 | -0.004 | +0.029 | 0.562 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus AFT without censored records | 53 | 7 | +0.188 | +0.109 | +0.244 | 0.031 | 0.016 | supported |
| locked | bAcc, t=0.5 | AFT minus linear interval regression | 53 | 7 | +0.008 | -0.001 | +0.027 | 0.062 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus multiclass MIC model | 53 | 7 | +0.028 | +0.003 | +0.068 | 0.031 | 0.016 | supported |
| locked | bAcc, t=0.5 | AFT minus classifier on deposited labels | 52 | 7 | +0.021 | -0.004 | +0.050 | 0.062 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus CLSI 2026 classifier | 53 | 7 | +0.016 | -0.003 | +0.032 | 0.125 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus AMRFinderPlus rule | 53 | 7 | -0.015 | -0.044 | +0.020 | 0.484 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | AFT minus constant (training mode) | 53 | 7 | +0.375 | +0.338 | +0.445 | 0.016 | 0.016 | supported |
| locked | bAcc, t=0.5 | CLSI 2026 classifier minus AMRFinderPlus rule | 53 | 7 | -0.031 | -0.064 | +0.015 | 0.219 | 0.016 | inconclusive |
| locked | bAcc, t=0.5 | hierarchical AFT minus AFT | 53 | 7 | +0.027 | -0.003 | +0.046 | 0.094 | 0.016 | inconclusive |
| locked | VME, t=0.5 | AFT minus AMRFinderPlus rule | 53 | 7 | +0.052 | -0.010 | +0.111 | 0.188 | 0.016 | inconclusive |
| locked | interval EA | AFT minus censored-as-exact regression | 53 | 7 | +0.030 | -0.003 | +0.057 | 0.219 | 0.016 | inconclusive |
| locked | interval EA | AFT minus AFT on collapsed values | 53 | 7 | +0.027 | -0.008 | +0.050 | 0.312 | 0.016 | equivalent |
| locked | interval EA | AFT minus constant (training mode) | 53 | 7 | +0.390 | +0.300 | +0.482 | 0.016 | 0.016 | supported |
| locked | exact EA | AFT minus censored-as-exact regression | 52 | 7 | -0.146 | -0.249 | -0.000 | 0.125 | 0.016 | supported at task level only |
| locked | exact EA | AFT minus AFT on collapsed values | 52 | 7 | -0.147 | -0.252 | +0.005 | 0.078 | 0.016 | inconclusive |
| locked | exact EA | AFT minus constant (training mode) | 52 | 7 | -0.048 | -0.230 | +0.205 | 0.906 | 0.016 | inconclusive |
| locked | bAcc, t=training prevalence | AFT minus AMRFinderPlus rule | 53 | 7 | -0.030 | -0.078 | +0.012 | 0.016 | 0.016 | inconclusive |
| locked | bAcc, t=training prevalence | hierarchical CLSI 2026 classifier minus AMRFinderPlus rule | 53 | 7 | +0.027 | +0.005 | +0.057 | 0.047 | 0.016 | supported |
| locked | bAcc, t=training prevalence | CLSI 2026 classifier minus AMRFinderPlus rule | 53 | 7 | +0.001 | -0.022 | +0.040 | 0.750 | 0.016 | inconclusive |
| locked | bAcc, t=training prevalence | AFT minus CLSI 2026 classifier | 53 | 7 | -0.031 | -0.086 | +0.002 | 0.047 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus censored-as-exact regression | 50 | 7 | +0.008 | -0.028 | +0.037 | 1.000 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus AFT on collapsed values | 50 | 7 | +0.018 | -0.002 | +0.049 | 0.500 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus AFT without censored records | 50 | 7 | +0.177 | +0.088 | +0.233 | 0.062 | 0.016 | supported at task level only |
| external | bAcc, t=0.5 | AFT minus linear interval regression | 50 | 7 | -0.008 | -0.021 | +0.009 | 0.562 | 0.016 | equivalent |
| external | bAcc, t=0.5 | AFT minus multiclass MIC model | 50 | 7 | +0.015 | +0.002 | +0.040 | 0.125 | 0.016 | supported at task level only |
| external | bAcc, t=0.5 | AFT minus classifier on deposited labels | 49 | 7 | +0.010 | -0.044 | +0.037 | 1.000 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus CLSI 2026 classifier | 50 | 7 | +0.004 | -0.035 | +0.032 | 0.750 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus AMRFinderPlus rule | 50 | 7 | -0.003 | -0.084 | +0.042 | 0.312 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | AFT minus constant (training mode) | 50 | 7 | +0.335 | +0.291 | +0.390 | 0.016 | 0.016 | supported |
| external | bAcc, t=0.5 | CLSI 2026 classifier minus AMRFinderPlus rule | 50 | 7 | -0.008 | -0.082 | +0.036 | 0.406 | 0.016 | inconclusive |
| external | bAcc, t=0.5 | hierarchical AFT minus AFT | 50 | 7 | +0.040 | +0.013 | +0.086 | 0.062 | 0.016 | supported at task level only |
| external | VME, t=0.5 | AFT minus AMRFinderPlus rule | 50 | 7 | +0.052 | -0.011 | +0.163 | 0.312 | 0.016 | inconclusive |
| external | interval EA | AFT minus censored-as-exact regression | 51 | 7 | +0.066 | -0.011 | +0.104 | 0.359 | 0.016 | inconclusive |
| external | interval EA | AFT minus AFT on collapsed values | 51 | 7 | +0.072 | -0.003 | +0.109 | 0.141 | 0.016 | inconclusive |
| external | interval EA | AFT minus constant (training mode) | 51 | 7 | +0.445 | +0.315 | +0.578 | 0.016 | 0.016 | supported |
| external | exact EA | AFT minus censored-as-exact regression | 50 | 7 | -0.152 | -0.284 | -0.059 | 0.031 | 0.016 | supported |
| external | exact EA | AFT minus AFT on collapsed values | 50 | 7 | -0.134 | -0.266 | -0.041 | 0.062 | 0.016 | supported at task level only |
| external | exact EA | AFT minus constant (training mode) | 50 | 7 | -0.154 | -0.317 | -0.018 | 0.109 | 0.016 | supported at task level only |
| external | bAcc, t=training prevalence | AFT minus AMRFinderPlus rule | 50 | 7 | -0.008 | -0.065 | +0.030 | 0.094 | 0.016 | inconclusive |
| external | bAcc, t=training prevalence | hierarchical CLSI 2026 classifier minus AMRFinderPlus rule | 50 | 7 | +0.031 | -0.014 | +0.059 | 0.453 | 0.016 | inconclusive |
| external | bAcc, t=training prevalence | CLSI 2026 classifier minus AMRFinderPlus rule | 50 | 7 | -0.003 | -0.051 | +0.030 | 0.719 | 0.016 | inconclusive |
| external | bAcc, t=training prevalence | AFT minus CLSI 2026 classifier | 50 | 7 | -0.005 | -0.046 | +0.030 | 0.906 | 0.016 | inconclusive |
