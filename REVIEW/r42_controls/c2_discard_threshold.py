"""R42 control 2 (re-scoring of committed stored results only, no new test access): how much of the F1/F2 discard penalty
survives when the exact-only model is simply re-thresholded at training prevalence (a one-parameter recalibration)?
Also: AFT vs majority/rule/binary under both thresholds. Genus-level mean of genus means as in the manuscript."""
import pandas as pd, numpy as np
from scipy.stats import t as T
r = pd.read_csv("results/a7/rescore_task_level.csv"); r = r[r.subset == "all"]
def gl(d, sp):
    s = pd.Series(d.values, index=[x.split()[0] for x in sp]).dropna(); g = s.groupby(level=0).mean(); k = len(g)
    m = g.mean(); se = g.std(ddof=1) / np.sqrt(k); q = T.ppf(.975, k - 1); return f"{m:+.3f} [{m-q*se:+.3f},{m+q*se:+.3f}] med {s.median():+.3f} n={len(s)}"
for ev in ["locked_test", "external_temporal"]:
    x = r[r.eval_set == ev]
    for col in ["bacc_t05_v7", "bacc_tprev_v7"]:
        p = x.pivot_table(index=["task", "species"], columns="method", values=col)
        for a, b in [("aft_xgb", "abl_aft_drop_censored"), ("aft_xgb", "amrfinder_rule"), ("aft_xgb", "binary_harmonised"), ("binary_harmonised", "abl_aft_drop_censored"), ("aft_xgb", "abl_aft_exactified")]:
            if a in p and b in p:
                d = (p[a] - p[b]).dropna(); print(ev, col, f"{a} - {b}:", gl(d, d.index.get_level_values(1)))
        if "abl_aft_drop_censored" in p: print(ev, col, "drop-censored bAcc mean", round(p["abl_aft_drop_censored"].mean(), 3), "aft", round(p["aft_xgb"].mean(), 3))
