#!/usr/bin/env python3
"""Amendment A4 S8 summary: multiclass_xgb EUCAST 2026 metrics before (results/runs_v2) and after (results/runs_a4) the
positive-class fix; CLSI metrics must be unchanged. Seed-averaged per task; species-cluster comparison of AFT - multiclass.
Output: results/a4/s8_multiclass.json (no new test access: reads stored metrics.json of logged release runs)."""
import glob, json, sys
sys.path.insert(0, "scripts")
import numpy as np, pandas as pd

def load(root, method):
    rows = []
    for f in glob.glob(f"{root}/*__{method}/*/seed_*/metrics.json"):
        task = f.split("/")[2].rsplit("__", 1)[0]; m = json.load(open(f))
        for ev in ["locked_test", "external_temporal"]:
            for ed in ["CLSI 2026", "EUCAST 2026"]:
                x = m.get(ev, {}).get(ed)
                if x and "bacc" in x: rows.append(dict(task=task, eval_set=ev, edition=ed, bacc=x["bacc"]))
    return pd.DataFrame(rows).groupby(["task", "eval_set", "edition"]).bacc.mean() if rows else pd.Series(dtype=float)

ns = {}; exec(compile(open("scripts/a3_statistics.py").read().split("\nS = {}\n")[0], "a3s", "exec"), ns)
a4 = open("scripts/a4_statistics.py").read(); exec(compile("import itertools, math\nfrom scipy.stats import t as tdist\n" + a4[a4.index("def species_level"):a4.index("def kS")], "a4s", "exec"), ns)
both = ns["both"]
old, new, aft = load("results/runs_v2", "multiclass_xgb"), load("results/runs_a4", "multiclass_xgb"), load("results/runs_v2", "aft_xgb")
tasks = pd.read_csv("data/splits/task_selection.csv").query("selected"); sp = {f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}": r.species for r in tasks.itertuples()}
out = {}
for ev in ["locked_test", "external_temporal"]:
    for ed in ["CLSI 2026", "EUCAST 2026"]:
        J = pd.concat([old.xs((ev, ed), level=[1, 2]).rename("old"), new.xs((ev, ed), level=[1, 2]).rename("new"), aft.xs((ev, ed), level=[1, 2]).rename("aft")], axis=1).dropna()
        J = J[J.index.isin(sp)]; s = [sp[t] for t in J.index]
        out[f"{ev}|{ed}"] = dict(n_tasks=int(len(J)), multiclass_old_mean=float(J.old.mean()), multiclass_new_mean=float(J.new.mean()), max_abs_change=float((J.new - J.old).abs().max()),
                                 aft_minus_multiclass_new=both((J.aft - J.new).values, s, "bacc"), aft_minus_multiclass_old=both((J.aft - J.old).values, s, "bacc"))
json.dump(out, open("results/a4/s8_multiclass.json", "w"), indent=1, default=float); print(json.dumps({k: (v["n_tasks"], round(v["multiclass_old_mean"], 3), round(v["multiclass_new_mean"], 3), round(v["max_abs_change"], 3)) for k, v in out.items()}))
