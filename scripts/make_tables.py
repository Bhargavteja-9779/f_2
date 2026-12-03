#!/usr/bin/env python3
"""All tables (v2 = amendment A2 corrected analysis), generated only from results/ and data files -> tables/*.csv and tables/*.md
v1/A1 tables are kept in git history (tag review-R13) and superseded; see Supplementary Table S3 for the v1 -> v2 change log."""
import json, sys; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E
LAB = {"aft_hier": "AFT, hierarchical features", "reg_exact_hier": "Regression (censored as exact), hierarchical", "binary_harmonised_hier": "Binary CLSI 2026, hierarchical",
       "linear_interval_hier": "Linear interval regression, hierarchical", "logistic_hier": "Logistic regression CLSI 2026, hierarchical", "abl_aft_hier": "AFT, hierarchical, without rule column",
       "aft_xgb": "AFT (interval likelihood)", "reg_exact_xgb": "Regression, censored as exact", "multiclass_xgb": "MIC multiclass", "linear_interval": "Linear interval regression",
       "binary_deposited": "Binary, deposited labels", "binary_harmonised": "Binary, CLSI 2026 labels", "amrfinder_rule": "AMRFinderPlus class rule", "majority": "Majority",
       "abl_aft_drop_censored": "AFT, censored records dropped", "abl_aft_exactified": "AFT, censored collapsed to exact", "abl_aft_genes_only": "AFT, genes only",
       "binary_clsi2020": "Binary, CLSI 2020 labels", "binary_eucast2026": "Binary, EUCAST 2026 labels"}
S = json.load(open("results/statistics_v2.json")) if __name__ == "__main__" else None
def out(df, name, floatfmt=".3f"):
    # A7/W4 (R37-9): the post-2024 set is labelled 'external' everywhere (it is not a clean temporal test)
    df = df.rename(columns=lambda c: str(c).replace("external_temporal", "external"))
    df = df.apply(lambda col: col.map(lambda v: v.replace("external_temporal", "external") if isinstance(v, str) else v))
    df.to_csv(f"tables/{name}.csv", index=False); open(f"tables/{name}.md", "w").write(df.to_markdown(index=False, floatfmt=floatfmt) + "\n")
def fp(p): return "<0.001" if p < 0.001 else f"{p:.3f}"
def ci(v): return f"[{v[0]:+.3f}, {v[1]:+.3f}]"
def comp_rows(key, extra=None):
    rows = []
    for r in S[key]["results"]:
        if "p_holm" not in r: continue
        rows.append(dict(**(extra or {}), comparison=f"{LAB[r['prop']]} vs {LAB[r['comparator']]}", metric={"bacc": "balanced accuracy", "ea_interval": "EA (interval-aware)", "ea_exact": "EA (exact MICs only)"}[r["metric"]] + ("" if r["edition"] in ("EA", "CLSI 2026") else f", {r['edition']}"),
                         tasks=r["n_tasks"], species=r["n_species"], mean_diff=r["mean_diff"], species_cluster_ci95=ci(r["mean_diff_species_ci95"]), median_diff=r["median_diff"],
                         wins_losses_ties=f"{r['wins']}/{r['losses']}/{r['ties']}", p_wilcoxon=fp(r["p_wilcoxon"]), p_sign=fp(r["p_sign"]), p_holm=fp(r["p_holm"]), loso_p_max=fp(r["loso_p_max"])))
    return rows

def t1_data():
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv"); t = pd.read_csv("data/splits/task_selection.csv")
    d["cens"] = d.measurement_sign.isin(["<=", "<", ">", ">="])
    g = d.groupby("species").agg(isolates=("biosample", "nunique"), mic_records=("lo", "size"), drugs=("drug", "nunique"), submitter_groups=("submitter", "nunique"), censored=("cens", "mean")).reset_index()
    s = s[s.biosample.isin(d.biosample)]; sp = pd.crosstab(s.species, s.split).reset_index()
    nt = t[t.selected].groupby("species").size().rename("tasks").reset_index()
    f = pd.read_csv("data/splits/task_selection_fresh.csv"); nf = f.groupby("species").size().rename("A1_tasks").reset_index()
    T = g.merge(sp, on="species").merge(nt, on="species", how="left").merge(nf, on="species", how="left").fillna({"tasks": 0, "A1_tasks": 0})
    T["tasks"] = T.tasks.astype(int); T["A1_tasks"] = T.A1_tasks.astype(int)
    out(T[["species", "isolates", "mic_records", "drugs", "submitter_groups", "censored", "train", "locked_test", "external_temporal", "tasks", "A1_tasks"]], "Table1_data")

def t2_methods():
    """Per-method summary over the 53 main tasks, locked test, CLSI 2026 (seed-averaged per task)."""
    rows = []
    for evset in ["locked_test", "external_temporal"]:
        M = S["method_summary"][f"main_{evset}"]
        for m in ["aft_xgb", "abl_aft_exactified", "reg_exact_xgb", "linear_interval", "multiclass_xgb", "binary_deposited", "binary_harmonised", "amrfinder_rule", "abl_aft_drop_censored",
                  "aft_hier", "reg_exact_hier", "linear_interval_hier", "binary_harmonised_hier", "logistic_hier", "majority"]:
            x = M[m]
            rows.append(dict(eval_set=evset, method=LAB[m], tasks=x["n_tasks"], bacc_median=x["bacc_median"], bacc_mean=x["bacc_mean"], VME_median=x["vme_std_median"], ME_median=x["me_std_median"],
                             VME_pooled=x["vme_std_pooled"], ME_pooled=x["me_std_pooled"], tasks_VME_le_1_5_and_ME_le_3=x["tasks_meeting_fda"], ECE_median=x["ece_median"],
                             EA_interval_median=x.get("ea_interval_median"), EA_exact_median=x.get("ea_exact_median")))
    out(pd.DataFrame(rows), "Table2_methods")

def t3_censoring():
    rows = []
    for evset in ["locked_test", "external_temporal", "locked_test_cluster_disjoint"]:
        rows += comp_rows(f"RQ2_{evset}", dict(question="RQ2", eval_set=evset)) + comp_rows(f"RQ2EA_{evset}", dict(question="RQ2 (EA, secondary)", eval_set=evset))
    out(pd.DataFrame(rows), "Table3_censoring")

def t4_comparators():
    rows = []
    for evset in ["locked_test", "external_temporal"]:
        rows += comp_rows(f"RQ4_{evset}", dict(question="RQ4", eval_set=evset)) + comp_rows(f"ABL_{evset}", dict(question="ablation", eval_set=evset))
    out(pd.DataFrame(rows), "Table5_comparators")

def t5_portability():
    rows = []
    for evset in ["locked_test", "external_temporal"]:
        for key, q in [(f"RQ3_{evset}", "RQ3 (stale classifier)"), (f"RQ3ref_{evset}", "reference (retrained classifier)")]:
            for r in S[key]["results"]:
                if "p_holm" not in r: continue
                rows.append(dict(question=q, eval_set=evset, scenario=r["label"], comparator=LAB[r["comparator"]], tasks=r["n_tasks"], AFT_mean=r["mean_prop"], comparator_mean=r["mean_comp"],
                                 mean_diff=r["mean_diff"], species_cluster_ci95=ci(r["mean_diff_species_ci95"]), median_diff=r["median_diff"],
                                 wins_losses_ties=f"{r['wins']}/{r['losses']}/{r['ties']}", p_holm=fp(r["p_holm"])))
    out(pd.DataFrame(rows), "Table6_portability")

def t6_hier():
    rows = []
    for ts in ["main", "fresh"]:
        for evset in ["locked_test", "external_temporal"]:
            for key, q in [(f"A1_{ts}_{evset}", "A1 (registered)"), (f"A2ctrl_{ts}_{evset}", "A2 controls (descriptive)")]:
                for r in comp_rows(key, dict(task_set={"main": "53 main tasks", "fresh": "15 A1 tasks"}[ts], family=q, eval_set=evset)):
                    if q.startswith("A2") and "binary_harmonised_hier" in r["comparison"] or q.startswith("A2") and "reg_exact_hier" in r["comparison"]: continue   # shown under A1
                    rows.append(r)
    out(pd.DataFrame(rows), "Table7_hierarchical")

def s1_space():
    rows = [dict(method=LAB[m], search_space="; ".join(f"{k}: {v}" for k, v in sorted(sp.items())) or "none (no tuning)") for m, (_, _, sp, _) in E.METHODS.items() if m in LAB]
    out(pd.DataFrame(rows), "TableS1_search_spaces")

def s2_pertask():
    T = pd.read_csv("results/task_level_v2.csv"); x = T[(T.eval_set == "locked_test") & (T.edition == "CLSI 2026") & (T.taskset == "main")]
    x = x.pivot(index="task", columns="method", values="bacc")[["aft_xgb", "abl_aft_exactified", "reg_exact_xgb", "linear_interval", "binary_harmonised", "amrfinder_rule", "aft_hier", "binary_harmonised_hier", "logistic_hier"]].reset_index()
    C = pd.read_csv("results/task_ci_v2.csv"); C = C[(C.eval_set == "locked_test") & (C.method == "aft_xgb")][["task", "n", "ci_lo", "ci_hi"]].rename(columns={"n": "n_test_AFT", "ci_lo": "AFT_ci_lo", "ci_hi": "AFT_ci_hi"})
    out(x.merge(C, on="task", how="left"), "TableS2_per_task_bacc_locked_test")

def s3_changes():
    """v1 -> v2: headline comparisons before and after the A2 corrections (same task set, locked test, CLSI 2026)."""
    V1 = json.load(open("results/statistics.json")); rows = []
    def v1(fam, comp):
        for r in V1[fam]["results"]:
            if r.get("comparator") == comp and "p_holm" in r: return r
    for fam1, key2, comp, lab in [("RQ2_locked_test_bacc", "RQ2_locked_test", "reg_exact_xgb", "RQ2 bAcc: AFT vs censored-as-exact regression"),
                                  ("RQ2_locked_test_bacc", "RQ2_locked_test", "abl_aft_exactified", "RQ2 bAcc: AFT vs AFT exactified"),
                                  ("RQ2_external_temporal_bacc", "RQ2_external_temporal", "reg_exact_xgb", "RQ2 bAcc external: AFT vs censored-as-exact regression"),
                                  ("RQ4_locked_test_bacc", "RQ4_locked_test", "amrfinder_rule", "RQ4 bAcc: AFT vs AMRFinderPlus rule"),
                                  ("RQ4_locked_test_bacc", "RQ4_locked_test", "binary_harmonised", "RQ4 bAcc: AFT vs binary CLSI 2026")]:
        a = v1(fam1, comp); b = [r for r in S[key2]["results"] if r["comparator"] == comp][0]
        rows.append(dict(comparison=lab, v1_mean_AFT=a["mean_prop"], v1_mean_comparator=a["mean_comp"], v1_p_holm=fp(a["p_holm"]),
                         v2_mean_AFT=b["mean_prop"], v2_mean_comparator=b["mean_comp"], v2_p_holm=fp(b["p_holm"])))
    out(pd.DataFrame(rows), "TableS3_v1_to_v2")

def s4_species():
    rows = []
    for sp, v in S["per_species_locked_test"].items():
        for m in ["aft_xgb", "reg_exact_xgb", "binary_harmonised", "amrfinder_rule", "aft_hier", "binary_harmonised_hier"]:
            rows.append(dict(species=sp.replace("_", " "), method=LAB[m], median_bacc=v.get(m, np.nan)))
    x = pd.DataFrame(rows).pivot(index="species", columns="method", values="median_bacc").reset_index()
    t = pd.read_csv("data/splits/task_selection.csv"); n = t[t.selected].groupby("species").size().rename("tasks").reset_index()
    out(n.merge(x, on="species"), "TableS4_per_species")

def s5_submitter():
    P = pd.read_csv("results/per_submitter_v2.csv")
    g = P.groupby(["task", "method"]).bacc.agg(["count", "min", "max"]).reset_index(); g["range"] = g["max"] - g["min"]; g = g[g["count"] >= 2]
    s = g.groupby("method").agg(tasks_with_2plus_test_submitters=("task", "size"), median_within_task_range=("range", "median"), max_within_task_range=("range", "max")).reset_index()
    s["method"] = s.method.map(LAB); out(s, "TableS7_per_submitter_spread")

def s6_cost():
    C = pd.read_csv("results/cost_raw_v2.csv"); per_task = C.groupby(["task", "method"]).agg(tune=("tuning_seconds", "first"), fit=("fit_eval_seconds", "median")).reset_index()
    a = per_task.groupby("method").agg(tuning_s_median_per_task=("tune", "median"), fit_eval_s_median=("fit", "median")).reset_index()
    P = pd.read_csv("results/pred_cost_v2.csv").groupby("method").agg(fit_s_median=("fit_s", "median"), predict_ms_per_isolate=("predict_ms_per_isolate", "median"), model_kb=("model_bytes", lambda v: np.median(v) / 1e3), peak_python_mem_mb=("peak_python_mem_mb", "median")).reset_index()
    x = a.merge(P, on="method", how="left"); x = x[x.method.isin(LAB)]; x["method"] = x.method.map(LAB); out(x, "TableS8_cost", floatfmt=".2f")

def s7_mechanism():
    J = json.load(open("results/mechanism_censoring_v2.json")); rows = []
    for k, v in J.items():
        ts, pair = k.split("|"); rows.append(dict(task_set=ts, pair=pair, tasks=v["n"], rho_ambiguous=v["rho_ambiguous"], p_ambiguous=fp(v["p_ambiguous"]), rho_right=v["rho_right"], p_right=fp(v["p_right"])))
    out(pd.DataFrame(rows), "TableS5_mechanism_exploratory")

def s8_posthoc():
    P = json.load(open("results/posthoc_v2.json")); rows = []
    for k, v in P.items():
        for r in v:
            if "p_holm" in r: rows.append(dict(family=k.split("_")[0], eval_set="external_temporal" if "external" in k else "locked_test", metric="VME (standard)" if k.endswith("vme") else "balanced accuracy",
                                               comparison=f"{LAB[r['prop']]} vs {LAB[r['comparator']]}", tasks=r["n_tasks"], mean_diff=r["mean_diff"], species_cluster_ci95=ci(r["mean_diff_species_ci95"]),
                                               wins_losses_ties=f"{r['wins']}/{r['losses']}/{r['ties']}", p_holm=fp(r["p_holm"])))
    out(pd.DataFrame(rows), "TableS6_posthoc")

def t7_a3():
    """Amendment A3 summary: key contrasts with species-cluster bootstrap 95% CI and registered verdict."""
    A = json.load(open("results/a3/statistics_a3.json")); C = pd.DataFrame(A["E1"]["contrasts"]); rows = []
    def row(exp, data, contrast, metric, r):
        if r is None or "mean" not in r: return
        rows.append(dict(experiment=exp, data=data, contrast=contrast, metric=metric, tasks=f"{r['n_tasks']} ({r['n_species']} sp.)", mean_diff=r["mean"],
                         species_cluster_ci95=ci(r["ci95"]), wins_losses=f"{r['wins']}/{r['losses']}"))   # species-cluster verdicts removed (R35-6): see Table 8 for genus-level inference
    for sd in ["right", "left", "both"]:
        for met in ["bacc", "ea_exact"]:
            r = C[(C.side == sd) & (C.frac == 0.25) & (C.contrast == "interval - collapse") & (C.metric == met)].iloc[0].to_dict()
            row("E1 re-censoring", f"train CV, {sd} 25%", "interval likelihood − collapse to exact", met, r)
        r = C[(C.side == sd) & (C.frac == 0.25) & (C.contrast == "size_matched - drop") & (C.metric == "bacc")].iloc[0].to_dict()
        row("E1 re-censoring", f"train CV, {sd} 25%", "size-matched subsample − drop censored", "bacc", r)
    E2 = A["E2"]["bacc"]
    for k in ["all - exact_only", "all - size_matched", "size_class_matched - exact_only"]: row("E2 discard control", "train CV, real censoring", k.replace(" - ", " − ").replace("_", " "), "bacc", E2[k])
    for m in ["bacc", "ea_exact"]: row("E5 AFT scale", "train CV", "NLL-selected − bAcc-tuned scale", m, A["E5"][f"nll_selected - bacc_tuned [{m}]"])
    for ev, lab in [("locked_test", "locked test"), ("external_temporal", "external")]:
        R = A["rescore"][ev]
        for m in ["aft_xgb", "abl_aft_exactified", "reg_exact_xgb"]: row("E3 constant baseline", lab, f"{m} − majority", "ea_exact", R["E3_ea_exact"][m])
        row("E4 operating point", lab, "binary_harmonised_hier − rule (train-prevalence threshold)", "bacc", R["E4_bacc_tprev"]["binary_harmonised_hier - amrfinder_rule"])
        row("E4 operating point", lab, "aft_hier − binary_harmonised_hier (train-prevalence threshold)", "bacc", R["E4_bacc_tprev"]["aft_hier - binary_harmonised_hier"])
        row("E6 edition-tuned RQ3", lab, "AFT re-read − CLSI 2020 classifier (edition-tuned), under CLSI 2026", "bacc", R["E6_RQ3_t05"]["CLSI 2020 -> CLSI 2026"])
        row("E6 edition-tuned RQ3", lab, "AFT re-read − EUCAST 2026 classifier (edition-tuned), under CLSI 2026", "bacc", R["E6_RQ3_t05"]["EUCAST 2026 -> CLSI 2026"])
    R = A["rescore"]["locked_test"]
    for sub, lab in [("no_twins", "locked test without genotype–antibiogram twins"), ("multi_submitter", "locked test, multi-submitter species")]:
        for b in ["abl_aft_drop_censored", "reg_exact_xgb", "amrfinder_rule"]: row("E7 leakage sensitivity", lab, f"aft_xgb − {b}", "bacc", R[f"E7_{sub}_bacc"][f"aft_xgb - {b}"])
    for a, lab in [("att_collapse", "collapse − interval"), ("att_exact", "exact only − interval")]:
        for k, l2 in [("overall", "all"), ("rc>=0.5", "≥50% carriers right-censored"), ("rc<0.25", "<25% carriers right-censored")]:
            row("E9 determinant shift", f"train, {l2}", lab, "shift (log2 dilutions)", A["E9"][a][k])
    out(pd.DataFrame(rows), "Table4_amendment_A3")

LAB8 = {"F1_discard_locked": ("bAcc", "locked test", "AFT all records − AFT exact records only (discard penalty)"),
        "F2_discard_external": ("bAcc", "external", "AFT all records − AFT exact records only (discard penalty)"),
        "F3_aft_minus_rule_locked": ("bAcc", "locked test", "AFT − AMRFinderPlus rule"),
        "F4_aft_minus_binary_locked": ("bAcc", "locked test", "AFT − binary classifier"),
        "F5_interval_minus_collapse_bacc_trainCV": ("bAcc", "train CV, own-tuned arms", "interval likelihood − collapse"),
        "F6_interval_minus_collapse_exactEA_locked": ("exact EA", "locked test", "interval likelihood − collapse"),
        "F7_determinant_abs_collapse_minus_abs_interval_rc>=0.5": ("absolute error (dilutions)", "simulation W3, ≥50% carriers right-censored", "abs(collapse error) − abs(interval error)"),
        "F8_aft_minus_constant_exactEA_external": ("exact EA", "external", "AFT − constant (training modal dilution)")}

def t8_a7():
    """Amendment A7 registered family F1-F8: genus-level inference under the corrected truth."""
    F = json.load(open("results/a7/statistics_a7.json"))["F"]; rows = []
    for k in sorted(F, key=lambda x: int(x[1:x.index("_")])):
        r = F[k]; m, data, c = LAB8[k]
        rows.append(dict(family=k.split("_")[0], data=data, contrast=c, metric=m, tasks=f"{r['n_tasks']} ({r['n_genera']} genera)",
                         mean_of_genus_means=r["mean_of_genus_means"], genus_t_ci95=ci(r["t_ci95"]), signflip_p=fp(r["signflip_p"]),
                         wild_cluster_bootstrap_p=fp(r["wcb_p"]), holm_p=fp(r["holm_p"]), verdict=r["text_verdict"]))
    out(pd.DataFrame(rows), "Table8_amendment_A7")

if __name__ == "__main__":
    for f in (sys.argv[1:] or ["t1_data", "t2_methods", "t3_censoring", "t4_comparators", "t5_portability", "t6_hier", "s1_space", "s2_pertask", "s3_changes", "s4_species", "s5_submitter", "s6_cost", "s7_mechanism", "s8_posthoc", "t7_a3", "t8_a7"]):
        globals()[f]()
