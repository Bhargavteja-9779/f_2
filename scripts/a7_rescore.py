#!/usr/bin/env python3
"""Amendment A7: re-score every stored release prediction with the corrected CLSI binary label (E.truth_ns after A7).
Replicates E.evaluate exactly on the stored per-record predictions (p_ns per edition, pred_step) for locked_test,
locked_test_cluster_disjoint and external_temporal. Keeps the old file as metrics_pre_a7.json (once) and writes metrics.json.
Units refitted by the A7 release run (results/runs_a7) are copied over the runs_v2 unit (old files kept as *_pre_a7).
--check: recompute with the pre-A7 label rule on a sample and compare with the stored metrics (no writing).
Every task x method re-scored is appended to results/test_access_log.csv (reason 'A7 label correction (re-scoring)')."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, json, glob, shutil, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, ".")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.metrics import binary_metrics, ece, essential_agreement
from bpdrift.mic import step_interval

ROOT = os.environ.get("A7_ROOT", "results/runs_v2"); A7 = "results/runs_a7"; SETS = ["locked_test", "external_temporal"]


def old_truth(rte, species, drug, ed):
    bp = E.lookup(species, drug, ed)
    if bp is None: return np.full(len(rte), np.nan), None
    std = ed.split()[0]
    if std.upper().startswith("EUCAST"): c = np.array([categorise(l, h, bp["R"], bp["R"], std) for l, h in zip(rte.lo, rte.hi)])
    else: c = np.array([categorise(l, h, bp["S"], bp["R"], std) for l, h in zip(rte.lo, rte.hi)])
    return np.where(c == "S", 0.0, np.where(np.isin(c, ["I", "R"]), 1.0, np.nan)), bp


def labels(P, species, drug, truth):
    """Per edition: (y, bp, c3) for the rows of P; and step intervals."""
    L = {}
    for ed in E.EVAL_EDITIONS:
        y, bp = truth(P, species, drug, ed)
        if bp is None: continue
        c3 = np.array([categorise(l, h, bp["S"], bp["R"], ed.split()[0]) for l, h in zip(P.lo, P.hi)])
        L[ed] = (y, bp, c3)
    s = np.array([step_interval(l, h) for l, h in zip(P.lo, P.hi)])
    return L, s


def evaluate(P, L, s):
    out = {}
    for ed, (y, bp, c3) in L.items():
        col = f"p_ns_{ed.replace(' ', '_')}"
        if col not in P: continue
        p = P[col].values.astype(float); keep = ~np.isnan(y)
        if keep.sum() < 10 or len(np.unique(y[keep])) < 2: continue
        bm = binary_metrics(y[keep], p[keep]); bm["ece"] = ece(y[keep], p[keep]); bm["n_indeterminate"] = int((~keep).sum())
        pp = p >= 0.5; nR, nS = int((c3 == "R").sum()), int((c3 == "S").sum())
        bm.update(vme_std=float((~pp[c3 == "R"]).mean()) if nR else float("nan"), me_std=float(pp[c3 == "S"].mean()) if nS else float("nan"),
                  n_R=nR, n_S=nS, n_I=int((c3 == "I").sum()))
        out[ed] = bm
    st = P.pred_step.values.astype(float)
    if not np.all(np.isnan(st)):
        ea_all, n_all = essential_agreement(st, s[:, 0], s[:, 1]); ea_ex, n_ex = essential_agreement(st, s[:, 0], s[:, 1], exact_only=True)
        out["EA"] = dict(ea_interval=ea_all, n=n_all, ea_exact=ea_ex, n_exact=n_ex)
    return out


def task_units(task):
    return sorted(glob.glob(f"{ROOT}/{task}__*/*/seed_*/predictions.parquet"))


def species_drug(task):
    sp, dr = task.split("__"); return sp.replace("_", " "), dr.replace("_", " ")


def rescore_task(args):
    task, check = args; species, drug = species_drug(task)
    files = task_units(task)
    if not files: return task, 0, []
    cit = pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "cluster_in_train"]].set_index("biosample").cluster_in_train
    truth = old_truth if check else E.truth_ns
    cache = {}; done = 0; diffs = []; methods = set()
    for f in (files[::25] if check else files):
        unit = f.split("/")[2]; method = unit[len(task) + 2:]; sdir = os.path.dirname(f)
        a7dir = sdir.replace(ROOT, A7, 1)
        if not check and os.path.exists(os.path.join(a7dir, "DONE")):          # refitted unit: replace files, keep old
            for fn in ("metrics.json", "predictions.parquet", "config.yaml", "log.txt", "env.json"):
                if os.path.exists(os.path.join(sdir, fn)) and not os.path.exists(os.path.join(sdir, fn.replace(".", "_pre_a7.", 1))):
                    shutil.copy(os.path.join(sdir, fn), os.path.join(sdir, fn.replace(".", "_pre_a7.", 1)))
                shutil.copy(os.path.join(a7dir, fn), os.path.join(sdir, fn))
            methods.add(method); done += 1; continue
        P = pd.read_parquet(f); new = {}
        for s in SETS:
            Q = P[P.set == s].reset_index(drop=True)
            if Q.empty: continue
            key = (s, len(Q), Q.biosample.iloc[0])
            if key not in cache: cache[key] = labels(Q, species, drug, truth)
            new[s] = evaluate(Q, *cache[key])
            cd = ~cit.reindex(Q.biosample).fillna(True).values.astype(bool)
            if cd.sum() >= 30:
                Qc = Q[cd].reset_index(drop=True); kc = (s + "_cd", len(Qc), Qc.biosample.iloc[0])
                if kc not in cache: cache[kc] = labels(Qc, species, drug, truth)
                new[s + "_cluster_disjoint"] = evaluate(Qc, *cache[kc])
        mpath = os.path.join(sdir, "metrics.json"); old = json.load(open(mpath))
        if check:
            for s, eds in old.items():
                for ed, mm in eds.items():
                    for k in ("bacc", "vme", "ea_exact", "n_indeterminate"):
                        if k in mm and k in new.get(s, {}).get(ed, {}): diffs.append(abs(float(mm[k]) - float(new[s][ed][k])))
            continue
        bak = os.path.join(sdir, "metrics_pre_a7.json")
        if not os.path.exists(bak): shutil.copy(mpath, bak)
        json.dump(new, open(mpath, "w"), indent=1, default=float); methods.add(method); done += 1
    return task, done, (diffs if check else sorted(methods))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    tasks = sorted({os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(f)))).rsplit("__", 1)[0]
                    for f in glob.glob(f"{ROOT}/*__*/*/seed_0/predictions.parquet")})
    tasks = sorted({t for t in tasks if any(os.path.isdir(f"{ROOT}/{t}__{m}") for m in E.METHODS)})
    if not a.check:
        import run_all
    with mp.Pool(a.workers) as pool:
        for task, n, x in pool.imap_unordered(rescore_task, [(t, a.check) for t in tasks]):
            if a.check: print(task, n, "max abs diff", max(x) if x else None, flush=True)
            else:
                for m in x: run_all.log_test_access(task, m, SETS, "A7 label correction (re-scoring)")
                print(task, n, "units", flush=True)


if __name__ == "__main__":
    main()
