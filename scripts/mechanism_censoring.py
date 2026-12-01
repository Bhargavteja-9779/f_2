#!/usr/bin/env python3
"""Exploratory (post hoc, not pre-registered; amendment A2 reports both censoring metrics) mechanism analysis: does the AFT gain over censored-as-exact regression scale with the share of
training MIC records whose censoring makes the CLSI 2026 category ambiguous when censored values are treated as exact?
'Ambiguity-inducing censoring' = censored records whose limit lies within one dilution of the susceptible breakpoint."""
import sys, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from bpdrift.breakpoints import lookup
from bpdrift.mic import step_interval
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv"); d = d.merge(s[["biosample", "split"]], on="biosample")
T = pd.read_csv("results/raw_results_v2.csv"); T = T[(T.edition == "CLSI 2026")].groupby(["task", "method", "eval_set"]).bacc.mean().reset_index()
rows = []
for f, tag in [("data/splits/task_selection.csv", "main53"), ("data/splits/task_selection_fresh.csv", "fresh16")]:
    for r in pd.read_csv(f).query("selected").itertuples():
        tn = f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}"; bp = lookup(r.species, r.drug, "CLSI 2026"); kS = round(np.log2(bp["S"]))
        tr = d[(d.species == r.species) & (d.drug == r.drug) & (d.split == "train")]
        st = np.array([step_interval(l, h) for l, h in zip(tr.lo, tr.hi)])
        right = ~np.isfinite(st[:, 1]); left = ~np.isfinite(st[:, 0])
        amb = (right & (st[:, 0] <= kS + 1)) | (left & (st[:, 1] >= kS - 1))
        x = T[(T.task == tn) & (T.eval_set == "locked_test")].set_index("method").bacc
        for prop, comp in [("aft_xgb", "reg_exact_xgb"), ("aft_hier", "reg_exact_hier")]:
            if prop in x and comp in x:
                rows.append(dict(task=tn, task_set=tag, pair=f"{prop}-{comp}", right_censored=float(right.mean()), ambiguous_censoring=float(amb.mean()), gain=float(x[prop] - x[comp])))
R = pd.DataFrame(rows); R.to_csv("results/mechanism_censoring_v2.csv", index=False); out = {}
for (ts, pair), g in R.groupby(["task_set", "pair"]):
    rho, p = spearmanr(g.ambiguous_censoring, g.gain); rho2, p2 = spearmanr(g.right_censored, g.gain)
    out[f"{ts}|{pair}"] = dict(n=len(g), rho_ambiguous=float(rho), p_ambiguous=float(p), rho_right=float(rho2), p_right=float(p2),
                               gain_high_amb=float(g[g.ambiguous_censoring >= 0.10].gain.mean()), n_high=int((g.ambiguous_censoring >= 0.10).sum()), gain_low_amb=float(g[g.ambiguous_censoring < 0.10].gain.mean()))
json.dump(out, open("results/mechanism_censoring_v2.json", "w"), indent=1); print(json.dumps(out, indent=1))
