#!/usr/bin/env python3
"""R45-9/R45-11: report two test-set evaluations that were run but never reported.
(1) aft_hier_mono (monotone-constrained hierarchical AFT; amendment A1 ablation, results/runs, 69 logged accesses) minus aft_hier,
    CLSI 2026 bAcc, seed-averaged per task, on the A1 fresh tasks and on the main tasks.
(2) Registered secondary metric Brier score (CLSI 2026, threshold-free) for the v2 release methods (results/runs_v2), superseded truth.
Reads stored metrics.json only (no refit); logged once (Deviation D16 policy). Output: results/a7/r45_unreported.json"""
import glob, json, sys
sys.path.insert(0, "scripts"); sys.path.insert(0, "src")
import numpy as np, pandas as pd
from genus_inference import genus_level
from access_log import log_access

def load(root, method, metric):
    rows = []
    for f in glob.glob(f"{root}/*__{method}/*/seed_*/metrics.json"):
        task = f.split("/")[2].rsplit("__", 1)[0]; m = json.load(open(f))
        for ev in ["locked_test", "external_temporal"]:
            x = m.get(ev, {}).get("CLSI 2026")
            if x and metric in x: rows.append(dict(task=task, eval_set=ev, v=x[metric]))
    return pd.DataFrame(rows).groupby(["task", "eval_set"]).v.mean() if rows else pd.Series(dtype=float)

def species_of(tasks):
    ts = pd.concat([pd.read_csv("data/splits/task_selection.csv"), pd.read_csv("data/splits/task_selection_fresh.csv")])
    m = {f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}": r.species for r in ts.itertuples()}
    return [m[t] for t in tasks]

log_access("all_main_and_fresh_tasks", "aft_hier_mono+aft_hier+v2_methods", "R45 unreported evaluations (stored metrics, no refit)")
fresh = {f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in pd.read_csv("data/splits/task_selection_fresh.csv").itertuples()}
out = {"mono": {}, "brier": {}}
mono, hier = load("results/runs", "aft_hier_mono", "bacc"), load("results/runs", "aft_hier", "bacc")
J = pd.concat([mono.rename("mono"), hier.rename("hier")], axis=1).dropna().reset_index()
for ev in ["locked_test", "external_temporal"]:
    for name, sel in [("fresh", J.task.isin(fresh)), ("main", ~J.task.isin(fresh))]:
        x = J[(J.eval_set == ev) & sel]
        if len(x) >= 3: out["mono"][f"{ev}|{name}"] = dict(genus_level((x.mono - x.hier).values, species_of(x.task)), n_tasks=int(len(x)))
for m in ["aft_xgb", "binary_harmonised", "binary_deposited", "multiclass_xgb", "reg_exact_xgb", "linear_interval", "aft_hier", "binary_harmonised_hier", "majority"]:
    b = load("results/runs_v2", m, "brier")
    for ev in ["locked_test", "external_temporal"]:
        if len(b) and ev in b.index.get_level_values(1):
            v = b.xs(ev, level=1); out["brier"][f"{ev}|{m}"] = dict(mean=float(v.mean()), median=float(v.median()), n_tasks=int(len(v)))
json.dump(out, open("results/a7/r45_unreported.json", "w"), indent=1, default=float)
print(json.dumps({k: {kk: (round(vv.get("g", vv.get("mean", np.nan)), 4), vv.get("n_tasks")) for kk, vv in v.items()} for k, v in out.items()}, indent=1))
