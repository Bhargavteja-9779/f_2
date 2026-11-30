#!/usr/bin/env python3
"""All tables, generated only from results/ and data files -> tables/*.csv and tables/*.md"""
import json, sys; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E
LAB = {"aft_hier": "AFT, hierarchical features", "reg_exact_hier": "Regression (censored as exact), hierarchical", "binary_harmonised_hier": "Binary CLSI 2026, hierarchical", "aft_hier_mono": "AFT, hierarchical + monotone", "aft_xgb": "AFT boosting, determinant features (v1)", "reg_exact_xgb": "Regression, censored as exact", "multiclass_xgb": "MIC multiclass", "linear_interval": "Linear interval regression",
       "binary_deposited": "Binary, deposited labels", "binary_harmonised": "Binary, CLSI 2026 labels", "amrfinder_rule": "AMRFinderPlus class rule", "majority": "Majority",
       "abl_aft_drop_censored": "AFT, censored records dropped", "abl_aft_exactified": "AFT, censored collapsed to exact", "abl_aft_genes_only": "AFT, genes only",
       "binary_clsi2020": "Binary, CLSI 2020 labels", "binary_eucast2026": "Binary, EUCAST 2026 labels"}
def out(df, name, floatfmt=".3f"):
    df.to_csv(f"tables/{name}.csv", index=False); open(f"tables/{name}.md", "w").write(df.to_markdown(index=False, floatfmt=floatfmt) + "\n")

def t1_data():
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv"); t = pd.read_csv("data/splits/task_selection.csv")
    d["cens"] = d.measurement_sign.isin(["<=", "<", ">", ">="])
    g = d.groupby("species").agg(isolates=("biosample", "nunique"), mic_records=("lo", "size"), drugs=("drug", "nunique"), submitter_groups=("submitter", "nunique"), censored=("cens", "mean")).reset_index()
    sp = pd.crosstab(s.species, s.split).reset_index()
    nt = t[t.selected].groupby("species").size().rename("tasks").reset_index()
    T = g.merge(sp, on="species").merge(nt, on="species", how="left").fillna({"tasks": 0})
    T["tasks"] = T.tasks.astype(int); T = T[["species", "isolates", "mic_records", "drugs", "submitter_groups", "censored", "train", "locked_test", "external_temporal", "tasks"]]
    out(T, "Table1_data")

def t2_main():
    T = pd.read_csv("results/task_level.csv"); S = json.load(open("results/statistics.json"))
    rows = []
    for evset in ["locked_test", "external_temporal"]:
        x = T[(T.eval_set == evset) & (T.edition == "CLSI 2026")]; ea = T[(T.eval_set == evset) & (T.edition == "EA")]
        st = {r["comparator"]: r for r in S[f"RQ4_{evset}_bacc"]["results"] + S[f"RQ2_{evset}_bacc"]["results"] if "p_holm" in r}
        for m in ["aft_xgb", "binary_harmonised", "binary_deposited", "reg_exact_xgb", "multiclass_xgb", "linear_interval", "amrfinder_rule", "majority"]:
            a = x[x.method == m]
            if a.empty: continue
            e = ea[ea.method == m]
            r = st.get(m, {})
            rows.append(dict(eval_set=evset, method=LAB[m], tasks=len(a), bacc_median=a.bacc.median(), bacc_IQR=f"{a.bacc.quantile(.25):.3f}–{a.bacc.quantile(.75):.3f}",
                             sensitivity=a.sens.median(), specificity=a.spec.median(), VME=a.vme.median(), ME=a.me.median(), brier=a.brier.median(),
                             EA=(e.ea_interval.median() if len(e) else np.nan),
                             diff_vs_AFT=("" if m == "aft_xgb" else f"{-r.get('median_diff', np.nan):+.3f} [{-r.get('ci95', [np.nan]*2)[1]:+.3f}, {-r.get('ci95', [np.nan]*2)[0]:+.3f}]" if r else ""),
                             wins_losses_AFT=("" if m == "aft_xgb" or not r else f"{r['wins']}/{r['losses']}"), p_holm=("" if m == "aft_xgb" or not r else f"{r['p_holm']:.2g}")))
    out(pd.DataFrame(rows), "Table2_main")

def t3_portability():
    S = json.load(open("results/statistics.json")); rows = []
    for key, lab in [("clsi2020_to_2026", "CLSI 2020 → CLSI 2026"), ("clsi2026_to_eucast2026", "CLSI 2026 → EUCAST 2026"), ("eucast2026_to_clsi2026", "EUCAST 2026 → CLSI 2026")]:
        for evset in ["locked_test", "external_temporal"]:
            for r in S[f"RQ3_{evset}_{key}"]["results"]:
                if "p_holm" not in r: continue
                rows.append(dict(scenario=lab, eval_set=evset, comparator=LAB[r["comparator"]], tasks=r["n_tasks"], AFT_mean=r["mean_prop"], comparator_mean=r["mean_comp"],
                                 median_diff=r["median_diff"], ci95=f"[{r['ci95'][0]:+.3f}, {r['ci95'][1]:+.3f}]", wins_losses=f"{r['wins']}/{r['losses']}", p_holm=f"{r['p_holm']:.2g}"))
    out(pd.DataFrame(rows), "Table3_portability")

def t4_ablation():
    S = json.load(open("results/statistics.json")); rows = []
    for evset in ["locked_test", "external_temporal", "locked_test_cluster_disjoint"]:
        for fam, metric in [(f"RQ2_{evset}_bacc", "balanced accuracy"), (f"RQ2_{evset}_EA", "essential agreement"), (f"ABL_{evset}_bacc", "balanced accuracy")]:
            for r in S[fam]["results"]:
                if "p_holm" not in r: continue
                rows.append(dict(eval_set=evset, metric=metric, comparator=LAB[r["comparator"]], tasks=r["n_tasks"], AFT=r["mean_prop"], comparator_value=r["mean_comp"],
                                 median_diff=r["median_diff"], ci95=f"[{r['ci95'][0]:+.3f}, {r['ci95'][1]:+.3f}]", wins_losses=f"{r['wins']}/{r['losses']}", p_holm=f"{r['p_holm']:.2g}"))
    out(pd.DataFrame(rows), "Table4_ablation")

def t5_A1():
    S = json.load(open("results/statistics_A1.json")); rows = []
    for ts, lab in [("fresh", "16 fresh tasks (confirmation)"), ("main_posthoc", "53 v1 tasks (post hoc)")]:
        for evset in ["locked_test", "external_temporal", "locked_test_cluster_disjoint"]:
            for fam in ["A1H1", "A1H2", "A1_all"]:
                for r in S[f"{fam}_{ts}_{evset}"]["results"]:
                    if "p_holm" not in r or r["comparator"] in ("majority",): continue
                    rows.append(dict(task_set=lab, eval_set=evset, family=fam.replace("A1_all", "A1 descriptive"), comparator=LAB[r["comparator"]], tasks=r["n_tasks"],
                                     AFT_hier_mean=r["mean_prop"], comparator_mean=r["mean_comp"], mean_diff=r["mean_diff"], median_diff=r["median_diff"],
                                     ci95_median=f"[{r['ci95'][0]:+.3f}, {r['ci95'][1]:+.3f}]", wins_losses=f"{r['wins']}/{r['losses']}", p_holm=f"{r['p_holm']:.2g}"))
    out(pd.DataFrame(rows), "Table5_amendment_A1")

def s1_space():
    rows = [dict(method=LAB[m], search_space="; ".join(f"{k}: {v}" for k, v in sorted(sp.items())) or "none (no tuning)") for m, (_, _, sp, _) in E.METHODS.items() if m in LAB]
    out(pd.DataFrame(rows), "TableS1_search_spaces")

def s2_pertask():
    T = pd.read_csv("results/task_level.csv"); x = T[(T.eval_set == "locked_test") & (T.edition == "CLSI 2026")].pivot(index="task", columns="method", values="bacc").reset_index()
    out(x, "TableS2_per_task_bacc_locked_test")

if __name__ == "__main__":
    for f in (sys.argv[1:] or ["t1_data", "t2_main", "t3_portability", "t4_ablation", "t5_A1", "s1_space", "s2_pertask"]): globals()[f]()
