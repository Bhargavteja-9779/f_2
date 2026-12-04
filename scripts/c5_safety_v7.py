#!/usr/bin/env python3
"""Review cycle 5 (R46-8, R51-6/7, R52-6, R53-5): categorical error rates under the corrected truth (A7, v7), threshold 0.5.
Re-scores the stored A7 isolate-level predictions (results/a7/isolate_preds.parquet); no refitting; one logged test-set access.
VME = non-susceptible isolate called susceptible (share of non-susceptible isolates); ME = susceptible isolate called non-susceptible.
Outputs results/a7/c5_safety_v7.json:
  pooled[eval_set][method]   - pooled VME and ME with Wilson 95% intervals, n_ns, n_s
  limits[eval_set][method]   - tasks meeting VME <= 1.5% and ME <= 3% (tasks with >= 1 isolate in each category)
  vme_diff[eval_set]         - genus-level AFT minus rule per-task VME difference (t-interval over genera; outside the correction family)"""
import sys, json, math
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from genus_inference import genus_level
from access_log import log_access

OUT = "results/a7/c5_safety_v7.json"; R = dict(pooled={}, limits={}, vme_diff={})


def wilson(k, n, z=1.959964):
    if n == 0: return [float("nan")] * 2
    p = k / n; c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [c - h, c + h]


log_access("all_main_tasks", "aft_xgb+amrfinder_rule+abl_aft_drop_censored+binary_harmonised", "Cycle 5 R46/R51/R52/R53: VME/ME under corrected truth (stored A7 predictions, no refit)")
I = pd.read_parquet("results/a7/isolate_preds.parquet", columns=["task", "species", "eval_set", "method", "biosample", "p", "y_v7"])
I = I[I.y_v7.notna()].copy(); I["call"] = (I.p >= 0.5).astype(int); I["y"] = I.y_v7.astype(int)
for ev, E in I.groupby("eval_set"):
    R["pooled"][ev] = {}; R["limits"][ev] = {}; per = {}
    for m, x in E.groupby("method"):
        ns = x[x.y == 1]; s = x[x.y == 0]; fn = int((ns.call == 0).sum()); fp = int((s.call == 1).sum())
        R["pooled"][ev][m] = dict(vme=fn / len(ns), vme_ci=wilson(fn, len(ns)), me=fp / len(s), me_ci=wilson(fp, len(s)), n_ns=int(len(ns)), n_s=int(len(s)))
        t = x.groupby(["task", "species"]).apply(lambda z: pd.Series(dict(
            vme=((z.y == 1) & (z.call == 0)).sum() / max((z.y == 1).sum(), 1), me=((z.y == 0) & (z.call == 1)).sum() / max((z.y == 0).sum(), 1),
            ok=(z.y == 1).any() and (z.y == 0).any()))).reset_index()
        t = t[t.ok.astype(bool)]; per[m] = t.set_index(["task", "species"])
        R["limits"][ev][m] = dict(n_tasks=int(len(t)), meeting=int(((t.vme <= 0.015) & (t.me <= 0.03)).sum()))
    j = per["aft_xgb"].join(per["amrfinder_rule"], lsuffix="_a", rsuffix="_r", how="inner").reset_index()
    o = genus_level((j.vme_a - j.vme_r).values, j.species.values)
    R["vme_diff"][ev] = dict(g=o.get("mean_of_genus_means"), lo=o["t_ci95"][0], hi=o["t_ci95"][1], p=o.get("t_p"), n=o.get("n_tasks"), k=o.get("n_genera"))
json.dump(R, open(OUT, "w"), indent=1, default=float)
for ev in R["pooled"]:
    for m, v in R["pooled"][ev].items(): print(ev, m, f"VME {v['vme']:.3f} ME {v['me']:.3f}", R["limits"][ev][m])
    print(ev, "AFT-rule VME", R["vme_diff"][ev])
