#!/usr/bin/env python3
"""Amendment A6 (TRAIN only, no test access): robustness of the determinant-shift finding.
T1: A4/S1 known-truth simulation with misspecified residuals (logistic, Student t3; scaled to the S1 residual SD).
T2: real exactly measured MICs re-censored synthetically (right 0.25 / right 0.40 / two-sided 0.25+0.25); reference shifts
    from the uncensored fit on the same exact records. Outputs: results/a6/t1/<task>__<dist>.csv, results/a6/t2/<task>.csv."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, math, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from a3_determinants import det_matrix, design, fit_shift, DATA, SPLITS, TASKS
from a4_e9_sim import panel_limits, censor, fit, NREP, SEED, L2_E9, L2_RIDGE, BETA_CLIP

OUT = "results/a6"


def tname(s, d): return f"{s.replace(' ', '_')}__{d.replace(' ', '_')}"


def train(species, drug):
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split"]], on="biosample")
    return d[d.split == "train"].reset_index(drop=True)


def resid(rng, dist, sigma, n):
    if dist == "logistic": return rng.logistic(0, sigma * math.sqrt(3) / math.pi, n)          # SD = sigma
    if dist == "t3": return rng.standard_t(3, n) * sigma / math.sqrt(3.0)                        # SD = sigma
    raise ValueError(dist)


def t1(args):
    species, drug, dist = args; task = tname(species, drug); p = f"{OUT}/t1/{task}__{dist}.csv"
    if os.path.exists(p): return f"{p} exists"
    tr = train(species, drug); X, fams = det_matrix(tr, drug); os.makedirs(f"{OUT}/t1", exist_ok=True)
    if not fams:
        pd.DataFrame([dict(task=task, dist=dist, skipped="no family")]).to_csv(p, index=False); return f"{task} {dist} skipped"
    sub = tr.submitter.values; nd = X.shape[1]; Xd = design(X, sub); lim = panel_limits(tr)
    w0, m0 = fit(Xd, tr[["lo", "hi"]], nd, L2_RIDGE)                 # identical generating model to A4/S1
    beta = np.clip(w0[:nd], *BETA_CLIP); gamma = m0.w[nd:Xd.shape[1]]; b0 = m0.w[Xd.shape[1]]; sigma = math.exp(m0.w[Xd.shape[1] + 1])
    mu = X @ beta + Xd[:, nd:] @ gamma + b0
    rng = np.random.default_rng(SEED + sum(map(ord, task)) + (1 if dist == "logistic" else 2)); rows = []
    for rep in range(NREP):
        k = np.ceil(mu + resid(rng, dist, sigma, len(mu))).astype(float)
        R = censor(k, sub, lim); rc = ~np.isfinite(R.hi.values); ex = R.lo.values == R.hi.values
        est = dict(interval=fit(Xd, R, nd, L2_E9)[0], interval_ridge=fit(Xd, R, nd, L2_RIDGE)[0], collapse=fit(Xd, E.exactify(R), nd, L2_E9)[0])
        if ex.sum() >= 50: est["exact_only"] = fit(design(X[ex], sub[ex]), R[ex].reset_index(drop=True), nd, L2_E9)[0]
        for j, f in enumerate(fams):
            c = X[:, j] == 1
            r = dict(task=task, species=species, drug=drug, dist=dist, family=f, rep=rep, true_shift=float(beta[j]), sigma=sigma,
                     n_carriers=int(c.sum()), share_carriers_right_censored=float(rc[c].mean()))
            for t, w in est.items(): r[f"est_{t}"] = float(w[j])
            rows.append(r)
    pd.DataFrame(rows).to_csv(p + ".tmp", index=False); os.replace(p + ".tmp", p); return f"{task} {dist} {len(fams)} families"


def t2(args):
    species, drug = args; task = tname(species, drug); p = f"{OUT}/t2/{task}.csv"
    if os.path.exists(p): return f"{p} exists"
    os.makedirs(f"{OUT}/t2", exist_ok=True)
    tr = train(species, drug); tr = tr[tr.lo == tr.hi].reset_index(drop=True)
    if len(tr) < 200 or tr.submitter.nunique() < 3:
        pd.DataFrame([dict(task=task, skipped="fewer than 200 exact records or 3 submitters")]).to_csv(p, index=False); return f"{task} skipped"
    X, fams = det_matrix(tr, drug)
    if not fams:
        pd.DataFrame([dict(task=task, skipped="no family")]).to_csv(p, index=False); return f"{task} skipped"
    sub = tr.submitter.values; Xd = design(X, sub); nd = X.shape[1]
    ref = fit_shift(Xd, tr, nd); k = np.round(np.log2(tr.lo.values)).astype(int); u = np.unique(k); rows = []

    def cut(f, upper=True):
        return int(u[np.argmin([abs(((k > x) if upper else (k <= x)).mean() - f) for x in u])])
    for scen in ("right25", "right40", "both25"):
        f = 0.40 if scen == "right40" else 0.25
        U = cut(f, True); lo = tr.lo.values.astype(float).copy(); hi = tr.hi.values.astype(float).copy()
        mr = k > U; lo[mr] = 2.0 ** (U + 1); hi[mr] = np.inf
        ml = np.zeros(len(k), bool)
        if scen == "both25":
            L = cut(0.25, False); ml = (k <= L) & ~mr; lo[ml] = 0.0; hi[ml] = 2.0 ** L
        r = tr.copy(); r["lo"] = lo; r["hi"] = hi
        wi = fit_shift(Xd, r, nd); wc = fit_shift(Xd, E.exactify(r), nd)
        for j, fa in enumerate(fams):
            c = X[:, j] == 1
            rows.append(dict(task=task, species=species, drug=drug, scenario=scen, family=fa, ref_shift=float(ref[j]), est_interval=float(wi[j]),
                             est_collapse=float(wc[j]), share_carriers_right_censored=float(mr[c].mean()), share_carriers_left_censored=float(ml[c].mean()),
                             n_carriers=int(c.sum()), realised_right=float(mr.mean()), realised_left=float(ml.mean())))
    pd.DataFrame(rows).to_csv(p + ".tmp", index=False); os.replace(p + ".tmp", p); return f"{task} t2 {len(fams)} families"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", choices=["t1", "t2"], required=True)
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--tasks", type=int, default=0); a = ap.parse_args()
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]; base = [(r.species, r.drug) for r in ts.itertuples()][: a.tasks or None]
    jobs = [(s, d, dist) for s, d in base for dist in ("logistic", "t3")] if a.part == "t1" else base
    with mp.Pool(a.workers) as pool:
        for m in pool.imap_unordered(t1 if a.part == "t1" else t2, jobs): print(m, flush=True)
