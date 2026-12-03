#!/usr/bin/env python3
"""Amendment A8: frozen methods refitted on NCBI TRAIN (stored tuned configuration, seeds 0-9) and evaluated ONCE on the independent
EBI AMR Portal set (data/ebi/ebi_long.parquet, scripts/a8_ebi_build.py). Configurations: results/runs_a7/<task>__<method>/tuning.json for
the A7-refitted CLSI classifiers (binary_harmonised, binary_harmonised_hier), results/runs_v2/... for every other method.
Output: results/a8/units/<task>__<method>.json (per seed metrics), results/a8/predictions/<task>__<method>.parquet (seed-mean p/step).
Each task x method evaluated is logged in results/test_access_log.csv (reason 'A8 EBI external confirmation')."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, json, argparse, multiprocessing as mp
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E

METHODS = ["aft_xgb", "reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored", "linear_interval", "binary_harmonised",
           "amrfinder_rule", "majority", "aft_hier", "binary_harmonised_hier"]
A7CFG = {"binary_harmonised", "binary_harmonised_hier"}
OUT = "results/a8"; SEEDS = range(10)


def tname(s, d): return f"{s.replace(' ', '_')}__{d.replace(' ', '_')}"


def eligible(ebi, species, drug):
    r = ebi[(ebi.species == species) & (ebi.drug == drug)].reset_index(drop=True)
    if len(r) < 100: return r, False
    y, bp = E.truth_ns(r, species, drug, "CLSI 2026")
    if bp is None: return r, False
    return r, bool(np.nansum(y == 1) >= 10 and np.nansum(y == 0) >= 10)


def config(task, method):
    root = "results/runs_a7" if method in A7CFG else "results/runs_v2"
    p = f"{root}/{task}__{method}/tuning.json"
    return json.load(open(p))["best"] if os.path.exists(p) else {}


def unit(args):
    species, drug, method = args; task = tname(species, drug)
    path = f"{OUT}/units/{task}__{method}.json"
    if os.path.exists(path): return task, method, "exists"
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "split"]]
    tr = d[(d.species == species) & (d.drug == drug)].merge(sp, on="biosample"); tr = tr[tr.split == "train"].reset_index(drop=True)
    te = pd.read_parquet("data/ebi/ebi_long.parquet"); te = te[(te.species == species) & (te.drug == drug)].reset_index(drop=True)
    cfg = config(task, method); Xtr, Xte, _ = E.features(tr, te, method)
    res = {}; P = []; S = []
    for seed in SEEDS:
        pb = E.fit_predict(method, cfg, seed, Xtr, tr, Xte, te, species, drug)
        res[str(seed)] = E.evaluate(pb, te, species, drug)
        P.append({ed: np.asarray(pb.p_ns(bp["S"], bp["R"], ed.split()[0]), float) for ed in ("CLSI 2026", "EUCAST 2026")
                  if (bp := E.lookup(species, drug, ed)) is not None})
        S.append(np.asarray(pb.step, float) if pb.step is not None else np.full(len(te), np.nan))
        if method in ("amrfinder_rule", "majority"): break            # deterministic
    os.makedirs(f"{OUT}/units", exist_ok=True); os.makedirs(f"{OUT}/predictions", exist_ok=True)
    pr = pd.DataFrame({"biosample": te.biosample, "pred_step": np.nanmean(np.vstack(S), 0) if not np.all(np.isnan(np.vstack(S))) else np.nan})
    for ed in P[0]: pr[f"p_ns_{ed.replace(' ', '_')}"] = np.mean([p[ed] for p in P], 0)
    pr.to_parquet(f"{OUT}/predictions/{task}__{method}.parquet", index=False)
    json.dump(dict(task=task, method=method, config=cfg, n_train=len(tr), n_ebi=len(te), seeds=res), open(path + ".tmp", "w"), default=float)
    os.replace(path + ".tmp", path)
    return task, method, "done"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); a = ap.parse_args()
    from access_log import log_access
    ebi = pd.read_parquet("data/ebi/ebi_long.parquet")
    ts = pd.read_csv("data/splits/task_selection.csv"); ts = ts[ts.selected]
    elig = []
    for r in ts.itertuples():
        _, ok = eligible(ebi, r.species, r.drug)
        elig.append(dict(task=tname(r.species, r.drug), species=r.species, drug=r.drug, eligible=ok))
    os.makedirs(OUT, exist_ok=True); pd.DataFrame(elig).to_csv(f"{OUT}/eligible_tasks.csv", index=False)
    jobs = [(e["species"], e["drug"], m) for e in elig if e["eligible"] for m in METHODS]
    print(sum(e["eligible"] for e in elig), "eligible tasks;", len(jobs), "units", flush=True)
    logged = set()
    if os.path.exists("results/test_access_log.csv"):
        logged = {(x.split(",")[2], x.split(",")[3]) for x in open("results/test_access_log.csv") if "A8 EBI external confirmation" in x}
    with mp.Pool(a.workers) as pool:
        for task, method, st in pool.imap_unordered(unit, jobs):
            if st == "done" and (task, method) not in logged: log_access(task, method, "A8 EBI external confirmation", sets="ebi_amr_portal_2026_07")
            print(task, method, st, flush=True)


if __name__ == "__main__":
    main()
