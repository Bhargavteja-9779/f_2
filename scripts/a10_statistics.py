#!/usr/bin/env python3
"""Amendment A10 statistics for X1 (causal repair) and X2 (reverse transfer / pooling). Inputs results/a10/units/*.json.
Output results/a10/statistics_x1x2.json, results/a10/x1x2_task_level.csv. Genus-level inference; Holm within each experiment's primary pair."""
import sys, glob, json
sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from genus_inference import genus_level

rows = []
for f in sorted(glob.glob("results/a10/units/*.json")):
    u = json.load(open(f))
    for arm, s in u["X1"].items():
        for seed, v in s.items():
            for ts, m in v.items(): rows.append(dict(task=u["task"], species=u["species"], exp="X1", arm=arm, test=ts, seed=seed, bacc=m["bacc"], ea=m["ea_exact"]))
    for arm, s in u["X2"].items():
        for seed, m in s.items(): rows.append(dict(task=u["task"], species=u["species"], exp="X2", arm=arm, test="locked", seed=seed, bacc=m["bacc"], ea=m["ea_exact"]))
D = pd.DataFrame(rows); T = D.groupby(["exp", "task", "species", "arm", "test"])[["bacc", "ea"]].mean().reset_index(); T.to_csv("results/a10/x1x2_task_level.csv", index=False)


def con(exp, test, a, b, metric="bacc"):
    X = T[(T.exp == exp) & (T.test == test)].pivot_table(index=["task", "species"], columns="arm", values=metric)
    if a not in X or b not in X: return None
    d = (X[a] - X[b]).dropna(); return genus_level(d.values, d.index.get_level_values(1))


def holm(fam, onesided):
    ps = {}
    for k, v in fam.items():
        p = v["wcb_p"]; g = v["mean_of_genus_means"]
        ps[k] = (p / 2 if g > 0 else 1 - p / 2) if onesided[k] else p
    o = sorted(ps, key=ps.get); run = 0
    for i, k in enumerate(o): run = max(run, min(1, (len(o) - i) * ps[k])); fam[k]["p_registered"] = ps[k]; fam[k]["holm_p"] = run


S = {"n_tasks": int(T.task.nunique())}
X1 = {"H1_repair_minus_control_ebi": con("X1", "ebi", "repair", "control"), "H2_repair_minus_exact_ebi": con("X1", "ebi", "repair", "exact")}
holm(X1, {"H1_repair_minus_control_ebi": True, "H2_repair_minus_exact_ebi": True}); S["X1"] = X1
S["X1_secondary"] = {f"{a}_minus_{b}_{t}": con("X1", t, a, b) for t in ("ebi", "locked") for a, b in
                     (("all", "exact"), ("repair", "exact"), ("control", "exact"), ("repair", "control"), ("all", "repair"))}
for t in ("ebi", "locked"):
    X = T[(T.exp == "X1") & (T.test == t)].pivot_table(index="task", columns="arm", values="bacc").dropna()
    pen = X["all"] - X["exact"]; big = pen > 0.05
    S["X1_secondary"][f"share_recovered_{t}"] = dict(median=float(((X["repair"] - X["exact"]) / pen)[big].median()), n=int(big.sum()),
                                                      mean_by_arm=X.mean().to_dict())
X2 = {"H1_discard_penalty_trained_on_ebi": con("X2", "locked", "ebi__aft_xgb", "ebi__abl_aft_drop_censored"),
      "H2_pooled_minus_ncbi_aft": con("X2", "locked", "pooled__aft_xgb", "ncbi__aft_xgb")}
holm(X2, {"H1_discard_penalty_trained_on_ebi": True, "H2_pooled_minus_ncbi_aft": False}); S["X2"] = X2
S["X2_secondary"] = {k: con("X2", "locked", a, b) for k, (a, b) in {
    "pooled_aft_minus_rule": ("pooled__aft_xgb", "rule"), "ebi_aft_minus_rule": ("ebi__aft_xgb", "rule"), "ncbi_aft_minus_rule": ("ncbi__aft_xgb", "rule"),
    "ebi_aft_minus_ncbi_aft": ("ebi__aft_xgb", "ncbi__aft_xgb"), "pooled_binary_minus_rule": ("pooled__binary_harmonised", "rule"),
    "pooled_discard_penalty": ("pooled__aft_xgb", "pooled__abl_aft_drop_censored"), "ebi_aft_minus_binary": ("ebi__aft_xgb", "ebi__binary_harmonised")}.items()}
S["X2_means"] = T[T.exp == "X2"].groupby("arm").bacc.mean().to_dict()
json.dump(S, open("results/a10/statistics_x1x2.json", "w"), indent=1, default=float)
for blk in ("X1", "X1_secondary", "X2", "X2_secondary"):
    for k, v in S[blk].items():
        if v and "mean_of_genus_means" in v: print(blk, k, v["n_tasks"], round(v["mean_of_genus_means"], 4), [round(x, 3) for x in v["t_ci95"]], round(v["wcb_p"], 4), round(v.get("holm_p", np.nan), 4))
        else: print(blk, k, v)
print(S["X2_means"])
