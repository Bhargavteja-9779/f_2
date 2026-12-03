#!/usr/bin/env python3
"""Amendment A5: real breakpoint editions as a natural experiment for the A4 mechanism (TRAIN only, no test access).
Per main task and inner fold: interval likelihood vs collapse-to-exact, both with the tuned aft_xgb configuration (seed 0);
validation-fold bAcc under every CLSI/EUCAST edition 2011-2026 with a breakpoint. Cells = (task, standard, S, R).
Output: results/a5/folds/<task>.csv (one row per fold x treatment x edition) and results/a5/cells.csv (indeterminate shares)."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import argparse, sys, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from bpdrift.metrics import binary_metrics
from a3_traincv import tname, best, load_task, fit_aft, TASKS

OUT = os.environ.get("A5_OUT", "results/a5")  # A7/W4: corrected-truth rerun uses A5_OUT=results/a7/a5
EDITIONS = [f"{s} {y}" for s in ("CLSI", "EUCAST") for y in range(2011, 2027)]

def bps(species, drug):
    out = {}
    for ed in EDITIONS:
        bp = E.lookup(species, drug, ed)
        if bp is not None: out[ed] = bp
    return out

def run(species, drug):
    task = tname(species, drug); tr = load_task(species, drug); B0 = bps(species, drug); rows = []
    p = {k: v for k, v in best(task, "aft_xgb").items() if k != "drop_censored"}
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        A, B = tr.iloc[a].reset_index(drop=True), tr.iloc[b].reset_index(drop=True)
        Xa, Xb, _ = E.features(A, B, "aft_xgb")
        for treat, R in (("interval", A), ("collapse", E.exactify(A))):
            pb = fit_aft(p, Xa, R).predict(Xb)
            for ed, bp in B0.items():
                y, _ = E.truth_ns(B, species, drug, ed); keep = ~np.isnan(y)
                n1, n0 = int((y[keep] == 1).sum()), int((y[keep] == 0).sum())
                o = dict(task=task, species=species, drug=drug, fold=fold, treatment=treat, edition=ed, standard=ed.split()[0],
                         S=bp["S"], R=bp["R"], n_pos=n1, n_neg=n0, n_indet_val=int((~keep).sum()))
                if n1 >= 10 and n0 >= 10:
                    pr = np.asarray(pb.p_ns(bp["S"], bp["R"], ed.split()[0]))
                    bm = binary_metrics(y[keep], pr[keep]); o.update(bacc=bm["bacc"], sens=bm["sens"], spec=bm["spec"])
                rows.append(o)
    return pd.DataFrame(rows)

def cells():
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]; rows = []
    for r in ts.itertuples():
        tr = load_task(r.species, r.drug)
        for ed, bp in bps(r.species, r.drug).items():
            y, _ = E.truth_ns(tr, r.species, r.drug, ed)
            rows.append(dict(task=tname(r.species, r.drug), species=r.species, drug=r.drug, edition=ed, standard=ed.split()[0],
                             S=bp["S"], R=bp["R"], n_train=len(tr), indeterminate_share=float(np.isnan(y).mean()),
                             ns_share=float(np.nanmean(y)) if (~np.isnan(y)).any() else np.nan))
    pd.DataFrame(rows).to_csv(f"{OUT}/cells.csv", index=False); print("cells written", len(rows))

def work(args):
    s, d = args; f = f"{OUT}/folds/{tname(s, d)}.csv"
    if os.path.exists(f): return f + " exists"
    df = run(s, d); df.to_csv(f + ".tmp", index=False); os.replace(f + ".tmp", f); return f"{f} {len(df)}"

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--tasks", type=int, default=0); a = ap.parse_args()
    os.makedirs(f"{OUT}/folds", exist_ok=True); cells()
    ts = pd.read_csv(TASKS); ts = ts[ts.selected]; jobs = [(r.species, r.drug) for r in ts.itertuples()][: a.tasks or None]
    with mp.Pool(a.workers) as pool:
        for m in pool.imap_unordered(work, jobs): print(m, flush=True)
