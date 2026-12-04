#!/usr/bin/env python3
"""Collect every value that may appear in the manuscript (v2 = amendment A2 corrected analysis) from machine-generated files
into results/manuscript_values.json. Placeholders in manuscript/source/manuscript.md use '::' as path separator."""
import json, os, os
import numpy as np, pandas as pd
V = {}
A = json.load(open("results/audit_rq1.json")); V["audit"] = {k: v for k, v in A.items() if k not in ("by_species", "disagree_by_pair_top")}
V["audit"]["top"] = {f"{r['species']}@{r['drug']}": r for r in A["disagree_by_pair_top"]}
AT = pd.read_csv("results/audit_rq1_by_task.csv")
V["audit_bytask"] = {f"{r.species}@{r.drug}": {k: (None if pd.isna(v) else float(v)) for k, v in r._asdict().items() if k not in ("Index", "species", "drug")} for r in AT.itertuples()}
B = json.load(open("data/derived/build_counts.json")); V["build"] = {k: v for k, v in B.items() if not k.startswith("_")}
V["build"]["n_linked_isolates_pd"] = int(pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc"]).biosample_acc.nunique())
d1 = pd.read_parquet("data/frozen/mic_long_v1.parquet", columns=["biosample"]); d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
s = s[s.biosample.isin(d.biosample)]
V["data"] = dict(n_records=len(d), n_isolates=int(d.biosample.nunique()), n_records_v1=len(d1), n_removed_qc=len(d1) - len(d), share_removed_qc=(len(d1) - len(d)) / len(d1),
                 n_submitter_groups=int(d.submitter.nunique()), **{f"n_{k}": int(v) for k, v in s.split.value_counts().items()})
S = json.load(open("results/statistics_v2.json"))
t = pd.read_csv("data/splits/task_selection.csv"); f = pd.read_csv("data/splits/task_selection_fresh.csv")
V["tasks"] = dict(n_main=int(t.selected.sum()), n_main_species=int(t[t.selected].species.nunique()), n_fresh_registered=len(f),
                  n_fresh=int(S["A1_fresh_locked_test"]["results"][0]["n_tasks"]), n_rq3_2020=len(S["RQ3_tasks"]["clsi2020_vs_2026_differ"]), n_rq3_eu=len(S["RQ3_tasks"]["clsi2026_vs_eucast2026_differ"]))
def flat(rows, by="comparator"):
    out = {}
    for r in rows:
        if "p_holm" not in r: continue
        k = r[by] if r["metric"] in ("bacc", "vme_std") else f"{r['metric']}@{r['comparator']}"
        out[k] = {kk: vv for kk, vv in r.items() if kk not in ("loso", "comparator")}
    return out
V["S"] = {k: flat(v["results"]) for k, v in S.items() if isinstance(v, dict) and "results" in v}
V["NI"] = {k: {kk: vv for kk, vv in v.items() if kk != "detail"} for k, v in S.items() if k.startswith("NI_")}
V["ms"] = S["method_summary"]; V["sp"] = S["per_species_locked_test"]
V["PH"] = {k: flat(v, "prop" if k.startswith("PH2") else "comparator") for k, v in json.load(open("results/posthoc_v2.json")).items()}
V["mech"] = {k.replace("|", "@"): v for k, v in json.load(open("results/mechanism_censoring_v2.json")).items()}
def err(m):
    e = json.load(open(f"results/error_analysis_{m}_v2.json")); bd = {int(r["dist"]): r for r in e["by_distance"]}
    return dict(vme_no_det=e["vme_without_known_determinant"], me_with_det=e["me_with_determinant"], within1=e["error_within_1_dilution_of_breakpoint"],
                err_plus1=bd[1]["error_rate"], err_0=bd[0]["error_rate"], err_minus2=bd[-2]["error_rate"])
V["err"] = dict(aft=err("aft_xgb"), hier=err("aft_hier"))
V["err_v2"] = V["err"]
if os.path.exists("results/a7/safety_v7.json"):   # R46-8/R51-6/R52-6/R53-5: safety metrics, error analysis and subgroups under the corrected truth
    _SF = json.load(open("results/a7/safety_v7.json"))
    def err7(m):
        e = _SF["errors"][m]; bd = {int(r["dist"]): r for r in e["by_distance"]}
        return dict(vme_no_det=e["vme_without_known_determinant"], me_with_det=e["me_with_determinant"], within1=e["error_within_1_dilution_of_breakpoint"],
                    err_plus1=bd[1]["error_rate"], err_0=bd[0]["error_rate"], err_minus2=bd[-2]["error_rate"], n_vme=e["n_vme"], n_me=e["n_me"])
    V["err"] = dict(aft=err7("aft_xgb"), hier=err7("aft_hier"))
    V["SF"] = dict(ms=_SF["method_summary"], ratio=_SF["ratios_locked"])
Sh0 = pd.read_csv("results/shap_top10_aft_hier_v2.csv"); ntok = Sh0[Sh0.determinant == "N:n_tokens"]; Sh = Sh0[Sh0.determinant != "N:n_tokens"]
share = Sh.groupby("task").apply(lambda g: (g.mean_abs_log2 * g.subclass_covers_drug).sum() / g.mean_abs_log2.sum())
r1 = Sh[Sh["rank"] == Sh.groupby("task")["rank"].transform("min")]
Sr = Sh[Sh.determinant != "R:rule_hit"]; share_nr = Sr.groupby("task").apply(lambda g: (g.mean_abs_log2 * g.subclass_covers_drug).sum() / g.mean_abs_log2.sum())
V["shap"] = dict(median_relevant_share_norule=float(share_nr.median()), n_tasks_below_half_norule=int((share_nr < 0.5).sum()), median_relevant_share=float(share.median()), n_tasks_below_half=int((share < 0.5).sum()), n_tasks=int(len(share)),
                 rank1_relevant=float(r1.subclass_covers_drug.mean()), rank1_rule_hit=float((r1.determinant == "R:rule_hit").mean()), ntok_tasks=int(ntok.task.nunique()), ntok_median_rank=float(ntok["rank"].median()))
C = pd.read_csv("tables/TableS8_cost.csv").set_index("method"); V["cost"] = {m: {k: (None if pd.isna(v) else float(v)) for k, v in r.items()} for m, r in C.iterrows()}
P = pd.read_csv("results/per_submitter_v2.csv"); g = P[P.method == "aft_xgb"].groupby("task").bacc.agg(["count", "min", "max"]); g = g[g["count"] >= 2]
V["sub"] = dict(aft_min=float(P[P.method == "aft_xgb"].bacc.min()), aft_max=float(P[P.method == "aft_xgb"].bacc.max()), aft_median_range=float((g["max"] - g["min"]).median()), aft_max_range=float((g["max"] - g["min"]).max()), n_tasks_multi=int(len(g)))
H = pd.read_csv("results/subgroup_human_v2.csv").groupby(["method", "subgroup"]).bacc.median()
V["human"] = {f"{m}@{g}": float(v) for (m, g), v in H.items()}
V["human"]["n_tasks_human"] = int(pd.read_csv("results/subgroup_human_v2.csv").query("subgroup == 'human' and method == 'aft_xgb'").shape[0])
if os.path.exists("results/a7/safety_v7.json"): V["sub_v2"], V["human_v2"], V["sub"], V["human"] = V["sub"], V["human"], _SF["sub"], _SF["human"]
G = pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc", "bioproject_acc", "PDS_acc"]).drop_duplicates("biosample_acc").rename(columns={"biosample_acc": "biosample"})
Z = s.merge(G, on="biosample", how="left"); ov = {}
for ev in ["locked_test", "external_temporal"]:
    tr = Z[Z.split == "train"]; te = Z[Z.split == ev]
    for col in ["bioproject_acc", "PDS_acc"]:
        trs = set(zip(tr.species, tr[col].dropna())) if False else set((a, b) for a, b in zip(tr.species, tr[col]) if isinstance(b, str))
        ov[f"{ev}@{col}"] = float(np.mean([(a, b) in trs for a, b in zip(te.species, te[col])]))
    ov[f"{ev}@no_cluster"] = float(te.PDS_acc.isna().mean())
V["overlap"] = ov
log = pd.read_csv("results/test_access_log.csv")
V["access"] = dict(n_lines=len(log), n_reasons=int(log.reason.nunique()), **{k: int(v) for k, v in log.reason.str.replace(r"\s*\(.*\)", "", regex=True).value_counts().items()})
V["access"]["n_v1"] = int(log.reason.str.startswith("prereg-v1").sum())
T = pd.read_csv("results/task_level_v2.csv"); x = T[(T.taskset == "main") & (T.edition == "CLSI 2026") & (T.eval_set == "locked_test")].pivot(index="task", columns="method", values="bacc")
V["hdr"] = dict(aft_q1=float(x.aft_xgb.quantile(.25)), aft_q3=float(x.aft_xgb.quantile(.75)), hier_q1=float(x.aft_hier.quantile(.25)), hier_q3=float(x.aft_hier.quantile(.75)),
                n_aft_below_075=int((x.aft_xgb < 0.75).sum()), n_hier_below_075=int((x.aft_hier < 0.75).sum()))
# ---- amendment A3 (results/a3/statistics_a3.json); keys contain no '.' so that placeholders can address them ----
A3 = json.load(open("results/a3/statistics_a3.json"))
def cslug(x): return x.replace(" - ", "_vs_").replace(" ", "_").replace("->", "to").replace("[", "").replace("]", "").replace("(", "").replace(")", "").replace(".", "").replace(",", "")
def cres(r):
    if not r or "mean" not in r: return None
    return dict(mean=r["mean"], median=r["median"], lo=r["ci95"][0], hi=r["ci95"][1], lo90=r["ci90"][0], hi90=r["ci90"][1], wins=r["wins"], losses=r["losses"],
                n=r["n_tasks"], nsp=r["n_species"], verdict=r["verdict"].split(" ")[0], p=r["wilcoxon_p"])
a3 = {"E1": {}, "E2": {}, "E5": {}, "E9": {}, "R": {}}
for r in A3["E1"]["contrasts"]:
    a3["E1"].setdefault(f"{r['side']}{int(round(100 * r['frac']))}", {}).setdefault(cslug(r["contrast"]), {})[r["metric"]] = cres(r)
a3["E1"]["n_tasks"] = A3["E1"]["n_tasks"]; a3["E1"]["n_species"] = A3["E1"]["n_species"]
a3["E1"]["dose"] = {k: dict(rho=v["spearman_rho"], p=v["p"]) for k, v in A3["E1"]["dose_response"].items()}
for met in ["bacc", "ea_interval"]:
    a3["E2"][met] = {cslug(k): (cres(v) if "mean" in v else dict(est=v["estimate"], lo=v["ci95"][0], hi=v["ci95"][1])) for k, v in A3["E2"][met].items()}
a3["E2"]["median_exact_share"] = A3["E2"]["median_exact_share"]; a3["E2"]["n_tasks"] = A3["E2"]["n_tasks"]
a3["E5"]["by_scale"] = {str(r["scale"]).replace(".", "p"): {k: v for k, v in r.items() if k != "scale"} for r in A3["E5"]["by_scale"]}
a3["E5"]["nllsel"] = {k.split("[")[1].rstrip("]"): cres(v) for k, v in A3["E5"].items() if k.startswith("nll_selected - ")}
a3["E5"]["tuned_counts"] = {k.replace(".", "p"): v for k, v in A3["E5"]["tuned_scale_counts"].items()}
a3["E5"]["nll_counts"] = {k.replace(".", "p"): v for k, v in A3["E5"]["nll_selected_scale_counts"].items()}
E9 = A3["E9"]; a3["E9"] = dict(n_families=E9["n_families"], n_tasks=E9["n_tasks"], ci_excl0=E9["interval_ci_excludes_0_share"],
    cl_rho=E9["interval_vs_one_per_cluster"]["spearman"], cl_mad=E9["interval_vs_one_per_cluster"]["mean_abs_diff"], cl_n=E9["interval_vs_one_per_cluster"]["n"])
for a in ["att_collapse", "att_exact"]:
    a3["E9"][a] = dict(overall=cres(E9[a]["overall"]), rho=E9[a]["spearman_vs_right_censored"]["rho"], p=E9[a]["spearman_vs_right_censored"]["p"],
                      low=cres(E9[a]["rc<0.25"]), mid=cres(E9[a]["0.25<=rc<0.5"]), high=cres(E9[a]["rc>=0.5"]))
for ev, e in A3["rescore"].items():
    a3["R"][ev] = {k: {cslug(kk): cres(vv) for kk, vv in v.items()} for k, v in e.items()}
a3["R"]["subsets"] = dict(n_twins=A3["rescore_subsets"]["n_twins_locked"], n_locked=A3["rescore_subsets"]["n_locked"],
                          share_twins=A3["rescore_subsets"]["n_twins_locked"] / A3["rescore_subsets"]["n_locked"], n_multi_species=len(A3["rescore_subsets"]["multi_submitter_species"]))
V["A3"] = a3
# ---- amendment A4 (results/a4/statistics_a4.json): generic flattening, keys slugged to [A-Za-z0-9_] ----
import re as _re
def slug4(k): return _re.sub(r"[^A-Za-z0-9_]", "_", str(k).replace(">=", "ge").replace("<=", "le").replace("<", "lt").replace(">", "gt").replace("-", "_m_"))
def conv4(o):
    if isinstance(o, dict) and "ci95" in o and "mean" in o:
        r = dict(mean=o["mean"], median=o.get("median"), lo=o["ci95"][0], hi=o["ci95"][1], wins=o.get("wins"), losses=o.get("losses"), n=o.get("n_tasks"),
                 nsp=o.get("n_species"), verdict=str(o.get("text_verdict", o.get("verdict", ""))).split(" (")[0])
        if o.get("ci90"): r.update(lo90=o["ci90"][0], hi90=o["ci90"][1])
        sl = o.get("species_level") or {}
        if "mean_of_species_means" in sl: r.update(sp_mean=sl["mean_of_species_means"], sp_lo=sl["t_ci95"][0], sp_hi=sl["t_ci95"][1], sp_p=sl["signflip_p"])
        return r
    if isinstance(o, dict): return {slug4(k): conv4(v) for k, v in o.items()}
    return o
if os.path.exists("results/a4/statistics_a4.json"): V["A4"] = conv4(json.load(open("results/a4/statistics_a4.json")))
if os.path.exists("results/a4/s8_multiclass.json"): V["A4"]["S8"] = conv4(json.load(open("results/a4/s8_multiclass.json")))
if os.path.exists("results/a5/statistics_a5.json"):
    V["A5"] = conv4(json.load(open("results/a5/statistics_a5.json")))
    _ts = pd.read_csv("results/a4/task_indeterminate_share.csv", index_col=0).iloc[:, 0]
    if os.path.exists("results/a6/statistics_a6.json"): V["A6"] = conv4(json.load(open("results/a6/statistics_a6.json")))
    V["A5"]["clsi2026_task_share"] = dict(mean=float(_ts.mean()), median=float(_ts.median()), max=float(_ts.max()), n_ge5=int((_ts >= 0.05).sum()), n=int(len(_ts)))

# ---- amendment A7 (genus-level inference, Holm over family F) ----
def conv7(o):
    if isinstance(o, dict) and "mean_of_genus_means" in o:
        r = dict(g=o["mean_of_genus_means"], med=o.get("median_over_tasks"), tm=o.get("mean_over_tasks"), n=o.get("n_tasks"), k=o.get("n_genera"),
                 lo=(o.get("t_ci95") or [None, None])[0], hi=(o.get("t_ci95") or [None, None])[1], p=o.get("t_p"), sf=o.get("signflip_p"),
                 sfmin=o.get("signflip_min_attainable_p"), wcb=o.get("wcb_p"), holm=o.get("holm_p"), p1=o.get("p_registered", o.get("p_one_sided")), verdict=o.get("text_verdict", ""))
        return r
    if isinstance(o, dict) and "point" in o and "ci95" in o: return dict(pt=o["point"], lo=o["ci95"][0], hi=o["ci95"][1])
    if isinstance(o, dict): return {slug4(k): conv7(v) for k, v in o.items()}
    return o
if os.path.exists("results/a7/w4_s2.json"): V["W4S2"] = conv7(json.load(open("results/a7/w4_s2.json")))
if os.path.exists("results/a7/r45_unreported.json"): V["UNREP"] = conv7(json.load(open("results/a7/r45_unreported.json")))   # R45-9/11
if os.path.exists("results/a7/method_mix.json"): V["mix"] = json.load(open("results/a7/method_mix.json"))
if os.path.exists("results/a7/statistics_a7.json"): V["A7"] = conv7(json.load(open("results/a7/statistics_a7.json")))
if os.path.exists("results/a8/statistics_a8.json"):   # A8: independent EBI AMR Portal confirmation
    _a8 = json.load(open("results/a8/statistics_a8.json")); V["A8"] = conv7(_a8); V["A8"]["build"] = json.load(open("results/a8/build_summary.json"))
    for _k, _v in _a8["family"].items():
        _s = _v.get("spearman_task_ncbi_vs_ebi") or {}
        V["A8"]["family"][slug4(_k)].update(rho=_s.get("rho"), rho_n=_s.get("n"), ncbi=_v.get("ncbi_locked_mean_over_tasks"), verdict=_v.get("verdict"))
if os.path.exists("results/a10/statistics_x1x2.json"):
    V["A10"] = conv7(json.load(open("results/a10/statistics_x1x2.json"))); V["A10"]["U"] = conv7(json.load(open("results/a10/uncertainty.json"))); V["A10"]["prev"] = json.load(open("results/a10/prevalence.json"))
if os.path.exists("results/a9/statistics_a9.json"): V["A9"] = json.load(open("results/a9/statistics_a9.json"))   # A9: training-only diagnostic
if os.path.exists("results/a7/main_v7.json"):    # R44-2: Tables 2, 3, 5-7 / Figures 4-6 under the corrected truth, genus-level (descriptive, outside family F)
    _M7 = json.load(open("results/a7/main_v7.json"))
    V["M7"] = {k: dict(conv7(v), w=v["wins"], l=v["losses"], truth=v["truth"], mp=v["mean_prop"], mc=v["mean_comp"]) for k, v in _M7["comparisons"].items()}
    V["M7ms"] = {ev: {m: {kk: vv for kk, vv in d.items() if vv is not None} for m, d in x.items()} for ev, x in _M7["method_summary"].items()}
if os.path.exists("results/a7/r45_descriptives.json"):   # review cycle R39-R45 descriptives (scripts/a7_r45_descriptives.py; no refits)
    V["R45"] = json.load(open("results/a7/r45_descriptives.json"))
    _a3e2 = json.load(open("results/a3/statistics_a3.json"))["E2"]["bacc"]; _w2 = json.load(open("results/a7/statistics_a7.json"))["W2_sym"]["all_minus_exact_only|bacc"]
    V["R45"]["pen"] = dict(shared_task_mean=_a3e2["all - exact_only"]["mean"], own_task_mean=_w2["mean_over_tasks"], size_component=_a3e2["all - size_matched"]["mean"],
                           diff_task_mean=_a3e2["all - exact_only"]["mean"] - _w2["mean_over_tasks"])
    import glob as _glob   # exact-only training folds of W2_sym/W1 (corrected truth) with < 10 records in the minority category (minority share x exact-only size)
    _sy = pd.concat([pd.read_csv(f) for f in _glob.glob("results/a7/sym/*.csv")]); _sy = _sy[_sy.arm == "exact_only"][["task", "fold", "n_fit"]]
    _q = pd.read_csv("results/a7/w1_discard_direction.csv").merge(_sy, on=["task", "fold"]); _q["nmin"] = _q.minority_exact * _q.n_fit; _tm = _q.groupby("task").nmin.min()
    V["R45"]["w1small"] = dict(n_folds=int(len(_q)), n_folds_lt10=int((_q.nmin < 10).sum()), n_tasks=int(len(_tm)), n_tasks_lt10=int((_tm < 10).sum()))
if os.path.exists("results/a7/a5/statistics_a5.json"): V["A7a5"] = conv4(json.load(open("results/a7/a5/statistics_a5.json")))
if os.path.exists("results/a7/ecoli_cefotaxime_diag.json"): V["A7cef"] = json.load(open("results/a7/ecoli_cefotaxime_diag.json"))
if os.path.exists("results/a7/c5_independent_strata.json"): V["C5"] = json.load(open("results/a7/c5_independent_strata.json"))
if os.path.exists("results/a7/c5_salmonella_sens.json"): V["C5SAL"] = json.load(open("results/a7/c5_salmonella_sens.json"))
if os.path.exists("results/a7/c5_data_audit.json"): V["C5D"] = json.load(open("results/a7/c5_data_audit.json"))
if os.path.exists("results/a11/statistics_a11.json"): V["A11"] = json.load(open("results/a11/statistics_a11.json"))
# ---- disclosures requested in review cycle 1 (platforms, per-species locked share, first A1 confirmation) ----
pl = d.laboratory_typing_platform.fillna("unknown").str.lower()
fam = np.select([pl.str.contains("sensitit"), pl.str.contains("vitek"), pl.str.contains("phoenix"), pl.isin(["unknown", "na", "missing"])], ["sensititre", "vitek", "phoenix", "unknown"], "other")
sh = pd.Series(fam).value_counts(normalize=True)
ne = s[s.split != "external_temporal"]; ls = ne.groupby("species").split.apply(lambda x: float((x == "locked_test").mean()))
A1v = json.load(open("results/statistics_A1.json"))
V["disc"] = dict(plat_sensititre=float(sh.get("sensititre", 0)), plat_vitek=float(sh.get("vitek", 0)), plat_phoenix=float(sh.get("phoenix", 0)), plat_unknown=float(sh.get("unknown", 0)),
                 locked_share_min=float(ls.min()), locked_share_max=float(ls.max()), locked_share_salmonella=float(ls["Salmonella enterica"]),
                 a1v1_h1_diff=A1v["A1H1_fresh_locked_test"]["results"][0]["mean_diff"], a1v1_h1_p=A1v["A1H1_fresh_locked_test"]["results"][0]["p_holm"],
                 a1v1_h2reg_diff=A1v["A1H2_fresh_locked_test"]["results"][0]["mean_diff"], a1v1_h2reg_p=A1v["A1H2_fresh_locked_test"]["results"][0]["p_holm"],
                 a1v1_h2bin_diff=A1v["A1H2_fresh_locked_test"]["results"][1]["mean_diff"], a1v1_h2bin_p=A1v["A1H2_fresh_locked_test"]["results"][1]["p_holm"])
V["const"] = dict(a6_min_exact=200, a6_f25="25%", a6_f40="40%", py="3.13", xgb="3.4.1", skl="1.9.1", scipy="1.18.1", statsmodels="0.15.0", db="2026-10-29.1", amr_commit="bcd1d06",
                  n_boot=10000, n_boot_task=2000, seed=20261130, n_configs=12, n_folds=5, n_seeds=10, min_count=5, cores=4, margin="0.02", qc_tol="0.15", min_train=500, min_test=100, min_minority="5%", fresh_train=200, fresh_test=50, vme_limit="1.5%", me_limit="3%",
                  thr="0.5", ci90="90%", margin_ea="0.05", e1_min_exact=200, e1_fracs="0.1, 0.25 or 0.4", f10="10%", f25="25%", f40="40%", sigmas="{0.25, 0.5, 1, 1.5, 2}", sig_lo="0.5", sig_hi="2",
                  e9_min_carriers=20, e9_boot=200, multisub_share="10%",
                  a7_alpha="0.05", a7_shift_max=10, a7_sxt="1:19", a7_wcb="9,999", a7_ci="95%", a7_ex_s=8, a7_ex_r=32, a7_ex_gt=8, a7_nconf=4, a7_ninner=2, a7_minor="5%", power="80%", c5_uncat="30%", n_family=8, a8_min_n=100, a8_min_class=10, a8_seeds="ten", a9_risk="0.10", a9_perm="9,999", a8_release="July 2026", a10_pen_min="0.05", a10_bal="10%", a10_sel="20%")  # A3 protocol constants (experiments/PREREGISTRATION.md, amendment A3)
json.dump(V, open("results/manuscript_values.json", "w"), indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o))
print("keys:", list(V))
