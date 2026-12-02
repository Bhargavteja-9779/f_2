#!/usr/bin/env python3
"""Amendment A3 E9: determinant MIC shifts under censoring treatments (TRAIN only, no test access).
Per main task: linear Gaussian interval regression of log2 MIC on indicators of drug-relevant determinant families
(catalogue subclass covers the drug key, intrinsic families excluded, >=20 carriers) with submitter fixed effects.
Treatments: interval likelihood | v2 collapse-to-exact (<=x -> x, >x -> 2x) | exact-only records.
Uncertainty: 200 bootstrap resamples of submitters. Sensitivity: one isolate per PDS SNP cluster (no bootstrap).
Output: results/a3/e9/<task>.csv (resumable)."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, math, argparse, multiprocessing as mp
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E, models as M
from bpdrift.dataset import genotype_tokens
from bpdrift.rules import DRUG_KEYS, token_subclass
from bpdrift.hierfeat import token_levels

DATA = "data/frozen/mic_long_v2.parquet"; SPLITS = "data/splits/isolate_splits.csv"; TASKS = "data/splits/task_selection.csv"
OUT = "results/a3/e9"; NBOOT = 200; MINCARR = 20; L2 = 1e-3

def det_matrix(rows, drug):
    keys = DRUG_KEYS.get(drug, set()); fams = []
    for g in rows.AMR_genotypes:
        s = set()
        for t in genotype_tokens(g):
            sc = token_subclass(t)
            if sc and sc != "INTRINSIC" and keys & set(sc.split("/")):
                s.add(token_levels(t)[0][1][2:])          # gene family (or gene_mut for point mutations)
        fams.append(s)
    cnt = pd.Series([f for s in fams for f in s]).value_counts()
    keep = sorted(cnt[cnt >= MINCARR].index)
    X = np.array([[1.0 if f in s else 0.0 for f in keep] for s in fams]).reshape(len(rows), len(keep))
    return X, keep

def design(X, sub):
    lv = sorted(set(sub)); ref = lv[0]
    F = np.array([[1.0 if s == l else 0.0 for l in lv[1:]] for s in sub]).reshape(len(sub), len(lv) - 1)
    return np.hstack([X, F])

def fit_shift(Xd, rows, nd):
    """Returns determinant coefficients (log2 dilutions) from the interval model (first nd columns)."""
    m = M.LinearInterval(l2=L2).fit(Xd, rows); return m.w[:nd]

def treat_rows(rows, t):
    if t == "interval": return rows, np.ones(len(rows), bool)
    if t == "collapse": return E.exactify(rows), np.ones(len(rows), bool)
    return rows, (rows.lo.values == rows.hi.values)

def run(args):
    species, drug = args; task = f"{species.replace(' ', '_')}__{drug.replace(' ', '_')}"; p = os.path.join(OUT, task + ".csv")
    if os.path.exists(p): return f"{p} exists"
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split"]], on="biosample")
    tr = d[d.split == "train"].reset_index(drop=True)
    X, fams = det_matrix(tr, drug); rows = []
    os.makedirs(OUT, exist_ok=True)
    if not fams:
        pd.DataFrame([dict(task=task, skipped="no drug-relevant family with >=20 carriers")]).to_csv(p, index=False); return f"{task} skipped"
    sub = tr.submitter.values; rc = ~np.isfinite(tr.hi.values); lc = tr.lo.values <= 0
    carr = {f: X[:, j] == 1 for j, f in enumerate(fams)}
    subs = np.unique(sub); rng = np.random.default_rng(20261202)
    for t in ["interval", "collapse", "exact_only"]:
        R, keep = treat_rows(tr, t)
        est = {}
        if keep.sum() >= 50:
            Xk = X[keep]; ok = Xk.sum(0) >= 5
            Xd = design(Xk, sub[keep]); w = fit_shift(Xd, R[keep].reset_index(drop=True), X.shape[1])
            boots = []
            for b in range(NBOOT):
                pick = rng.choice(subs, len(subs), replace=True)
                idx = np.concatenate([np.where((sub == s) & keep)[0] for s in pick])
                if len(idx) < 50: continue
                Xb = X[idx]; Db = design(Xb, sub[idx])
                boots.append(fit_shift(Db, R.iloc[idx].reset_index(drop=True), X.shape[1]))
            B = np.array(boots)
            # cluster sensitivity: one isolate per PDS SNP cluster (first by biosample), interval/collapse/exact as above
            one = tr[keep].assign(_i=np.where(keep)[0]).sort_values("biosample").drop_duplicates("PDS_acc")._i.values
            Xo = X[one]; wo = fit_shift(design(Xo, sub[one]), R.iloc[one].reset_index(drop=True), X.shape[1]) if len(one) >= 50 else np.full(X.shape[1], np.nan)
            for j, f in enumerate(fams):
                c = carr[f]
                rows.append(dict(task=task, species=species, drug=drug, family=f, treatment=t, shift=float(w[j]),
                                 ci_lo=float(np.nanpercentile(B[:, j], 2.5)) if len(B) else float("nan"), ci_hi=float(np.nanpercentile(B[:, j], 97.5)) if len(B) else float("nan"),
                                 n_boot=len(B), shift_one_per_cluster=float(wo[j]), estimable=bool(ok[j]),
                                 n_carriers=int(c.sum()), n_carriers_used=int((c & keep).sum()), share_carriers_right_censored=float(rc[c].mean()),
                                 share_carriers_left_censored=float(lc[c].mean()), share_noncarriers_right_censored=float(rc[~c].mean()) if (~c).any() else float("nan"),
                                 n_records=int(keep.sum()), n_submitters=int(len(np.unique(sub[keep])))))
    pd.DataFrame(rows).to_csv(p + ".tmp", index=False); os.replace(p + ".tmp", p)
    return f"{task} {len(fams)} families"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--tasks", type=int, default=0); a = ap.parse_args()
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]
    jobs = [(r.species, r.drug) for r in ts.itertuples()][: a.tasks or None]
    with mp.Pool(a.workers) as pool:
        for msg in pool.imap_unordered(run, jobs): print(msg, flush=True)
