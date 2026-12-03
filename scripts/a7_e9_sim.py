#!/usr/bin/env python3
"""Amendment A7 W3 (TRAIN design only, no test access): non-circular determinant-shift simulation.
Truth is not taken from any model fit: family shifts beta_f ~ Uniform{0..10} dilutions (not clipped to the panel), submitter
offsets ~ N(0, 1), intercept = median exact log2 MIC of non-carriers. Sub-additive epistasis:
latent = intercept + offset + max_f(beta_f X_f) + 0.5 * (sum_f beta_f X_f - max_f(beta_f X_f)); residuals resampled from the
empirical residuals of exactly measured TRAIN records around their submitter x genotype means (plus U(-0.5, 0.5) jitter);
step k = ceil(latent); censored at each submitter's real panel limits (A4/S1 panel_limits).
Estimand ('oracle'): additive shift from the same linear design fitted to the complete, uncensored simulated steps.
Estimators: interval likelihood (l2 = 1e-3), collapse to exact values, exact records only.
Output: results/a7/w3/<task>.csv (resumable)."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from a3_determinants import det_matrix, design, DATA, SPLITS, TASKS
from a4_e9_sim import panel_limits, censor, fit, NREP, SEED, L2_E9

OUT = "results/a7/w3"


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
    ex = tr.lo.values == tr.hi.values; k_ex = np.log2(tr.lo.values[ex])
    noncar = ex & (X.sum(1) == 0)
    b0 = float(np.median(np.log2(tr.lo.values[noncar]))) if noncar.sum() >= 5 else float(np.median(k_ex))
    geno = pd.Series([",".join(map(str, row.astype(int))) for row in X])
    grp = pd.Series(sub).astype(str) + "|" + geno
    e = pd.DataFrame(dict(g=grp[ex].values, k=k_ex)); e = e[e.groupby("g").k.transform("size") >= 2]
    res = (e.k - e.groupby("g").k.transform("mean")).values
    if len(res) < 20: res = k_ex - k_ex.mean()
    rng = np.random.default_rng(SEED + sum(map(ord, task)) + 7); rows = []
    subs = sorted(set(sub))
    for rep in range(NREP):
        beta = rng.integers(0, 11, nd).astype(float); off = dict(zip(subs, rng.normal(0, 1, len(subs))))
        B = X * beta; mx = B.max(1) if nd else 0.0
        mu = b0 + np.array([off[s] for s in sub]) + mx + 0.5 * (B.sum(1) - mx)
        T = mu + rng.choice(res, len(mu), replace=True) + rng.uniform(-0.5, 0.5, len(mu)); k = np.ceil(T).astype(float)
        full = pd.DataFrame(dict(lo=2.0 ** k, hi=2.0 ** k))
        R = censor(k, sub, lim); rc = ~np.isfinite(R.hi.values); exm = R.lo.values == R.hi.values
        est = dict(oracle=fit(Xd, full, nd, L2_E9)[0], interval=fit(Xd, R, nd, L2_E9)[0], collapse=fit(Xd, E.exactify(R), nd, L2_E9)[0])
        if exm.sum() >= 50: est["exact_only"] = fit(design(X[exm], sub[exm]), R[exm].reset_index(drop=True), nd, L2_E9)[0]
        for j, f in enumerate(fams):
            c = X[:, j] == 1
            r = dict(task=task, species=species, drug=drug, family=f, rep=rep, beta_generating=float(beta[j]), n_carriers=int(c.sum()),
                     share_carriers_right_censored=float(rc[c].mean()), share_carriers_exact=float(exm[c].mean()))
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
