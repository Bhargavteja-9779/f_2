#!/usr/bin/env python3
"""Amendment A10 X1 (causal repair) and X2 (reverse transfer / pooling). Registered in experiments/PREREGISTRATION.md (A10).
X1: AFT (stored aft_xgb config) trained on NCBI TRAIN subsets: exact / exact+minority-category censored / exact+count-matched random censored / all;
    scored on EBI and NCBI locked. X2: aft_xgb, abl_aft_drop_censored, binary_harmonised trained on EBI, on NCBI TRAIN + EBI, and (reference)
    on NCBI TRAIN; scored on NCBI locked; AMRFinderPlus rule on NCBI locked. Seeds 0-2. Output results/a10/units/<task>.json."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, json, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E

OUT = "results/a10"; SEEDS = range(3); ED = "CLSI 2026"


def cfg(task, method):
    root = "results/runs_a7" if method == "binary_harmonised" else "results/runs_v2"
    p = f"{root}/{task}__{method}/tuning.json"
    return json.load(open(p))["best"] if os.path.exists(p) else {}


def score(pb, te, sp, dr):
    ev = E.evaluate(pb, te, sp, dr, editions=[ED])
    return dict(bacc=ev.get(ED, {}).get("bacc"), ea_exact=ev.get("EA", {}).get("ea_exact"))


def fit_score(method, c, seed, tr, tests, sp, dr):
    out = {}
    Xs = {}
    for nm, te in tests.items():
        Xtr, Xte, _ = E.features(tr, te, method); Xs[nm] = (Xtr, Xte)
    for nm, te in tests.items():
        Xtr, Xte = Xs[nm]; pb = E.fit_predict(method, c, seed, Xtr, tr, Xte, te, sp, dr); out[nm] = score(pb, te, sp, dr)
    return out


def unit(row):
    sp, dr, task = row["species"], row["drug"], row["task"]
    path = f"{OUT}/units/{task}.json"
    if os.path.exists(path): return task, "exists"
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet").query("species == @sp and drug == @dr")
    s = pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "split"]]; d = d.merge(s, on="biosample")
    tr = d[d.split == "train"].reset_index(drop=True); lk = d[d.split == "locked_test"].reset_index(drop=True)
    eb = pd.read_parquet("data/ebi/ebi_long.parquet").query("species == @sp and drug == @dr").reset_index(drop=True)
    R = dict(task=task, species=sp, X1={}, X2={})
    # ---------- X1 ----------
    y, _ = E.truth_ns(tr, sp, dr, ED); ex = (tr.lo == tr.hi).values; cen = ~ex
    ye = y[ex & ~np.isnan(y)]; minority = 1.0 if (len(ye) == 0 or ye.mean() < 0.5) else 0.0
    rep = np.where(cen & (y == minority))[0]; R["X1_info"] = dict(minority=minority, n_exact=int(ex.sum()), n_repair=int(len(rep)), n_censored=int(cen.sum()))
    c = cfg(task, "aft_xgb"); X = {}
    for seed in SEEDS:
        rng = np.random.default_rng(1000 + seed); ctrl = rng.choice(np.where(cen)[0], size=len(rep), replace=False) if len(rep) else np.array([], int)
        arms = {"exact": np.where(ex)[0], "repair": np.r_[np.where(ex)[0], rep], "control": np.r_[np.where(ex)[0], ctrl], "all": np.arange(len(tr))}
        for a, idx in arms.items():
            sub = tr.iloc[np.sort(idx)].reset_index(drop=True)
            if len(sub) < 20: continue
            X.setdefault(a, {})[str(seed)] = fit_score("aft_xgb", c, seed, sub, {"ebi": eb, "locked": lk}, sp, dr)
    R["X1"] = X
    # ---------- X2 ----------
    pool = pd.concat([tr.drop(columns=["split"]), eb], ignore_index=True)
    for src, trn in (("ebi", eb), ("pooled", pool), ("ncbi", tr)):
        for m in ("aft_xgb", "abl_aft_drop_censored", "binary_harmonised"):
            if src == "ncbi" and m != "aft_xgb": continue
            for seed in SEEDS:
                R["X2"].setdefault(f"{src}__{m}", {})[str(seed)] = fit_score(m, cfg(task, m), seed, trn, {"locked": lk}, sp, dr)["locked"]
    R["X2"]["rule"] = {"0": score(E.fit_predict("amrfinder_rule", {}, 0, None, tr, None, lk, sp, dr), lk, sp, dr)}
    os.makedirs(f"{OUT}/units", exist_ok=True); json.dump(R, open(path + ".tmp", "w"), default=float); os.replace(path + ".tmp", path)
    return task, "done"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--only"); a = ap.parse_args()
    from access_log import log_access
    el = pd.read_csv("results/a8/eligible_tasks.csv"); el = el[el.eligible]
    if a.only: el = el[el.task == a.only]
    jobs = el.to_dict("records")
    with mp.Pool(a.workers) as pool:
        for task, st in pool.imap_unordered(unit, jobs):
            if st == "done":
                log_access(task, "aft_xgb_X1arms", "A10 X1 causal repair", sets="ebi_amr_portal_2026_07+locked_test")
                log_access(task, "X2_transfer_pool", "A10 X2 reverse transfer/pooling", sets="locked_test")
            print(task, st, flush=True)


if __name__ == "__main__":
    main()
