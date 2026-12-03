#!/usr/bin/env python3
"""Amendment A4 S1b: real-data E9 point estimates with the ridge-penalised interval likelihood (l2 = 1) and an
identifiability flag (>= 10 carriers with a finite upper bound, i.e. exact or left-censored readings). TRAIN only.
Output: results/a4/e9_real_ridge.csv"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from a3_determinants import det_matrix, design, fit_shift, treat_rows, DATA, SPLITS, TASKS
from bpdrift import models as M

L2_RIDGE = 1.0; MIN_FINITE = 10

def run(args):
    species, drug = args; task = f"{species.replace(' ', '_')}__{drug.replace(' ', '_')}"
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split"]], on="biosample")
    tr = d[d.split == "train"].reset_index(drop=True); X, fams = det_matrix(tr, drug)
    if not fams: return []
    sub = tr.submitter.values; finite = np.isfinite(tr.hi.values); out = []
    for t in ["interval", "collapse", "exact_only"]:
        R, keep = treat_rows(tr, t)
        if keep.sum() < 50: continue
        Xd = design(X[keep], sub[keep]); w = M.LinearInterval(l2=L2_RIDGE).fit(Xd, R[keep].reset_index(drop=True)).w[:X.shape[1]]
        for j, f in enumerate(fams):
            c = X[:, j] == 1
            out.append(dict(task=task, species=species, family=f, treatment=t, shift_ridge=float(w[j]),
                            n_carriers_finite_upper=int((c & finite).sum()), identified=bool((c & finite).sum() >= MIN_FINITE)))
    return out

if __name__ == "__main__":
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]
    with mp.Pool(4) as pool: res = pool.map(run, [(r.species, r.drug) for r in ts.itertuples()])
    os.makedirs("results/a4", exist_ok=True)
    pd.DataFrame([r for x in res for r in x]).to_csv("results/a4/e9_real_ridge.csv", index=False); print("written")
