#!/usr/bin/env python3
"""Amendment A4 train-only experiments (no locked-test or external access). Folds = experiment.inner_folds on TRAIN.
  e2s  submitter-composition control for the A3/E2 discard penalty: subsamples of ALL records with the exact-only set's
       size AND its per-submitter record counts (5 repeats); also size + submitter + CLSI 2026 S/NS matched.
  pair paired interval-likelihood vs collapse-to-exact comparison on the real censoring with a COMMON hyperparameter
       configuration: both treatments fitted with the tuned aft_xgb config, and both with the tuned abl_aft_exactified config.
Usage: python scripts/a4_traincv.py --part e2s|pair [--workers 4]   (resumable: one CSV per task under results/a4/<part>/)"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import argparse, sys, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from a3_traincv import tname, best, load_task, fit_aft, score_real, TASKS

OUT = "results/a4"

def e2s(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); pa = best(task, "aft_xgb"); rows = []
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb"); ex = (A.lo.values == A.hi.values); nE = int(ex.sum())
        if nE < 20: continue
        y, _ = E.truth_ns(A, species, drug, E.PRIMARY_EDITION); sub = A.submitter.values
        need = pd.Series(sub[ex]).value_counts()                    # exact-only set's records per submitter
        base = dict(task=task, species=species, drug=drug, fold=fold, n_all=len(A), n_exact=nE)
        def rec(treat, rep, idx):
            o = score_real(fit_aft(pa, Xa[idx], A.iloc[idx].reset_index(drop=True)).predict(Xb), B, species, drug)
            rows.append(dict(base, treatment=treat, rep=rep, n_fit=len(idx), **o))
        for rep in range(5):
            rng = np.random.default_rng(1000 * rep + 11)
            idx = np.concatenate([rng.choice(np.where(sub == s)[0], n, replace=False) for s, n in need.items()])
            rec("size_submitter_matched", rep, np.sort(idx))
            parts = []
            for s, n in need.items():                                # within submitter, match the exact-only S/NS/indeterminate counts
                e = ex & (sub == s); pool_s = np.where(sub == s)[0]
                for cls in (1.0, 0.0, np.nan):
                    k = int((np.isnan(y[e]) if np.isnan(cls) else (y[e] == cls)).sum())
                    pool = pool_s[np.isnan(y[pool_s])] if np.isnan(cls) else pool_s[y[pool_s] == cls]
                    if k: parts.append(rng.choice(pool, min(k, len(pool)), replace=False))
            rec("size_submitter_class_matched", rep, np.sort(np.concatenate(parts)))
    return pd.DataFrame(rows)

def pair(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); rows = []
    cfg = {"aft_cfg": best(task, "aft_xgb"), "exactified_cfg": best(task, "abl_aft_exactified")}
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb")
        for cname, p in cfg.items():
            p = {k: v for k, v in p.items() if k != "drop_censored"}
            for treat, R in (("interval", A), ("collapse", E.exactify(A))):
                rows.append(dict(task=task, species=species, drug=drug, fold=fold, config=cname, treatment=treat,
                                 **score_real(fit_aft(p, Xa, R).predict(Xb), B, species, drug)))
    return pd.DataFrame(rows)

PARTS = dict(e2s=e2s, pair=pair)

def work(args):
    part, species, drug = args; p = os.path.join(OUT, part, tname(species, drug) + ".csv")
    if os.path.exists(p): return f"{p} exists"
    df = PARTS[part](species, drug); os.makedirs(os.path.dirname(p), exist_ok=True); df.to_csv(p + ".tmp", index=False); os.replace(p + ".tmp", p)
    return f"{p} {len(df)} rows"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", required=True, choices=list(PARTS)); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--tasks", type=int, default=0); a = ap.parse_args()
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]
    jobs = [(a.part, r.species, r.drug) for r in ts.itertuples()][: a.tasks or None]
    with mp.Pool(a.workers) as pool:
        for msg in pool.imap_unordered(work, jobs): print(msg, flush=True)
