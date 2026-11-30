#!/usr/bin/env python3
"""Amendment A1 analysis: fresh-task confirmation (primary) and post-hoc secondary on v1 tasks. Output results/statistics_A1.json"""
import sys, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests
rng = np.random.default_rng(20261201)
raw = pd.read_csv("results/raw_results.csv")
T = raw.groupby(["task", "method", "eval_set", "edition"])[["bacc", "sens", "spec", "vme", "me", "brier", "ece", "ea_interval", "ea_exact"]].mean().reset_index()
fresh = set(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in pd.read_csv("data/splits/task_selection_fresh.csv").itertuples())
main = set(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in pd.read_csv("data/splits/task_selection.csv").query("selected").itertuples())
def cmp(tasks, evset, edition, metric, prop, comps, family):
    a = T[(T.eval_set == evset) & (T.edition == edition) & T.task.isin(tasks)].pivot(index="task", columns="method", values=metric); res = []
    for c in comps:
        if c not in a or prop not in a: continue
        x = a[[prop, c]].dropna(); dif = (x[prop] - x[c]).values
        if len(dif) < 5: res.append(dict(comparator=c, n_tasks=len(dif), note="too few")); continue
        p = wilcoxon(dif).pvalue if np.any(dif != 0) else 1.0
        b = [np.median(dif[rng.integers(0, len(dif), len(dif))]) for _ in range(10000)]
        res.append(dict(comparator=c, n_tasks=int(len(dif)), mean_prop=float(x[prop].mean()), mean_comp=float(x[c].mean()), mean_diff=float(dif.mean()), median_diff=float(np.median(dif)),
                        ci95=[float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))], wins=int((dif > 0).sum()), losses=int((dif < 0).sum()), p_raw=float(p)))
    ok = [r for r in res if "p_raw" in r]
    if ok:
        for r, q in zip(ok, multipletests([r["p_raw"] for r in ok], method="holm")[1]): r["p_holm"] = float(q); r["significant"] = bool(q < 0.05)
    return dict(family=family, prop=prop, eval_set=evset, edition=edition, metric=metric, results=res)
S = {}
for name, tasks in [("fresh", fresh), ("main_posthoc", main)]:
    for evset in ["locked_test", "external_temporal", "locked_test_cluster_disjoint"]:
        S[f"A1H1_{name}_{evset}"] = cmp(tasks, evset, "CLSI 2026", "bacc", "aft_hier", ["aft_xgb"], "A1-H1")
        S[f"A1H2_{name}_{evset}"] = cmp(tasks, evset, "CLSI 2026", "bacc", "aft_hier", ["reg_exact_hier", "binary_harmonised_hier"], "A1-H2")
        S[f"A1_all_{name}_{evset}"] = cmp(tasks, evset, "CLSI 2026", "bacc", "aft_hier", ["binary_harmonised", "binary_deposited", "reg_exact_xgb", "multiclass_xgb", "linear_interval", "amrfinder_rule", "majority", "aft_hier_mono"], "A1-descriptive")
        S[f"A1_EA_{name}_{evset}"] = cmp(tasks, evset, "EA", "ea_interval", "aft_hier", ["aft_xgb", "reg_exact_hier", "reg_exact_xgb", "linear_interval", "multiclass_xgb"], "A1-EA")
        S[f"A1_EUCAST_{name}_{evset}"] = cmp(tasks, evset, "EUCAST 2026", "bacc", "aft_hier", ["binary_harmonised_hier", "binary_harmonised"], "A1-portability")
r = [x for x in S["A1H2_fresh_locked_test"]["results"] if x.get("comparator") == "binary_harmonised_hier"]
S["A1_noninferiority_fresh"] = dict(margin=-0.02, lower=r[0]["ci95"][0] if r else None, noninferior=(r[0]["ci95"][0] > -0.02) if r else None)
json.dump(S, open("results/statistics_A1.json", "w"), indent=1); print("results/statistics_A1.json")
