#!/usr/bin/env python3
"""Run the pre-registered study.
  python run_all.py --mode quick                      # minutes on CPU; dev evaluation only (inner-CV on TRAIN), exercises every code path
  python run_all.py --mode full --release --reason "pre-registered release run v1"   # locked_test + external_temporal
Resumable by default: a unit (task × method) with tuning.json is not re-tuned; a seed with a DONE marker is skipped.
The locked test and external sets are only evaluated with --release and a reason; each access is appended to results/test_access_log.csv."""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import argparse, json, sys, time, datetime, subprocess, multiprocessing as mp
sys.path.insert(0, "src")
import numpy as np, pandas as pd, yaml
from bpdrift import experiment as E

DATA = "data/frozen/mic_long_v2.parquet"  # amendment A2 (v1 kept for the v1/A1 record)
SPLITS = "data/splits/isolate_splits.csv"; TASKS = "data/splits/task_selection.csv"

def git_commit():
    try: return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception: return "unknown"

def log_test_access(task, method, sets, reason):
    p = "results/test_access_log.csv"; new = not os.path.exists(p)
    with open(p, "a") as f:
        if new: f.write("timestamp_utc,commit,task,method,sets,reason\n")
        f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')},{git_commit()},{task},{method},{'+'.join(sets)},\"{reason}\"\n")

def run_unit(args):
    (species, drug, method, cfg) = args
    task = f"{species.replace(' ', '_')}__{drug.replace(' ', '_')}"
    d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
    d = d[(d.species == species) & (d.drug == drug)].merge(sp[["biosample", "split", "cluster_in_train"]], on="biosample")
    tr = d[d.split == "train"].reset_index(drop=True)
    lab = E.labels_for(method, tr, species, drug)
    if lab is not None and (np.isnan(lab).all() or len(np.unique(lab[~np.isnan(lab)])) < 2):
        return f"{task} {method} SKIPPED (labels unavailable for this edition)"
    udir = os.path.join(cfg["out"], f"{task}__{method}"); os.makedirs(udir, exist_ok=True)
    tp = os.path.join(udir, "tuning.json")
    t0 = time.time()
    if os.path.exists(tp): tun = json.load(open(tp))
    else:
        best, hist = E.tune(method, tr, species, drug, cfg["n_configs"], cfg["n_folds"])
        tun = dict(best=best, history=hist, n_configs=cfg["n_configs"], n_folds=cfg["n_folds"], seconds=round(time.time() - t0, 1))
        json.dump(tun, open(tp, "w"), indent=1, default=str)
    best = tun["best"]
    h = E.chash(dict(method=method, best=best, data=DATA, task=task, mode=cfg["mode"], release=cfg["release"]))
    sets = ["locked_test", "external_temporal"] if cfg["release"] else ["dev_oof"]
    logged = False
    for seed in cfg["seeds"]:
        sdir = os.path.join(udir, h, f"seed_{seed}")
        if os.path.exists(os.path.join(sdir, "DONE")): continue
        if cfg["release"] and not logged: log_test_access(task, method, sets, cfg["reason"]); logged = True
        os.makedirs(sdir, exist_ok=True); t1 = time.time(); metrics = {}; preds = []
        if cfg["release"]:
            for s in sets:
                te = d[d.split == s].reset_index(drop=True)
                if len(te) < 10: continue
                Xtr, Xte, nf = E.features(tr, te, method)
                pb = E.fit_predict(method, best, seed, Xtr, tr, Xte, te, species, drug)
                metrics[s] = E.evaluate(pb, te, species, drug)
                cd = te[~te.cluster_in_train].reset_index(drop=True)
                if len(cd) >= 30:
                    idx = np.where(~te.cluster_in_train.values)[0]
                    metrics[s + "_cluster_disjoint"] = E.evaluate(subset(pb, idx), cd, species, drug)
                preds.append(pred_frame(pb, te, s, species, drug))
        else:
            oof_parts = []
            for k, (a, b) in enumerate(E.inner_folds(tr, cfg["n_folds"])):
                A, B = tr.iloc[a], tr.iloc[b]
                Xa, Xb, nf = E.features(A, B, method)
                pb = E.fit_predict(method, best, seed, Xa, A, Xb, B, species, drug)
                metrics[f"dev_fold{k}"] = E.evaluate(pb, B, species, drug)
                preds.append(pred_frame(pb, B, f"dev_fold{k}", species, drug))
        pd.concat(preds).to_parquet(os.path.join(sdir, "predictions.parquet"), compression="zstd")
        json.dump(metrics, open(os.path.join(sdir, "metrics.json"), "w"), indent=1, default=float)
        yaml.safe_dump(dict(species=species, drug=drug, method=method, params=best, seed=seed, mode=cfg["mode"], release=cfg["release"], data=DATA, splits=SPLITS, config_hash=h, commit=git_commit()), open(os.path.join(sdir, "config.yaml"), "w"))
        json.dump(E.env_info(), open(os.path.join(sdir, "env.json"), "w"))
        open(os.path.join(sdir, "log.txt"), "w").write(f"{task} {method} seed={seed} seconds={time.time() - t1:.1f} tuning_seconds={tun.get('seconds')}\n")
        open(os.path.join(sdir, "DONE"), "w").write(datetime.datetime.now(datetime.timezone.utc).isoformat())
    return f"{task} {method} {time.time() - t0:.0f}s"

class _Sub:
    def __init__(self, pb, idx): self.pb, self.idx = pb, idx
    @property
    def step(self): return None if self.pb.step is None else np.asarray(self.pb.step)[self.idx]
    def p_ns(self, *a, **k):
        p = self.pb.p_ns(*a, **k); return None if p is None else np.asarray(p)[self.idx]
def subset(pb, idx): return _Sub(pb, idx)

def pred_frame(pb, te, s, species, drug):
    out = pd.DataFrame(dict(biosample=te.biosample.values, set=s, lo=te.lo.values, hi=te.hi.values, deposited=te.deposited.values, submitter=te.submitter.values))
    out["pred_step"] = np.asarray(pb.step, float) if pb.step is not None else np.nan
    for ed in E.EVAL_EDITIONS:
        bp = E.lookup(species, drug, ed)
        if bp is not None: out[f"p_ns_{ed.replace(' ', '_')}"] = np.asarray(pb.p_ns(bp["S"], bp["R"], ed.split()[0]), float).astype(np.float32)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["quick", "full"], default="quick")
    ap.add_argument("--release", action="store_true"); ap.add_argument("--reason", default="")
    ap.add_argument("--resume", action="store_true", default=True)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 0))
    ap.add_argument("--out", default="results/runs_v2")
    ap.add_argument("--methods", default=""); ap.add_argument("--tasks", default=""); ap.add_argument("--taskset", default="main", choices=["main", "fresh"])
    a = ap.parse_args()
    if a.release and not a.reason.strip():
        sys.exit("Refusing: --release requires --reason (test-set lock, MASTER_PROMPT F.2b)")
    t = pd.read_csv(TASKS if a.taskset == "main" else "data/splits/task_selection_fresh.csv"); t = t[t.selected]
    methods = list(E.METHODS)
    if a.mode == "quick":
        cfg = dict(mode="quick", n_configs=2, n_folds=2, seeds=[0, 1], out="results/runs_quick", release=False, reason="")
        t = t[(t.species == "Klebsiella pneumoniae") & t.drug.isin(["amikacin", "ciprofloxacin"])]
        if a.release: sys.exit("quick mode never touches the locked test")
    else:
        cfg = dict(mode="full", n_configs=12, n_folds=5, seeds=list(range(10)), out=a.out, release=a.release, reason=a.reason)
    if a.methods: methods = a.methods.split(",")
    if a.tasks: t = t[t.apply(lambda r: f"{r.species}|{r.drug}" in a.tasks.split(","), axis=1)]
    units = [(r.species, r.drug, m, cfg) for r in t.itertuples() for m in methods]
    # skip methods whose label edition is unavailable for the task
    os.makedirs(cfg["out"], exist_ok=True); os.makedirs("results", exist_ok=True)
    print(f"{len(units)} units, workers={a.workers}", flush=True)
    with mp.Pool(a.workers) as pool:
        for msg in pool.imap_unordered(run_unit, units): print(msg, flush=True)

if __name__ == "__main__": main()
