#!/usr/bin/env python3
"""Amendment A4 S1: known-truth simulation for the A3/E9 determinant MIC-shift analysis (TRAIN covariates only, no test access).
For each E9 task: keep the real training design (drug-relevant determinant families with >=20 carriers, submitter fixed
effects) and each submitter's real panel limits; simulate latent log2 MIC = submitter intercept + X beta_true + N(0, sigma^2)
with beta_true and intercepts from a ridge-penalised interval fit to the real data (beta clipped to [0, 8] dilutions, sigma from
that fit), round up to the two-fold step, censor at the submitter's panel limits, and refit with every E9 treatment:
interval likelihood (E9 setting, l2 = 1e-3), interval likelihood with ridge l2 = 1 (A4 penalised variant), collapse to exact
values, exact records only. Output: per task x replicate x family: true shift, estimates, censoring shares.
Output: results/a4/e9sim/<task>.csv (resumable)."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, math, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E, models as M
from a3_determinants import det_matrix, design, DATA, SPLITS, TASKS

OUT = "results/a4/e9sim"; NREP = 20; SEED = 20261203; L2_E9 = 1e-3; L2_RIDGE = 1.0; BETA_CLIP = (0.0, 8.0)

def panel_limits(tr):
    """Per submitter: lowest reportable step L (readings at or below are '<= 2^L') and highest exact step U
    (readings above are '> 2^U'); modal limit over that submitter's censored records, else its exact extremes."""
    from bpdrift.mic import step_interval
    a = np.array([step_interval(l, h)[0] for l, h in zip(tr.lo, tr.hi)]); b = np.array([step_interval(l, h)[1] for l, h in zip(tr.lo, tr.hi)])
    out = {}
    for s, g in pd.DataFrame(dict(s=tr.submitter.values, a=a, b=b)).groupby("s"):
        ex = g[np.isfinite(g.a) & np.isfinite(g.b) & (g.a == g.b)].a
        lc = g[~np.isfinite(g.a)].b; rc = g[~np.isfinite(g.b)].a          # '<= 2^b' ; '>= step a' (a = first step above the panel)
        L = lc.mode().iloc[0] if len(lc) else (ex.min() if len(ex) else -6)
        U = (rc.mode().iloc[0] - 1) if len(rc) else (ex.max() if len(ex) else 8)
        if U < L: U = L
        out[s] = (float(L), float(U))
    return out

def censor(y_step, sub, lim):
    """Two-fold step k with panel (L, U): k <= L -> '<= 2^L' ; k > U -> '> 2^U' (lo = 2^(U+1), hi = inf) ; else exact 2^k."""
    L = np.array([lim[s][0] for s in sub]); U = np.array([lim[s][1] for s in sub])
    lo = np.where(y_step <= L, 0.0, np.where(y_step > U, 2.0 ** (U + 1), 2.0 ** y_step))
    hi = np.where(y_step <= L, 2.0 ** L, np.where(y_step > U, np.inf, 2.0 ** y_step))
    return pd.DataFrame(dict(lo=lo, hi=hi))

def fit(Xd, rows, nd, l2):
    m = M.LinearInterval(l2=l2).fit(Xd, rows); return m.w[:nd], m

def run(args):
    species, drug = args; task = f"{species.replace(' ', '_')}__{drug.replace(' ', '_')}"; p = os.path.join(OUT, task + ".csv")
    if os.path.exists(p): return f"{p} exists"
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split"]], on="biosample")
    tr = d[d.split == "train"].reset_index(drop=True)
    X, fams = det_matrix(tr, drug); os.makedirs(OUT, exist_ok=True)
    if not fams:
        pd.DataFrame([dict(task=task, skipped="no family")]).to_csv(p, index=False); return f"{task} skipped"
    sub = tr.submitter.values; nd = X.shape[1]; Xd = design(X, sub); lim = panel_limits(tr)
    # generating model: ridge-penalised interval fit to the real data
    w0, m0 = fit(Xd, tr[["lo", "hi"]], nd, L2_RIDGE)
    beta = np.clip(w0[:nd], *BETA_CLIP); gamma = m0.w[nd:Xd.shape[1]]; b0 = m0.w[Xd.shape[1]]; sigma = math.exp(m0.w[Xd.shape[1] + 1])
    mu = X @ beta + Xd[:, nd:] @ gamma + b0
    rng = np.random.default_rng(SEED + sum(map(ord, task))); rows = []
    for rep in range(NREP):
        T = mu + rng.normal(0, sigma, len(mu)); k = np.ceil(T).astype(float)    # step k: T in (k-1, k] on log2 scale
        R = censor(k, sub, lim); rc = ~np.isfinite(R.hi.values); ex = R.lo.values == R.hi.values
        est = {}
        est["interval"] = fit(Xd, R, nd, L2_E9)[0]
        est["interval_ridge"] = fit(Xd, R, nd, L2_RIDGE)[0]
        est["collapse"] = fit(Xd, E.exactify(R), nd, L2_E9)[0]
        if ex.sum() >= 50:
            Xe = X[ex]; est["exact_only"] = fit(design(Xe, sub[ex]), R[ex].reset_index(drop=True), nd, L2_E9)[0]
        for j, f in enumerate(fams):
            c = X[:, j] == 1
            r = dict(task=task, species=species, drug=drug, family=f, rep=rep, true_shift=float(beta[j]), sigma=sigma,
                     n_carriers=int(c.sum()), share_carriers_right_censored=float(rc[c].mean()), share_carriers_exact=float(ex[c].mean()),
                     n_carriers_exact=int((ex & c).sum()))
            for t, w in est.items(): r[f"est_{t}"] = float(w[j])
            rows.append(r)
    pd.DataFrame(rows).to_csv(p + ".tmp", index=False); os.replace(p + ".tmp", p)
    return f"{task} {len(fams)} families"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--tasks", type=int, default=0); a = ap.parse_args()
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]
    jobs = [(r.species, r.drug) for r in ts.itertuples()][: a.tasks or None]
    with mp.Pool(a.workers) as pool:
        for msg in pool.imap_unordered(run, jobs): print(msg, flush=True)
