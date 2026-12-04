#!/usr/bin/env python3
"""Amendment A10 X3 (uncertainty: Brier, ECE, selective accuracy, confidence AUROC) and X4 (error structure by distance to the CLSI 2026
S breakpoint) on the EBI set, from stored A8 seed-mean predictions (results/a8/predictions). No refit. Output results/a10/uncertainty.json,
results/a10/uncertainty_task.csv, results/a10/error_distance.csv."""
import sys, json, os
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from bpdrift import experiment as E
from bpdrift.metrics import binary_metrics, ece
from genus_inference import genus_level
from access_log import log_access

METH = ["aft_xgb", "reg_exact_xgb", "binary_harmonised", "linear_interval"]
ebi = pd.read_parquet("data/ebi/ebi_long.parquet"); el = pd.read_csv("results/a8/eligible_tasks.csv"); el = el[el.eligible]
rows, dist = [], []
for r in el.itertuples():
    te = ebi[(ebi.species == r.species) & (ebi.drug == r.drug)].reset_index(drop=True)
    y, bp = E.truth_ns(te, r.species, r.drug, "CLSI 2026"); ok = ~np.isnan(y)
    rule = pd.read_parquet(f"results/a8/predictions/{r.task}__amrfinder_rule.parquet").p_ns_CLSI_2026.values
    ex = (te.lo == te.hi).values & ok; dstep = np.full(len(te), np.nan)
    dstep[ex] = np.round(np.log2(te.lo.values[ex]) - np.log2(bp["S"]))
    for m in METH + ["amrfinder_rule"]:
        f = f"results/a8/predictions/{r.task}__{m}.parquet"
        if not os.path.exists(f): continue
        p = pd.read_parquet(f).p_ns_CLSI_2026.values.astype(float)
        yy, pp = y[ok], p[ok]; err = ((p >= 0.5) != (y == 1))
        if m != "amrfinder_rule":
            bm = binary_metrics(yy, pp); conf = np.abs(pp - 0.5); cut = np.quantile(conf, 0.2); keep = conf >= cut
            sel = binary_metrics(yy[keep], pp[keep])["bacc"] if len(np.unique(yy[keep])) == 2 else np.nan
            corr = ((pp >= 0.5) == (yy == 1)).astype(int)
            auc = roc_auc_score(corr, conf) if len(np.unique(corr)) == 2 else np.nan
            rows.append(dict(task=r.task, species=r.species, method=m, bacc=bm["bacc"], brier=bm["brier"], ece=ece(yy, pp), sel_bacc=sel,
                             sel_gain=sel - bm["bacc"], conf_auroc=auc, share_extreme=float(((pp < 0.05) | (pp > 0.95)).mean())))
        for k in range(-4, 5):
            mk = ex & (np.clip(dstep, -4, 4) == k)
            if mk.any(): dist.append(dict(task=r.task, method=m, step=k, n=int(mk.sum()), n_err=int(err[mk].sum())))
        mk = ex & err; nd = ex & (y == 1) & (p < 0.5) & (rule < 0.5)
        dist.append(dict(task=r.task, method=m, step="vme_no_rule_hit", n=int((ex & (y == 1) & (p < 0.5)).sum()), n_err=int(nd.sum())))
    log_access(r.task, "A8_stored_predictions", "A10 X3/X4 re-score stored EBI predictions", sets="ebi_amr_portal_2026_07")
U = pd.DataFrame(rows); U.to_csv("results/a10/uncertainty_task.csv", index=False); Dd = pd.DataFrame(dist); Dd.to_csv("results/a10/error_distance.csv", index=False)
S = {"means": U.groupby("method")[["bacc", "brier", "ece", "sel_bacc", "sel_gain", "conf_auroc", "share_extreme"]].mean().to_dict("index")}
X = U.pivot_table(index=["task", "species"], columns="method", values="brier")
d = (X["reg_exact_xgb"] - X["aft_xgb"]).dropna(); S["H1_brier_collapse_minus_aft"] = genus_level(d.values, d.index.get_level_values(1))
d = (X["binary_harmonised"] - X["aft_xgb"]).dropna(); S["brier_binary_minus_aft"] = genus_level(d.values, d.index.get_level_values(1))
Xs = U[U.method == "aft_xgb"].set_index(["task", "species"]).sel_gain.dropna(); S["H2_sel_gain_aft"] = genus_level(Xs.values, Xs.index.get_level_values(1))
Xe = U.pivot_table(index=["task", "species"], columns="method", values="ece"); d = (Xe["reg_exact_xgb"] - Xe["aft_xgb"]).dropna(); S["ece_collapse_minus_aft"] = genus_level(d.values, d.index.get_level_values(1))
ps = {k: S[k]["wcb_p"] for k in ("H1_brier_collapse_minus_aft", "H2_sel_gain_aft")}
# one-sided registered direction: halve two-sided wcb p if sign agrees
for k in ps:
    g = S[k]["mean_of_genus_means"]; ps[k] = ps[k] / 2 if g > 0 else 1 - ps[k] / 2
o = sorted(ps, key=ps.get); run = 0
for i, k in enumerate(o): run = max(run, min(1, (len(o) - i) * ps[k])); S[k]["p_one_sided"] = ps[k]; S[k]["holm_p"] = run
E4 = Dd[Dd.step != "vme_no_rule_hit"].copy(); E4["step"] = E4.step.astype(int)
g = E4.groupby(["method", "step"])[["n", "n_err"]].sum(); g["rate"] = g.n_err / g.n
S["error_by_step"] = {m: g.loc[m].rate.to_dict() for m in g.index.get_level_values(0).unique()}
S["share_errors_within1"] = {m: float(E4[(E4.method == m) & (E4.step.abs() <= 1)].n_err.sum() / max(1, E4[E4.method == m].n_err.sum())) for m in E4.method.unique()}
V = Dd[Dd.step == "vme_no_rule_hit"].groupby("method")[["n", "n_err"]].sum(); S["vme_without_rule_hit_share"] = (V.n_err / V.n).to_dict()
json.dump(S, open("results/a10/uncertainty.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in S.items() if k != "error_by_step"}, indent=1, default=lambda o: round(float(o), 4)))
print(pd.DataFrame(S["error_by_step"]).round(3))
