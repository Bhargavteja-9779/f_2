#!/usr/bin/env python3
"""Collect every value that may appear in the manuscript from machine-generated results into results/manuscript_values.json."""
import json, os
import numpy as np, pandas as pd
V = {}
A = json.load(open("results/audit_rq1.json")); V["audit"] = {k: v for k, v in A.items() if k != "by_species"}; V["audit"]["n_biosamples_raw"] = 43544; V["audit"]["n_antibiogram_rows_raw"] = 554881
V["audit"]["n_linked_isolates_pd"] = 32041
d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
V["data"] = dict(n_records=len(d), n_isolates=int(d.biosample.nunique()), n_dropped_dups=1380, n_submitter_groups=int(d.submitter.nunique()),
                 n_species_drug_pairs=int(d.groupby(["species", "drug"]).ngroups), **{f"n_{k}": int(v) for k, v in s.split.value_counts().items()})
t = pd.read_csv("data/splits/task_selection.csv"); f = pd.read_csv("data/splits/task_selection_fresh.csv")
V["tasks"] = dict(n_main=int(t.selected.sum()), n_main_species=int(t[t.selected].species.nunique()), n_fresh=len(f), n_fresh_pa=int((f.species == "Pseudomonas aeruginosa").sum()))
def flat(prefix, S):
    out = {}
    for k, v in S.items():
        if isinstance(v, dict) and "results" in v:
            out[k] = {r["comparator"]: {kk: vv for kk, vv in r.items() if kk != "comparator"} for r in v["results"] if "p_holm" in r}
        else: out[k] = v
    return out
V["v1"] = flat("v1", json.load(open("results/statistics.json")))
V["A1"] = flat("A1", json.load(open("results/statistics_A1.json")))
_m = json.load(open("results/mechanism_censoring.json")); V["mech"] = {}
for kk, vv in _m.items():
    ts, pair = kk.split("|", 1); V["mech"].setdefault(ts, {})[pair] = vv
E = json.load(open("results/error_analysis.json")); EH = json.load(open("results/error_analysis_aft_hier.json"))
def err(e): 
    bd = {int(r["dist"]): r for r in e["by_distance"]}
    return dict(vme_no_det=e["vme_without_known_determinant"], me_with_det=e["me_with_determinant"], within1=e["error_within_1_dilution_of_breakpoint"],
                err_plus1=bd[1]["error_rate"], err_0=bd[0]["error_rate"], err_minus2=bd[-2]["error_rate"])
V["err"] = dict(v1=err(E), hier=err(EH))
for m in ["aft_xgb", "aft_hier"]:
    S = pd.read_csv(f"results/shap_top10_{m}.csv"); S = S[~S.determinant.isin(["__n_amr_tokens", "N:n_tokens"])]
    V.setdefault("shap", {})[m] = dict(share_relevant=float(S.subclass_covers_drug.mean()), share_rank1_relevant=float(S[S["rank"] == 1].subclass_covers_drug.mean()))
C = pd.read_csv("results/cost_summary.csv").set_index("method"); V["cost"] = {m: dict(fit=float(r.fit_eval_s_median), tune=float(r.tuning_s_median)) for m, r in C.iterrows()}
log = pd.read_csv("results/test_access_log.csv"); V["access"] = dict(n_lines=len(log), n_release_invocations=int(log.reason.nunique()))
T = pd.read_csv("results/raw_results.csv"); main = set(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in t[t.selected].itertuples())
x = T[(T.task.isin(main)) & (T.edition == "CLSI 2026") & (T.eval_set == "locked_test")].groupby(["task", "method"]).bacc.mean().unstack()
V["v1_tasks"] = dict(aft_ge_090=int((x.aft_xgb >= 0.9).sum()), reg_exact_collapse=int((x.reg_exact_xgb < 0.75).sum()),
                     rule_beats_all_ml=int(((x.amrfinder_rule > x[["aft_xgb", "binary_harmonised", "reg_exact_xgb", "linear_interval", "multiclass_xgb", "binary_deposited"]].max(1) + 0.05)).sum()))
if os.path.exists("results/learning_curve.csv"):
    L = pd.read_csv("results/learning_curve.csv").groupby(["method", "frac", "task"]).bacc.mean().groupby(["method", "frac"]).mean()
    V["lcurve"] = {f"{m}|{fr}": float(v) for (m, fr), v in L.items()}
V["hdr"] = dict(aft_locked_median=float(x.aft_xgb.median()), aft_locked_q1=float(x.aft_xgb.quantile(.25)), aft_locked_q3=float(x.aft_xgb.quantile(.75)))
V["const"] = dict(py="3.13", xgb="3.4.1", skl="1.9.1", scipy="1.18.1", statsmodels="0.15.0", db="2026-10-29.1", amr_commit="bcd1d06",
                  n_boot=10000, n_boot_task=2000, seed=20261130, n_configs=12, n_folds=5, n_seeds=10, min_count=5, cores=4,
                  margin="0.02", pyarrow="26.0.1")
json.dump(V, open("results/manuscript_values.json", "w"), indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o))
print("keys:", list(V))
