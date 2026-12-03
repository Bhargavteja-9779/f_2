#!/usr/bin/env python3
"""Amendment A9 (registered): training-only diagnostic of the discard penalty. D_min = minority-class share among categorised exact
NCBI TRAIN records (CLSI 2026, corrected truth); D_shift = |NS share exact - NS share all|. Outcomes: stored per-task penalties
aft_xgb - abl_aft_drop_censored (bAcc, CLSI 2026) on NCBI locked, NCBI external (results/a7/main_v7_task_level.csv) and EBI
(results/a8/task_level.csv). H1: Spearman < 0, genus-stratified permutation (9,999, seed 20261203), one-sided, Holm over 3.
H2: D_min < 0.10 vs rest, genus-level inference. Output: results/a9/diagnostic.csv, results/a9/statistics_a9.json."""
import sys, json, os
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from bpdrift import experiment as E
from genus_inference import genus_level, GENUS

SEED = 20261203; NP = 9999; os.makedirs("results/a9", exist_ok=True)
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "split"]]
d = d.merge(sp, on="biosample"); d = d[d.split == "train"]
ts = pd.read_csv("data/splits/task_selection.csv"); ts = ts[ts.selected]
rows = []
for r in ts.itertuples():
    t = d[(d.species == r.species) & (d.drug == r.drug)].reset_index(drop=True)
    y, bp = E.truth_ns(t, r.species, r.drug, "CLSI 2026"); ex = (t.lo == t.hi).values; ok = ~np.isnan(y)
    ye = y[ok & ex]; ya = y[ok]
    ns_e = float(ye.mean()) if len(ye) else np.nan; ns_a = float(ya.mean())
    rows.append(dict(task=f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}", species=r.species, n_exact_cat=int(len(ye)),
                     D_min=float(min(ns_e, 1 - ns_e)) if len(ye) else 0.0, D_shift=abs(ns_e - ns_a) if len(ye) else np.nan,
                     ns_exact=ns_e, ns_all=ns_a))
D = pd.DataFrame(rows)
mv = pd.read_csv("results/a7/main_v7_task_level.csv")
O = {"O1_ncbi_locked": mv[mv.comparison == "RQ2_locked_test_all_bacc_abl_aft_drop_censored"].set_index("task")["diff"],
     "O2_ncbi_external": mv[mv.comparison == "RQ2_external_temporal_all_bacc_abl_aft_drop_censored"].set_index("task")["diff"]}
a8 = pd.read_csv("results/a8/task_level.csv"); a8 = a8[(a8.metric == "bacc") & (a8.edition == "CLSI 2026")].pivot_table(index="task", columns="method", values="value")
O["O3_ebi"] = (a8["aft_xgb"] - a8["abl_aft_drop_censored"]).dropna()
for k, v in O.items(): D[k] = D.task.map(v)
D.to_csv("results/a9/diagnostic.csv", index=False)


def perm_p(x, y, g, rng):
    obs = spearmanr(x, y).statistic; cnt = 0
    for _ in range(NP):
        xp = x.copy()
        for gg in np.unique(g):
            m = g == gg; xp[m] = rng.permutation(x[m])
        cnt += spearmanr(xp, y).statistic <= obs
    return float(obs), float((cnt + 1) / (NP + 1))


S = {}; rng = np.random.default_rng(SEED)
for pred in ("D_min", "D_shift"):
    res = {}
    for k in O:
        x = D[[pred, k, "species"]].dropna(); g = x.species.map(GENUS).values
        rho, p = perm_p(x[pred].values.astype(float), x[k].values.astype(float), g, rng) if pred == "D_min" else (float(spearmanr(x[pred], x[k]).statistic), None)
        if pred == "D_shift":   # secondary: expected positive association
            rho2, p2 = perm_p(-x[pred].values.astype(float), x[k].values.astype(float), g, rng); p = p2
        res[k] = dict(rho=rho, p_one_sided=p, n=int(len(x)))
        if pred == "D_min":
            risk = x[pred] < 0.10
            res[k]["at_risk"] = dict(n_at_risk=int(risk.sum()), mean_penalty_at_risk=float(x[k][risk].mean()), mean_penalty_rest=float(x[k][~risk].mean()),
                                     median_penalty_at_risk=float(x[k][risk].median()), median_penalty_rest=float(x[k][~risk].median()))
    ps = {k: v["p_one_sided"] for k, v in res.items()}; o = sorted(ps, key=ps.get); run = 0
    for i, k in enumerate(o): run = max(run, min(1, (len(o) - i) * ps[k])); res[k]["holm_p"] = run
    S[pred] = res
S["H1_verdict"] = "supported" if all(v["holm_p"] < 0.05 and v["rho"] < 0 for v in S["D_min"].values()) else "not supported"
json.dump(S, open("results/a9/statistics_a9.json", "w"), indent=1, default=float)
print(json.dumps(S, indent=1, default=float))
