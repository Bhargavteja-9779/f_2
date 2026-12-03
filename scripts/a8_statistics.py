#!/usr/bin/env python3
"""Amendment A8 statistics (registered). Unit: task (metric averaged over seeds). Family C1-C4 (Holm over null-imposed wild cluster
bootstrap p, genus clusters; scripts/genus_inference.py). Confirmed iff Holm p < 0.05 and the sign agrees with the NCBI locked-test
estimate (results/a7/statistics_a7.json F1, F3, F6; C2 from results/a7/main_v7_task_level.csv). Secondary, descriptive: EUCAST 2026,
hierarchical variants, interval EA, per-genus, non-NARMS isolates, Spearman agreement of per-task NCBI and EBI contrasts.
Inputs: results/a8/units/*.json, results/a8/predictions/*.parquet, data/ebi/ebi_long.parquet.
Outputs: results/a8/task_level.csv, results/a8/statistics_a8.json."""
import sys, glob, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from genus_inference import genus_level
from bpdrift import experiment as E
from bpdrift.metrics import binary_metrics


def holm(ps):
    k = [x for x in ps if ps[x] is not None and not np.isnan(ps[x])]; o = sorted(k, key=lambda x: ps[x]); m = len(o); adj = {}; run = 0
    for i, x in enumerate(o): run = max(run, min(1.0, (m - i) * ps[x])); adj[x] = run
    return adj


rows = []
for f in sorted(glob.glob("results/a8/units/*.json")):
    u = json.load(open(f)); sp = u["task"].split("__")[0].replace("_", " ")
    for seed, ev in u["seeds"].items():
        for ed in ("CLSI 2026", "EUCAST 2026"):
            if ed in ev: rows.append(dict(task=u["task"], species=sp, method=u["method"], seed=seed, metric="bacc", edition=ed, value=ev[ed]["bacc"]))
        if "EA" in ev:
            for m in ("ea_exact", "ea_interval"): rows.append(dict(task=u["task"], species=sp, method=u["method"], seed=seed, metric=m, edition="EA", value=ev["EA"][m]))
D = pd.DataFrame(rows)
T = D.groupby(["task", "species", "method", "metric", "edition"]).value.mean().reset_index()
T.to_csv("results/a8/task_level.csv", index=False)


def contrast(a, b, metric="bacc", edition="CLSI 2026", sub=None):
    X = (sub if sub is not None else T)
    X = X[(X.metric == metric) & (X.edition == edition)].pivot_table(index=["task", "species"], columns="method", values="value")
    if a not in X or b not in X: return None, None
    d = (X[a] - X[b]).dropna(); return d, genus_level(d.values, d.index.get_level_values(1))


S = {"n_tasks": int(T.task.nunique()), "n_units": int(len(glob.glob("results/a8/units/*.json")))}
FAM = {"C1_aft_minus_drop_censored_bacc": ("aft_xgb", "abl_aft_drop_censored", "bacc", "CLSI 2026"),
       "C2_aft_minus_collapse_bacc": ("aft_xgb", "reg_exact_xgb", "bacc", "CLSI 2026"),
       "C3_aft_minus_rule_bacc": ("aft_xgb", "amrfinder_rule", "bacc", "CLSI 2026"),
       "C4_aft_minus_collapse_exactEA": ("aft_xgb", "reg_exact_xgb", "ea_exact", "EA")}
F7 = json.load(open("results/a7/statistics_a7.json"))["F"]
mv = pd.read_csv("results/a7/main_v7_task_level.csv")
ncbi_task = {"C1_aft_minus_drop_censored_bacc": "RQ2_locked_test_all_bacc_abl_aft_drop_censored", "C2_aft_minus_collapse_bacc": "RQ2_locked_test_all_bacc_reg_exact_xgb",
             "C3_aft_minus_rule_bacc": "RQ4_locked_test_amrfinder_rule", "C4_aft_minus_collapse_exactEA": "RQ2EA_locked_test_all_ea_exact_reg_exact_xgb"}
fam = {}; dd = {}
for k, (a, b, m, ed) in FAM.items():
    d, r = contrast(a, b, m, ed)
    if r is None: fam[k] = dict(note="missing"); continue
    dd[k] = d; fam[k] = r
    nt = mv[mv.comparison == ncbi_task[k]].set_index("task")["diff"] if (mv.comparison == ncbi_task[k]).any() else pd.Series(dtype=float)
    if len(nt):
        e = d.reset_index(level=1, drop=True); j = pd.concat([e.rename("ebi"), nt.rename("ncbi")], axis=1).dropna()
        r["ncbi_locked_mean_over_tasks"] = float(nt.mean()); r["ncbi_sign"] = float(np.sign(nt.mean()))
        if len(j) >= 5: rho, p = spearmanr(j.ebi, j.ncbi); r["spearman_task_ncbi_vs_ebi"] = dict(rho=float(rho), p=float(p), n=int(len(j)))
    else:
        r["ncbi_note"] = f"comparison {ncbi_task[k]} not in main_v7_task_level.csv"
adj = holm({k: v.get("wcb_p") for k, v in fam.items()})
for k, v in fam.items():
    if "wcb_p" not in v: v["verdict"] = "not testable"; continue
    v["holm_p"] = adj.get(k); agree = ("ncbi_sign" not in v) or (np.sign(v["mean_of_genus_means"]) == v["ncbi_sign"])
    v["sign_agrees_with_ncbi"] = bool(agree)
    v["verdict"] = ("not testable (fewer than 3 genera)" if v.get("n_genera", 0) < 3 else
                    "confirmed" if (v["holm_p"] < 0.05 and agree) else "opposite direction (significant)" if v["holm_p"] < 0.05 else "not confirmed")
S["family"] = fam
# ---- secondary, descriptive ----
sec = {}
for nm, (a, b, m, ed) in {"eucast_aft_minus_drop": ("aft_xgb", "abl_aft_drop_censored", "bacc", "EUCAST 2026"),
                          "eucast_aft_minus_collapse": ("aft_xgb", "reg_exact_xgb", "bacc", "EUCAST 2026"),
                          "eucast_aft_minus_rule": ("aft_xgb", "amrfinder_rule", "bacc", "EUCAST 2026"),
                          "aft_minus_exactified_bacc": ("aft_xgb", "abl_aft_exactified", "bacc", "CLSI 2026"),
                          "aft_minus_binary_bacc": ("aft_xgb", "binary_harmonised", "bacc", "CLSI 2026"),
                          "binary_minus_rule_bacc": ("binary_harmonised", "amrfinder_rule", "bacc", "CLSI 2026"),
                          "aft_hier_minus_rule_bacc": ("aft_hier", "amrfinder_rule", "bacc", "CLSI 2026"),
                          "binary_hier_minus_rule_bacc": ("binary_harmonised_hier", "amrfinder_rule", "bacc", "CLSI 2026"),
                          "aft_hier_minus_aft_bacc": ("aft_hier", "aft_xgb", "bacc", "CLSI 2026"),
                          "linear_interval_minus_collapse_bacc": ("linear_interval", "reg_exact_xgb", "bacc", "CLSI 2026"),
                          "aft_minus_collapse_intervalEA": ("aft_xgb", "reg_exact_xgb", "ea_interval", "EA"),
                          "aft_minus_constant_exactEA": ("aft_xgb", "majority", "ea_exact", "EA"),
                          "collapse_minus_constant_exactEA": ("reg_exact_xgb", "majority", "ea_exact", "EA"),
                          "aft_minus_exactified_exactEA": ("aft_xgb", "abl_aft_exactified", "ea_exact", "EA")}.items():
    d, r = contrast(a, b, m, ed)
    if r is not None: sec[nm] = r
S["secondary"] = sec
S["method_means_clsi2026_bacc"] = T[(T.metric == "bacc") & (T.edition == "CLSI 2026")].groupby("method").value.agg(["mean", "median"]).to_dict("index")
S["method_means_exactEA"] = T[T.metric == "ea_exact"].groupby("method").value.agg(["mean", "median"]).to_dict("index")
# ---- non-NARMS isolates (other programmes), re-scored from stored seed-mean predictions ----
ebi = pd.read_parquet("data/ebi/ebi_long.parquet")
nn = []
for f in sorted(glob.glob("results/a8/predictions/*.parquet")):
    task, method = f.split("/")[-1][:-8].rsplit("__", 1)
    sp_, dr = task.split("__")[0].replace("_", " "), task.split("__")[1].replace("_", " ")
    te = ebi[(ebi.species == sp_) & (ebi.drug == dr)].reset_index(drop=True); P = pd.read_parquet(f)
    keep = ~te.database.fillna("").str.contains("NARMS").values
    if keep.sum() < 30 or "p_ns_CLSI_2026" not in P: continue
    y, bp = E.truth_ns(te[keep].reset_index(drop=True), sp_, dr, "CLSI 2026"); p = P.p_ns_CLSI_2026.values[keep]; ok = ~np.isnan(y)
    if ok.sum() < 20 or len(np.unique(y[ok])) < 2 or min((y[ok] == 1).sum(), (y[ok] == 0).sum()) < 5: continue
    nn.append(dict(task=task, species=sp_, method=method, bacc=binary_metrics(y[ok], p[ok])["bacc"]))
NN = pd.DataFrame(nn)
if len(NN):
    X = NN.pivot_table(index=["task", "species"], columns="method", values="bacc")
    S["non_narms"] = {}
    for nm, (a, b) in {"C1": ("aft_xgb", "abl_aft_drop_censored"), "C2": ("aft_xgb", "reg_exact_xgb"), "C3": ("aft_xgb", "amrfinder_rule"),
                       "binary_minus_rule": ("binary_harmonised", "amrfinder_rule")}.items():
        if a in X and b in X:
            d = (X[a] - X[b]).dropna(); S["non_narms"][nm] = genus_level(d.values, d.index.get_level_values(1))
json.dump(S, open("results/a8/statistics_a8.json", "w"), indent=1, default=float)
for k, v in fam.items():
    print(k, {x: (round(v[x], 4) if isinstance(v.get(x), float) else v.get(x)) for x in ["n_tasks", "n_genera", "mean_of_genus_means", "median_over_tasks", "t_ci95", "wcb_p", "holm_p", "verdict", "ncbi_locked_mean_over_tasks", "spearman_task_ncbi_vs_ebi"]})
for k, v in sec.items(): print("sec", k, round(v.get("mean_of_genus_means", np.nan), 4), [round(x, 3) for x in v.get("t_ci95", [])], round(v.get("wcb_p", np.nan), 3))
for k, v in S.get("non_narms", {}).items(): print("nonNARMS", k, v.get("n_tasks"), round(v.get("mean_of_genus_means", np.nan), 4), round(v.get("wcb_p", np.nan), 3))
