#!/usr/bin/env python3
"""A7/W4: amendment A4/S2 (E1 synthetic re-censoring split by whether the synthetic limit leaves censored readings
indeterminate with respect to the CLSI 2026 susceptible breakpoint) recomputed under the corrected (v7) truth.
Input: results/a7/w4_e1/e1/*.csv (scripts/a3_traincv.py --part e1 with BPD_A3_OUT=results/a7/w4_e1; TRAIN only).
Inference as A7/W0 (genus-level t-interval; median over tasks). Also realised censored fractions per nominal scenario.
Output: results/a7/w4_s2.json"""
import glob, json, math, sys
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift.breakpoints import lookup
src = open("scripts/a7_statistics.py").read().split("\ndef holm")[0]; ns = {}; exec(compile(src, "a7_helpers", "exec"), ns)
genus_level = ns["genus_level"]

def kS(species, drug):
    bp = lookup(species, drug, "CLSI 2026"); return round(math.log2(bp["S"])) if bp else None

fs = glob.glob("results/a7/w4_e1/e1/*.csv")
e1 = pd.concat([pd.read_csv(f) for f in fs])
n_skipped = int(e1["skipped"].notna().sum()) if "skipped" in e1 else 0
e1 = e1[e1["skipped"].isna()] if "skipped" in e1 else e1
e1 = e1[e1.frac > 0].copy()
e1["kS"] = [kS(s, d) for s, d in zip(e1.species, e1.drug)]
e1["indeterminate"] = ((e1.side.isin(["right", "both"]) & (e1.U < e1.kS)) | (e1.side.isin(["left", "both"]) & (e1.L > e1.kS)))
W = e1.pivot_table(index=["task", "species", "side", "frac", "fold", "indeterminate"], columns="treatment", values=["bacc", "ea_exact"]).reset_index()
W["d_bacc"] = W[("bacc", "interval")] - W[("bacc", "collapse")]; W["d_ea"] = W[("ea_exact", "interval")] - W[("ea_exact", "collapse")]
W.columns = [a if not b else f"{a}_{b}" for a, b in W.columns]
out = dict(n_tasks=int(W.task.nunique()), n_tasks_skipped=n_skipped,
           share_indeterminate_folds={f"{s}{int(f * 100)}": float(g.indeterminate.mean()) for (s, f), g in W.groupby(["side", "frac"])},
           realised_frac={f"{s}{int(f * 100)}": float(g.realised_frac.mean()) for (s, f), g in e1.groupby(["side", "frac"])} if "realised_frac" in e1 else {})
for ind, g in W.groupby("indeterminate"):
    T = g.groupby(["task", "species"])[["d_bacc", "d_ea"]].mean().reset_index()
    out["indeterminate" if ind else "determinate"] = dict(n_fold_scenarios=int(len(g)), bacc=genus_level(T.d_bacc.values, T.species.values),
                                                          ea_exact=genus_level(T.d_ea.values, T.species.values))
    for (s, f), h in g.groupby(["side", "frac"]):
        T2 = h.groupby(["task", "species"])[["d_bacc"]].mean().reset_index()
        out[f"{'indeterminate' if ind else 'determinate'}|{s}{int(f * 100)}"] = dict(n_tasks=int(len(T2)), mean_d_bacc=float(T2.d_bacc.mean()))
# overall E1 contrast by scenario (genus level), for Figure 3A under v7
for (s, f), h in W.groupby(["side", "frac"]):
    T3 = h.groupby(["task", "species"])[["d_bacc", "d_ea"]].mean().reset_index()
    out[f"all|{s}{int(f * 100)}"] = dict(bacc=genus_level(T3.d_bacc.values, T3.species.values), ea_exact=genus_level(T3.d_ea.values, T3.species.values))
json.dump(out, open("results/a7/w4_s2.json", "w"), indent=1, default=float)
for k in ["indeterminate", "determinate"]:
    if k in out: print(k, {m: (round(out[k][m].get("mean_of_genus_means", np.nan), 4), [round(x, 4) for x in out[k][m].get("t_ci95", [])], out[k][m].get("t_p")) for m in ["bacc", "ea_exact"]})
