#!/usr/bin/env python3
"""Amendment A7 W2 (TRAIN only, no test access), corrected truth (A7/V1).
  sym     each arm with the configuration tuned for its own data handling on the same submitter-grouped folds:
          all/interval -> aft_xgb config; exact_only -> abl_aft_drop_censored config; collapse -> abl_aft_exactified config.
  nested  nested tuning inside every outer fold: 4 configurations sampled once from SPACE_AFT (seed 20261203, shared by
          all arms) x 2 submitter-grouped inner folds; selection by inner bAcc (CLSI 2026); then refit on the outer-train fold.
Usage: python scripts/a7_traincv.py --part sym|nested [--workers 4]   (resumable: one CSV per task under results/a7/<part>/)"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import argparse, sys, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from a3_traincv import tname, best, load_task, fit_aft, score_real, TASKS

OUT = "results/a7"; ARMS = ("interval", "collapse", "exact_only")


def arm_data(arm, A, Xa):
    if arm == "interval": return Xa, A
    if arm == "collapse": return Xa, E.exactify(A)
    ex = (A.lo.values == A.hi.values); return Xa[ex], A[ex].reset_index(drop=True)


def clean(p): return {k: v for k, v in p.items() if k != "drop_censored"}


def sym(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); rows = []
    cfg = dict(interval=best(task, "aft_xgb"), collapse=best(task, "abl_aft_exactified"), exact_only=best(task, "abl_aft_drop_censored"))
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb")
        for arm in ARMS:
            X, R = arm_data(arm, A, Xa)
            if len(R) < 20: continue
            rows.append(dict(task=task, species=species, drug=drug, fold=fold, arm=arm, n_fit=len(R),
                             **score_real(fit_aft(clean(cfg[arm]), X, R).predict(Xb), B, species, drug)))
    return pd.DataFrame(rows)


CFGS = E.sample_configs(E.SPACE_AFT, 4, seed=20261203)


def nested(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); rows = []
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb")
        inner = E.inner_folds(A, 2)
        for arm in ARMS:
            scores = []
            for c in CFGS:
                s = []
                for ia, ib in inner:
                    Ai, Bi = A.iloc[ia].reset_index(drop=True), A.iloc[ib].reset_index(drop=True)
                    Xi, Xj, _ = E.features(Ai, Bi, "aft_xgb"); X, R = arm_data(arm, Ai, Xi)
                    if len(R) < 20: continue
                    s.append(score_real(fit_aft(c, X, R).predict(Xj), Bi, species, drug).get("bacc", np.nan))
                scores.append(np.nanmean(s) if s and not np.all(np.isnan(s)) else -1)
            c = CFGS[int(np.argmax(scores))]; X, R = arm_data(arm, A, Xa)
            if len(R) < 20: continue
            rows.append(dict(task=task, species=species, drug=drug, fold=fold, arm=arm, n_fit=len(R), chosen=int(np.argmax(scores)),
                             **score_real(fit_aft(c, X, R).predict(Xb), B, species, drug)))
    return pd.DataFrame(rows)


PARTS = dict(sym=sym, nested=nested)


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
