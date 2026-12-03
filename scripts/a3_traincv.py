#!/usr/bin/env python3
"""Amendment A3 train-only experiments (no locked-test or external access).
  E1 controlled re-censoring of exact training MICs; E2 size-matched discard control; E5 AFT scale sensitivity.
Folds = experiment.inner_folds (submitter-grouped 5-fold CV on TRAIN). Hyperparameters = v2 tuned configs (results/runs_v2/*/tuning.json).
Usage: python scripts/a3_traincv.py --part e1|e2|e5 [--workers 4] [--tasks N]   (resumable: one CSV per task)"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import argparse, json, sys, math, multiprocessing as mp
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E, models as M
from bpdrift.mic import step_interval

DATA = "data/frozen/mic_long_v2.parquet"; SPLITS = "data/splits/isolate_splits.csv"; TASKS = "data/splits/task_selection.csv"
OUT = os.environ.get("BPD_A3_OUT", "results/a3")   # A7/W4: S2 recompute under v7 truth writes to results/a7/w4_e1
FRACS = [0.1, 0.25, 0.4]; SIDES = ["right", "left", "both"]; SCALES = [0.25, 0.5, 1.0, 1.5, 2.0]

def tname(sp, dr): return f"{sp.replace(' ', '_')}__{dr.replace(' ', '_')}"
def best(task, m): return json.load(open(f"results/runs_v2/{task}__{m}/tuning.json"))["best"]
def k_exact(rows): return np.round(np.log2(rows.lo.values)).astype(int)

def limits(k, f, side):
    """Panel limits from training-fold exact steps: U such that share(k > U) is closest to f; L such that share(k <= L) closest to f."""
    u = np.unique(k); U = L = None
    if side in ("right", "both"): U = int(u[np.argmin([abs((k > x).mean() - f) for x in u])])
    if side in ("left", "both"): L = int(u[np.argmin([abs((k <= x).mean() - f) for x in u])])
    if U is not None and L is not None and L >= U: L = U - 1
    return U, L

def censor(rows, U, L):
    r = rows.copy(); k = k_exact(r); lo = r.lo.values.astype(float).copy(); hi = r.hi.values.astype(float).copy()
    if U is not None:
        m = k > U; lo[m] = 2.0 ** (U + 1); hi[m] = np.inf          # '>2^U' stored as lower bound 2x (parse convention)
    if L is not None:
        m = k <= L; lo[m] = 0.0; hi[m] = 2.0 ** L                    # '<=2^L'
    r["lo"] = lo; r["hi"] = hi; return r

def collapse(rows, left_half=False):
    r = E.exactify(rows)
    if left_half:
        m = (rows.lo.values <= 0); r.loc[m, "lo"] = r.loc[m, "lo"] / 2.0; r.loc[m, "hi"] = r.loc[m, "hi"] / 2.0
    return r

def fit_aft(params, Xa, A, seed=0):
    return M.AFTBoost(seed=seed, **params).fit(Xa, A)

def score_exact(pb, B, species, drug):
    """Validation rows are exact: EA, MAE, bias on steps; bAcc CLSI 2026."""
    k = k_exact(B); s = np.asarray(pb.step, float); err = s - k
    out = dict(ea_exact=float((np.abs(err) <= 1).mean()), mae=float(np.abs(err).mean()), bias=float(err.mean()), n_val=len(B))
    ev = E.evaluate(pb, B, species, drug, editions=[E.PRIMARY_EDITION])
    out["bacc"] = ev[E.PRIMARY_EDITION]["bacc"] if E.PRIMARY_EDITION in ev else float("nan")
    return out

def score_real(pb, B, species, drug):
    ev = E.evaluate(pb, B, species, drug, editions=[E.PRIMARY_EDITION]); o = {}
    if E.PRIMARY_EDITION in ev: o.update(bacc=ev[E.PRIMARY_EDITION]["bacc"], ece=ev[E.PRIMARY_EDITION]["ece"])
    if "EA" in ev: o.update(ea_interval=ev["EA"]["ea_interval"], ea_exact=ev["EA"]["ea_exact"], n_exact=ev["EA"]["n_exact"])
    o["n_val"] = len(B); return o

def load_task(species, drug):
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split"]], on="biosample")
    return d[d.split == "train"].reset_index(drop=True)

def e1(species, drug):
    task = tname(species, drug); tr = load_task(species, drug)
    ex = tr[tr.lo == tr.hi].reset_index(drop=True)
    if len(ex) < 200 or ex.submitter.nunique() < 3: return pd.DataFrame([dict(task=task, skipped="fewer than 200 exact records or 3 submitters")])
    pa = best(task, "aft_xgb"); pr = best(task, "reg_exact_xgb"); rows = []
    rng = np.random.default_rng(20261202)
    for fold, (a, b) in enumerate(E.inner_folds(ex, 5)):
        A0, B = ex.iloc[a].reset_index(drop=True), ex.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A0, B, "aft_xgb"); kA = k_exact(A0)
        scen = [("none", 0.0)] + [(s, f) for s in SIDES for f in FRACS]
        for side, f in scen:
            U, L = limits(kA, f, side) if f > 0 else (None, None)
            A = censor(A0, U, L); cens = ~(A.lo.values == A.hi.values)
            base = dict(task=task, species=species, drug=drug, fold=fold, side=side, frac=f, U=U, L=L, realised_frac=float(cens.mean()), n_train=len(A))
            def rec(treat, pb, n): rows.append(dict(base, treatment=treat, n_fit=n, **score_exact(pb, B, species, drug)))
            rec("interval", fit_aft(pa, Xa, A).predict(Xb), len(A))
            rec("reg_exact", M.RegExact(seed=0, **pr).fit(Xa, A).predict(Xb), len(A))
            if f == 0: continue
            rec("collapse", fit_aft(pa, Xa, collapse(A)).predict(Xb), len(A))
            rec("collapse_half", fit_aft(pa, Xa, collapse(A, left_half=True)).predict(Xb), len(A))
            keep = ~cens
            if keep.sum() >= 20:
                rec("drop", fit_aft(pa, Xa[keep], A[keep].reset_index(drop=True)).predict(Xb), int(keep.sum()))
                idx = np.sort(rng.choice(len(A), int(keep.sum()), replace=False))
                rec("size_matched", fit_aft(pa, Xa[idx], A.iloc[idx].reset_index(drop=True)).predict(Xb), len(idx))
    return pd.DataFrame(rows)

def e2(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); pa = best(task, "aft_xgb"); rows = []
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb"); ex = (A.lo.values == A.hi.values); nE = int(ex.sum())
        y, _ = E.truth_ns(A, species, drug, E.PRIMARY_EDITION)
        base = dict(task=task, species=species, drug=drug, fold=fold, n_all=len(A), n_exact=nE, exact_share=float(ex.mean()))
        def rec(treat, rep, idx):
            o = score_real(fit_aft(pa, Xa[idx], A.iloc[idx].reset_index(drop=True)).predict(Xb), B, species, drug)
            yy = y[idx]; rows.append(dict(base, treatment=treat, rep=rep, n_fit=len(idx), prev_fit=float(np.nanmean(yy)) if np.isfinite(yy).any() else float("nan"), **o))
        rec("all", 0, np.arange(len(A)))
        if nE < 20: continue
        rec("exact_only", 0, np.where(ex)[0])
        yE = y[ex]; pE = np.nanmean(yE) if np.isfinite(yE).any() else float("nan")
        for rep in range(5):
            rng = np.random.default_rng(1000 * rep + 7)
            rec("size_matched", rep, np.sort(rng.choice(len(A), nE, replace=False)))
            # size- and class-matched: same n and same CLSI 2026 NS share as the exact-only set (indeterminate records drawn in their exact-only share)
            if np.isfinite(pE):
                parts = []; nI = int(round(nE * np.isnan(yE).mean())); nD = nE - nI; nNS = int(round(nD * pE))
                for cls, n in [(1.0, nNS), (0.0, nD - nNS)]:
                    pool = np.where(y == cls)[0]; parts.append(rng.choice(pool, min(n, len(pool)), replace=False))
                pool = np.where(np.isnan(y))[0]; parts.append(rng.choice(pool, min(nI, len(pool)), replace=False))
                rec("size_class_matched", rep, np.sort(np.concatenate(parts)))
    return pd.DataFrame(rows)

def e5(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); pa = best(task, "aft_xgb"); rows = []
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb")
        lo, hi = M._bounds(B)
        for sc in SCALES:
            m = fit_aft(dict(pa, scale=sc), Xa, A); pb = m.predict(Xb)
            # validation interval negative log-likelihood of the latent T (ln scale) under the fitted AFT distribution
            mu, s, fam = pb.dist; F = M.norm.cdf if fam == "normal" else M.logistic.cdf
            Fu = np.where(np.isfinite(hi), F((np.log(np.where(np.isfinite(hi), hi, 1.0)) - mu) / s), 1.0)
            Fl = np.where(lo > 0, F((np.log(np.where(lo > 0, lo, 1.0)) - mu) / s), 0.0)
            nll = float(-np.log(np.clip(Fu - Fl, 1e-12, 1)).mean())
            rows.append(dict(task=task, species=species, drug=drug, fold=fold, scale=sc, tuned_scale=pa["scale"], dist=pa["dist"], val_nll=nll, **score_real(pb, B, species, drug)))
    return pd.DataFrame(rows)

PARTS = dict(e1=e1, e2=e2, e5=e5)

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
