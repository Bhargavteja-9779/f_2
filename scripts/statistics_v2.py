#!/usr/bin/env python3
"""Amendment A2 statistical analysis (experiments/PREREGISTRATION.md, Amendment A2).
Input: results/raw_results_v2.csv (scripts/summarise_runs.py results/runs_v2 results/raw_results_v2.csv).
Output: results/statistics_v2.json, results/task_level_v2.csv.
Unit of analysis = task (seed-averaged metric). Holm correction within the pre-registered families (RQ2, RQ3, RQ4, A1),
never per scenario. Every comparison reports mean and median paired differences, wins/losses/ties, Wilcoxon and sign-test p,
a species-cluster bootstrap CI of the mean difference and a leave-one-species-out sensitivity analysis."""
import sys, json
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, binomtest
from statsmodels.stats.multitest import multipletests
from bpdrift.breakpoints import lookup

SEED = 20261201
raw = pd.read_csv("results/raw_results_v2.csv")
NUM = [c for c in ["bacc", "sens", "spec", "vme", "me", "vme_std", "me_std", "brier", "ece", "ea_interval", "ea_exact", "n", "n_R", "n_S", "n_I", "n_exact"] if c in raw]
key = lambda r: f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}"
MAIN = [key(r) for r in pd.read_csv("data/splits/task_selection.csv").query("selected").itertuples()]
FRESH = [key(r) for r in pd.read_csv("data/splits/task_selection_fresh.csv").query("selected").itertuples()]
T = raw.groupby(["task", "method", "eval_set", "edition"])[NUM].mean().reset_index()
T["species"] = T.task.str.split("__").str[0]
T["taskset"] = np.where(T.task.isin(MAIN), "main", np.where(T.task.isin(FRESH), "fresh", "other"))
T.to_csv("results/task_level_v2.csv", index=False)

def table(taskset, evset, edition, metric):
    a = T[(T.taskset == taskset) & (T.eval_set == evset) & (T.edition == edition)]
    return a.pivot(index="task", columns="method", values=metric)

def species_boot_mean(dif, species, n=10000, rng=None):
    rng = rng or np.random.default_rng(SEED)
    sp = pd.Series(dif, index=species); groups = [g.values for _, g in sp.groupby(level=0)]
    k = len(groups); out = np.empty(n)
    for i in range(n):
        pick = rng.integers(0, k, k)
        vals = np.concatenate([groups[j][rng.integers(0, len(groups[j]), len(groups[j]))] for j in pick])
        out[i] = vals.mean()
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]

def wil(d):
    d = np.asarray(d)
    if len(d) < 5 or not np.any(d != 0): return 1.0
    try: return float(wilcoxon(d).pvalue)
    except ValueError: return 1.0

def one(taskset, evset, edition, metric, prop, comp, tasks=None, label=None):
    a = table(taskset, evset, edition, metric)
    if tasks is not None: a = a.loc[a.index.intersection(tasks)]
    if prop not in a or comp not in a: return dict(label=label, prop=prop, comparator=comp, n_tasks=0, note="missing")
    x = a[[prop, comp]].dropna()
    if len(x) < 5: return dict(label=label, prop=prop, comparator=comp, n_tasks=int(len(x)), note="too few tasks")
    dif = (x[prop] - x[comp]).values; sp = x.index.str.split("__").str[0].values
    rng = np.random.default_rng(SEED)
    medboot = [np.median(dif[rng.integers(0, len(dif), len(dif))]) for _ in range(10000)]
    w, l = int((dif > 1e-9).sum()), int((dif < -1e-9).sum())
    loso = {}
    for s in sorted(set(sp)):
        m = sp != s
        if m.sum() >= 5: loso[s] = dict(n=int(m.sum()), mean_diff=float(dif[m].mean()), p=wil(dif[m]))
    return dict(label=label, taskset=taskset, eval_set=evset, edition=edition, metric=metric, prop=prop, comparator=comp,
                n_tasks=int(len(x)), n_species=int(len(set(sp))), mean_prop=float(x[prop].mean()), mean_comp=float(x[comp].mean()),
                median_prop=float(x[prop].median()), median_comp=float(x[comp].median()),
                mean_diff=float(dif.mean()), median_diff=float(np.median(dif)),
                median_diff_ci95=[float(np.percentile(medboot, 2.5)), float(np.percentile(medboot, 97.5))],
                median_diff_lower_975=float(np.percentile(medboot, 2.5)),
                mean_diff_species_ci95=species_boot_mean(dif, sp), wins=w, losses=l, ties=int(len(dif) - w - l),
                p_wilcoxon=wil(dif), p_sign=float(binomtest(w, w + l).pvalue) if w + l else 1.0,
                loso=loso, loso_p_max=float(max(v["p"] for v in loso.values())) if loso else None,
                loso_mean_diff_range=[float(min(v["mean_diff"] for v in loso.values())), float(max(v["mean_diff"] for v in loso.values()))] if loso else None)

def family(name, comps):
    """comps: list of kwargs for one(); Holm over the comparisons with a p-value."""
    res = [one(**c) for c in comps]
    ok = [r for r in res if "p_wilcoxon" in r]
    if ok:
        adj = multipletests([r["p_wilcoxon"] for r in ok], method="holm")[1]
        for r, q in zip(ok, adj): r["p_holm"] = float(q); r["significant_holm"] = bool(q < 0.05)
    return dict(family=name, results=res)

def tasks_bp_differ(ed_a, ed_b, taskset_tasks):
    out = []
    for t in taskset_tasks:
        sp, dr = t.split("__"); sp = sp.replace("_", " "); dr = dr.replace("_", " ")
        a = lookup(sp, dr, ed_a); b = lookup(sp, dr, ed_b)
        if a and b and (a["S"] != b["S"] or a["R"] != b["R"]): out.append(t)
    return out

S = {}
t20 = tasks_bp_differ("CLSI 2020", "CLSI 2026", MAIN); tEU = tasks_bp_differ("CLSI 2026", "EUCAST 2026", MAIN)
S["RQ3_tasks"] = dict(clsi2020_vs_2026_differ=t20, clsi2026_vs_eucast2026_differ=tEU)
for ev in ["locked_test", "external_temporal", "locked_test_cluster_disjoint", "external_temporal_cluster_disjoint"]:
    P = "aft_xgb"
    S[f"RQ2_{ev}"] = family("RQ2", [dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp=c) for c in ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored"]])
    S[f"RQ2EA_{ev}"] = family("RQ2-EA (secondary)", [dict(taskset="main", evset=ev, edition="EA", metric=m, prop=P, comp=c, label=m)
                                                    for m in ["ea_interval", "ea_exact"] for c in ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored"]])
    S[f"RQ3_{ev}"] = family("RQ3 (one family, stale-edition classifiers)", [
        dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp="binary_clsi2020", tasks=t20, label="CLSI 2020 -> CLSI 2026"),
        dict(taskset="main", evset=ev, edition="EUCAST 2026", metric="bacc", prop=P, comp="binary_harmonised", tasks=tEU, label="CLSI 2026 -> EUCAST 2026"),
        dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp="binary_eucast2026", tasks=tEU, label="EUCAST 2026 -> CLSI 2026")])
    S[f"RQ3ref_{ev}"] = family("RQ3 reference: classifiers retrained for the evaluated edition (descriptive)", [
        dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp="binary_harmonised", tasks=t20, label="CLSI 2026 retrained"),
        dict(taskset="main", evset=ev, edition="EUCAST 2026", metric="bacc", prop=P, comp="binary_eucast2026", tasks=tEU, label="EUCAST 2026 retrained")])
    S[f"RQ4_{ev}"] = family("RQ4", [dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp=c)
                                   for c in ["reg_exact_xgb", "multiclass_xgb", "linear_interval", "binary_deposited", "binary_harmonised", "amrfinder_rule", "majority"]])
    S[f"ABL_{ev}"] = family("ablations (descriptive)", [dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop=P, comp="abl_aft_genes_only"),
                                                       dict(taskset="main", evset=ev, edition="CLSI 2026", metric="bacc", prop="aft_hier", comp="abl_aft_hier", label="rule column")])
    for ts in ["main", "fresh"]:
        S[f"A1_{ts}_{ev}"] = family("A1", [dict(taskset=ts, evset=ev, edition="CLSI 2026", metric="bacc", prop="aft_hier", comp=c) for c in ["aft_xgb", "reg_exact_hier", "binary_harmonised_hier"]])
        S[f"A2ctrl_{ts}_{ev}"] = family("A2 controls: same hierarchical features, other learners (descriptive)",
                                        [dict(taskset=ts, evset=ev, edition="CLSI 2026", metric="bacc", prop="aft_hier", comp=c) for c in ["linear_interval_hier", "logistic_hier", "binary_harmonised_hier", "reg_exact_hier"]])
# pre-registered RQ3 non-inferiority vs binary_harmonised (all tasks, CLSI 2026, locked test): one-sided 97.5% bootstrap of the median difference
r = one("main", "locked_test", "CLSI 2026", "bacc", "aft_xgb", "binary_harmonised")
S["NI_aft_vs_binary_harmonised"] = dict(margin=-0.02, median_lower_975=r["median_diff_lower_975"], mean_species_ci95=r["mean_diff_species_ci95"],
                                        noninferior_median=r["median_diff_lower_975"] > -0.02, noninferior_mean_species=r["mean_diff_species_ci95"][0] > -0.02, detail=r)
r = one("main", "locked_test", "CLSI 2026", "bacc", "aft_hier", "binary_harmonised_hier")
S["NI_aft_hier_vs_binary_harmonised_hier"] = dict(margin=-0.02, median_lower_975=r["median_diff_lower_975"], mean_species_ci95=r["mean_diff_species_ci95"],
                                                  noninferior_median=r["median_diff_lower_975"] > -0.02, noninferior_mean_species=r["mean_diff_species_ci95"][0] > -0.02, detail=r)

# per-method summaries (locked test, CLSI 2026): median/mean bacc, clinical error rates, calibration; EA for MIC-level methods
summ = {}
for ts in ["main", "fresh"]:
    for ev in ["locked_test", "external_temporal"]:
        a = T[(T.taskset == ts) & (T.eval_set == ev) & (T.edition == "CLSI 2026")]
        e = T[(T.taskset == ts) & (T.eval_set == ev) & (T.edition == "EA")]
        d = {}
        for m, g in a.groupby("method"):
            d[m] = dict(n_tasks=int(len(g)), bacc_median=float(g.bacc.median()), bacc_mean=float(g.bacc.mean()),
                        vme_std_median=float(g.vme_std.median()), me_std_median=float(g.me_std.median()),
                        vme_std_pooled=float((g.vme_std * g.n_R).sum() / g.n_R.sum()) if g.n_R.sum() else None,
                        me_std_pooled=float((g.me_std * g.n_S).sum() / g.n_S.sum()) if g.n_S.sum() else None,
                        tasks_meeting_fda=int(((g.vme_std <= 0.015) & (g.me_std <= 0.03)).sum()),
                        ece_median=float(g.ece.median()), brier_median=float(g.brier.median()))
            ge = e[e.method == m]
            if len(ge): d[m].update(ea_interval_median=float(ge.ea_interval.median()), ea_exact_median=float(ge.ea_exact.median()),
                                    ea_exact_pooled=float((ge.ea_exact * ge.n_exact).sum() / ge.n_exact.sum()) if ge.n_exact.sum() else None)
        summ[f"{ts}_{ev}"] = d
S["method_summary"] = summ
S["per_species_locked_test"] = {sp: {m: float(g.bacc.median()) for m, g in gg.groupby("method")}
                                for sp, gg in T[(T.taskset == "main") & (T.eval_set == "locked_test") & (T.edition == "CLSI 2026")].groupby("species")}
json.dump(S, open("results/statistics_v2.json", "w"), indent=1, default=float)
print("written results/statistics_v2.json")
