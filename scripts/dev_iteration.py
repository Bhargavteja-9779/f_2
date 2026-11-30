#!/usr/bin/env python3
"""Development comparison for a novelty iteration on TRAIN only (submitter-grouped inner CV, seed 0), reusing the tuned
configuration of the parent method. No locked-test / external data are touched. Output results/dev/<name>.csv"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, json, argparse, multiprocessing as mp; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E
PAIRS = {"aft_xgb": "aft_xgb", "abl_aft_hier": "aft_xgb", "aft_hier_mono": "aft_xgb", "binary_harmonised": "binary_harmonised", "binary_harmonised_hier": "binary_harmonised", "reg_exact_xgb": "reg_exact_xgb", "reg_exact_hier": "reg_exact_xgb"}
def one(args):
    sp, dr, tasksel = args
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
    g = d[(d.species == sp) & (d.drug == dr)].merge(s[["biosample", "split"]], on="biosample"); tr = g[g.split == "train"].reset_index(drop=True)
    tn = f"{sp.replace(' ', '_')}__{dr.replace(' ', '_')}"; out = []
    for m, parent in PAIRS.items():
        tj = f"results/runs/{tn}__{parent}/tuning.json"
        if not os.path.exists(tj): continue
        best = json.load(open(tj))["best"]; ys = []; ps = []
        for a, b in E.inner_folds(tr, 5):
            A, B = tr.iloc[a], tr.iloc[b]; Xa, Xb, _ = E.features(A, B, m); pb = E.fit_predict(m, best, 0, Xa, A, Xb, B, sp, dr)
            y, bp = E.truth_ns(B, sp, dr, "CLSI 2026"); p = np.asarray(pb.p_ns(bp["S"], bp["R"], "CLSI")); k = ~np.isnan(y); ys.append(y[k]); ps.append(p[k])
        y = np.concatenate(ys); p = np.concatenate(ps)
        if len(np.unique(y)) == 2: out.append(dict(task=tn, method=m, task_set=tasksel, bacc=E.binary_metrics(y, p)["bacc"]))
    return out
if __name__ == "__main__":
    t = pd.read_csv("data/splits/task_selection.csv"); t = t[t.selected]
    with mp.Pool(4) as pool: res = pool.map(one, [(r.species, r.drug, "main53") for r in t.itertuples()])
    os.makedirs("results/dev", exist_ok=True); D = pd.DataFrame([x for r in res for x in r]); D.to_csv("results/dev/iteration1_inner_cv.csv", index=False)
    P = D.pivot(index="task", columns="method", values="bacc"); print(P.mean().round(4).to_string())
    from scipy.stats import wilcoxon
    for a, b in [("aft_hier_mono", "aft_xgb"), ("abl_aft_hier", "aft_xgb"), ("aft_hier_mono", "abl_aft_hier"), ("aft_hier_mono", "binary_harmonised_hier"), ("aft_hier_mono", "reg_exact_hier"), ("binary_harmonised_hier", "binary_harmonised")]:
        x = P[[a, b]].dropna(); dd = x[a] - x[b]; print(f"{a} - {b}: mean {dd.mean():+.4f} median {dd.median():+.4f} W/L {(dd>0).sum()}/{(dd<0).sum()} p {wilcoxon(dd).pvalue:.3g}")
