# A9 decision — training-only diagnostic of the discard penalty (registered before computing)

D_min = minority-class share among categorised exactly measured NCBI TRAIN records (CLSI 2026). Outcomes: stored per-task discard penalties
(aft_xgb − abl_aft_drop_censored, bAcc) on three test sets. Genus-stratified permutation, one-sided, Holm over three.

| Outcome | n tasks | Spearman ρ | Holm p | mean penalty, D_min < 0.10 (n) | mean penalty, rest |
|---|---|---|---|---|---|
| NCBI locked test | 53 | −0.33 | 0.0012 | 0.254 (20) | 0.150 |
| NCBI later submissions | 49 | −0.28 | 0.0025 | 0.244 (19) | 0.130 |
| EBI AMR Portal (independent) | 50 | −0.41 | 0.0009 | 0.239 (19) | 0.120 |

**A9-H1 supported** (all three Holm p < 0.05, all ρ < 0). Secondary D_shift (|ΔNS share|): ρ +0.39/+0.27/+0.40, Holm p 0.014/0.040/0.014.
A9-H2 (D_min < 0.10 at risk) reported descriptively: penalty roughly doubles in at-risk tasks in all three test sets.
Caveat: A8 family summaries (not per-task values) had been viewed before registration; the diagnostic uses TRAIN data only.
