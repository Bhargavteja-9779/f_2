#!/usr/bin/env python3
"""Pre-registered statistical analysis (PREREGISTRATION §9). Input results/raw_results.csv (scripts/summarise_runs.py).
Output results/statistics.json and results/task_level.csv."""
import sys, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests
from bpdrift.breakpoints import lookup
rng = np.random.default_rng(20261130)
raw = pd.read_csv("results/raw_results.csv")
num = ["bacc", "sens", "spec", "vme", "me", "brier", "ece", "ea_interval", "ea_exact"]
num = [c for c in num if c in raw]
MAIN = set(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}" for r in pd.read_csv("data/splits/task_selection.csv").query("selected").itertuples())
raw = raw[raw.task.isin(MAIN)]   # v1 pre-registered analysis: the 53 v1 tasks only
T = raw.groupby(["task", "method", "eval_set", "edition"])[num].mean().reset_index()
T.to_csv("results/task_level.csv", index=False)
PROP = "aft_xgb"

def compare(evset, edition, metric, comps, tasks=None, family=""):
    a = T[(T.eval_set == evset) & (T.edition == edition)].pivot(index="task", columns="method", values=metric)
    if tasks is not None: a = a.loc[a.index.intersection(tasks)]
    res = []
    for c in comps:
        if c not in a or PROP not in a: continue
        x = a[[PROP, c]].dropna()
        if len(x) < 5: res.append(dict(comparator=c, n_tasks=len(x), note="too few tasks")); continue
        dif = (x[PROP] - x[c]).values
        try: p = wilcoxon(dif).pvalue if np.any(dif != 0) else 1.0
        except ValueError: p = 1.0
        boots = [np.median(dif[rng.integers(0, len(dif), len(dif))]) for _ in range(10000)]
        pos = (dif > 0).sum(); neg = (dif < 0).sum(); ranks = pd.Series(np.abs(dif)).rank().values
        rbc = (ranks[dif > 0].sum() - ranks[dif < 0].sum()) / ranks.sum() if ranks.sum() else 0.0
        res.append(dict(comparator=c, n_tasks=int(len(x)), mean_prop=float(x[PROP].mean()), mean_comp=float(x[c].mean()),
                        median_diff=float(np.median(dif)), ci95=[float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
                        ci_one_sided_975_lower=float(np.percentile(boots, 2.5)), wins=int(pos), losses=int(neg), p_raw=float(p), rank_biserial=float(rbc)))
    ok = [r for r in res if "p_raw" in r]
    if ok:
        adj = multipletests([r["p_raw"] for r in ok], method="holm")[1]
        for r, q in zip(ok, adj): r["p_holm"] = float(q); r["significant"] = bool(q < 0.05)
    return dict(family=family, eval_set=evset, edition=edition, metric=metric, results=res)

def tasks_bp_differ(ed_a, ed_b):
    sel = pd.read_csv("data/splits/task_selection.csv"); sel = sel[sel.selected]; out = []
    for r in sel.itertuples():
        a = lookup(r.species, r.drug, ed_a); b = lookup(r.species, r.drug, ed_b)
        if a and b and (a["S"] != b["S"] or a["R"] != b["R"]): out.append(f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}")
    return out

S = {}
base = ["reg_exact_xgb", "multiclass_xgb", "linear_interval", "binary_deposited", "binary_harmonised", "amrfinder_rule", "majority"]
for evset in ["locked_test", "external_temporal", "locked_test_cluster_disjoint", "external_temporal_cluster_disjoint"]:
    S[f"RQ2_{evset}_bacc"] = compare(evset, "CLSI 2026", "bacc", ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored"], family="RQ2")
    S[f"RQ2_{evset}_EA"] = compare(evset, "EA", "ea_interval", ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored", "multiclass_xgb", "linear_interval"], family="RQ2-EA")
    S[f"RQ4_{evset}_bacc"] = compare(evset, "CLSI 2026", "bacc", base, family="RQ4")
    S[f"ABL_{evset}_bacc"] = compare(evset, "CLSI 2026", "bacc", ["abl_aft_genes_only"], family="ablation")
    t20 = tasks_bp_differ("CLSI 2020", "CLSI 2026"); tEU = tasks_bp_differ("CLSI 2026", "EUCAST 2026")
    S[f"RQ3_{evset}_clsi2020_to_2026"] = compare(evset, "CLSI 2026", "bacc", ["binary_clsi2020", "binary_harmonised"], tasks=t20, family="RQ3")
    S[f"RQ3_{evset}_clsi2026_to_eucast2026"] = compare(evset, "EUCAST 2026", "bacc", ["binary_harmonised", "binary_eucast2026"], tasks=tEU, family="RQ3")
    S[f"RQ3_{evset}_eucast2026_to_clsi2026"] = compare(evset, "CLSI 2026", "bacc", ["binary_eucast2026"], tasks=tEU, family="RQ3")
    S[f"RQ3_tasks"] = dict(clsi2020_vs_2026_differ=t20, clsi2026_vs_eucast2026_differ=tEU)
ni = S["RQ4_locked_test_bacc"]["results"]; ni = [r for r in ni if r.get("comparator") == "binary_harmonised"]
S["RQ3_noninferiority_vs_binary_harmonised"] = dict(margin=-0.02, lower_bound=ni[0]["ci_one_sided_975_lower"] if ni else None,
                                                     noninferior=(ni[0]["ci_one_sided_975_lower"] > -0.02) if ni else None)
json.dump(S, open("results/statistics.json", "w"), indent=1, default=float); print("written results/statistics.json")
