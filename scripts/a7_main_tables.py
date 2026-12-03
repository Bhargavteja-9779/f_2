#!/usr/bin/env python3
"""R44-2: move the paired comparisons of main Tables 2, 3, 5, 6, 7 and Figures 4-6 to the corrected (amendment A7, 'v7') categorical
truth and to genus-level inference (scripts/genus_inference.genus_level: mean of genus means, t-interval over genera, exact sign-flip p).

Inputs are STORED results only; nothing is refitted and no prediction file is opened, so this script makes NO new test-set access and
writes no row to results/test_access_log.csv:
  - results/a7/rescore_task_level.csv  per task x method x eval_set x subset metrics under the v2 and v7 truth (A7/V1 re-scoring);
  - results/a7/v2_task_level.csv       balanced accuracy of the CLSI 2026 classifiers refitted on corrected labels (A7/V2);
  - results/task_level_v2.csv          seed-averaged v2 task metrics, used ONLY for comparisons that have no v7 counterpart
                                       (other breakpoint editions, the 15 A1 tasks, hierarchical regression/logistic learners,
                                       the genes-only and rule-column ablations); those rows are labelled truth = 'v2' (Deviation D17);
  - results/statistics_v2.json, results/posthoc_v2.json  published v2 estimates (mean difference, species-cluster CI, Holm p), copied for the change record.
Classifier rows: wherever a v7 comparison involves binary_harmonised or binary_harmonised_hier on balanced accuracy at threshold 0.5
over all isolates, the classifier refitted on corrected labels (A7/V2) is used, as for F4 in Table 8.

These comparisons are DESCRIPTIVE: 'genus-level t-interval and sign-flip p, not multiplicity-adjusted, outside the registered family F'.
No Holm correction is applied across them; the registered family F1-F8 (Table 8) is unchanged.
Outputs: results/a7/main_v7.json, results/a7/main_v7_task_level.csv"""
import json, sys
sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from genus_inference import genus_level

OUT = "results/a7"
LABEL = "genus-level t-interval and sign-flip p, not multiplicity-adjusted, outside the registered family F"
R = pd.read_csv(f"{OUT}/rescore_task_level.csv")
RF = pd.read_csv(f"{OUT}/v2_task_level.csv")                      # refitted classifiers (A7/V2), bacc at threshold 0.5, all isolates
T2 = pd.read_csv("results/task_level_v2.csv")
S2 = json.load(open("results/statistics_v2.json"))
T20, TEU = S2["RQ3_tasks"]["clsi2020_vs_2026_differ"], S2["RQ3_tasks"]["clsi2026_vs_eucast2026_differ"]
REFIT = {"binary_harmonised", "binary_harmonised_hier"}
SPECIES = dict(zip(R.task, R.species))
EVS = ["locked_test", "external_temporal"]


def v7_table(ev, subset, metric, tag="v7"):
    """task x method matrix under truth `tag` (v7 or v2) from the A7 re-scoring; refitted classifiers substituted for v7 bAcc (all isolates)."""
    col = {"bacc": f"bacc_t05_{tag}", "ea_interval": f"ea_interval_{tag}", "ea_exact": f"ea_exact_{tag}"}[metric]
    x = R[(R.eval_set == ev) & (R.subset == subset)].pivot_table(index="task", columns="method", values=col)
    if tag == "v7" and metric == "bacc" and subset == "all":
        rf = RF[RF.eval_set == ev].pivot_table(index="task", columns="method", values="bacc")
        for m in REFIT:
            x[m] = rf[m].reindex(x.index) if m in rf else np.nan
    return x


SF = pd.read_csv(f"{OUT}/safety_v7_task_level.csv") if __import__("os").path.exists(f"{OUT}/safety_v7_task_level.csv") else None
SF = SF[SF.primary] if SF is not None else None


def sf_table(taskset, ev):
    """R46-8/R51-6/R52-6: bAcc (threshold 0.5) under the corrected CLSI 2026 truth for every stored method and both task sets, from the
    logged re-scoring scripts/a7_safety_v7.py (main-task CLSI 2026 classifiers refitted on corrected labels)."""
    return SF[(SF.taskset == taskset) & (SF.eval_set == ev)].pivot_table(index="task", columns="method", values="bacc")


def v2_table(taskset, ev, edition, metric):
    a = T2[(T2.taskset == taskset) & (T2.eval_set == ev) & (T2.edition == edition)]
    return a.pivot(index="task", columns="method", values=metric)


def summarise(x, a, b, tasks=None):
    if tasks is not None: x = x.loc[x.index.intersection(tasks)]
    if a not in x or b not in x: return None, None
    y = x[[a, b]].dropna()
    if len(y) < 5: return None, None
    d = (y[a] - y[b]); sp = [SPECIES.get(t, t.split("__")[0].replace("_", " ")) for t in y.index]
    o = genus_level(d.values, sp)
    w, l = int((d > 1e-9).sum()), int((d < -1e-9).sum())
    o.update(wins=w, losses=l, ties=int(len(d) - w - l), mean_prop=float(y[a].mean()), mean_comp=float(y[b].mean()))
    return o, pd.DataFrame(dict(task=y.index, species=sp, prop_value=y[a].values, comp_value=y[b].values, diff=d.values))


PHV2 = json.load(open("results/posthoc_v2.json"))


def published(key, comp, metric):
    rows = PHV2[key] if key.startswith("PH") else S2.get(key, {}).get("results", [])
    for r in rows:
        if r.get("comparator") == comp and r.get("metric") == metric and "p_holm" in r:
            return dict(mean_diff=r["mean_diff"], median_diff=r["median_diff"], species_cluster_ci95=r["mean_diff_species_ci95"],
                        p_holm=r["p_holm"], wins=r["wins"], losses=r["losses"], n_tasks=r["n_tasks"])
    return None


C, TL = {}, []


def add(cid, where, question, ev, prop, comp, metric="bacc", subset="all", truth="v7", taskset="main", edition="CLSI 2026", tasks=None,
        scenario=None, pub=None):
    if truth == "v7":
        o, td = summarise(v7_table(ev, subset, metric), prop, comp, tasks)
        ref, _ = summarise(v7_table(ev, subset, metric, "v2"), prop, comp, tasks)     # same re-scoring, pre-A7 truth, original classifiers
        src = "rescore_task_level.csv (v7)" + (" + refitted classifier (v2_task_level.csv)" if metric == "bacc" and subset == "all" and {prop, comp} & REFIT else "")
    elif SF is not None and metric == "bacc" and subset == "all" and edition == "CLSI 2026" and summarise(sf_table(taskset, ev), prop, comp, tasks)[0] is not None:
        o, td = summarise(sf_table(taskset, ev), prop, comp, tasks); ref, _ = summarise(v2_table(taskset, ev, edition, metric), prop, comp, tasks); truth = "v7"
        src = "safety_v7_task_level.csv (v7 re-scoring of stored predictions" + ("; fresh-task classifier trained on pre-A7 labels)" if taskset == "fresh" else ")")
    else:
        o, td = summarise(v2_table(taskset, ev, edition, metric), prop, comp, tasks); ref = None
        src = "task_level_v2.csv (superseded v2 truth; Deviation D17)"
    if o is None: return
    o.update(id=cid, where=where, question=question, eval_set=ev, subset=subset, prop=prop, comparator=comp, metric=metric, truth=truth,
             taskset=taskset, edition=edition if metric == "bacc" else "EA", scenario=scenario, source=src, inference=LABEL)
    if ref is not None and "safety_v7" in src: o["v2_reference"] = {k: ref[k] for k in ("mean_of_genus_means", "t_ci95", "wins", "losses") if k in ref}
    elif ref is not None: o["v2_rescore_reference"] = {k: ref[k] for k in ("mean_of_genus_means", "t_ci95", "median_over_tasks", "wins", "losses") if k in ref}
    if pub: o["published_v2"] = published(*pub)
    C[cid] = o; td.insert(0, "comparison", cid); td["truth"] = truth; TL.append(td)


for ev in EVS:
    # Table 3 / Figure 4: RQ2 (censoring handling), all isolates and A7-independent isolates (replaces the v2 cluster-disjoint subset)
    for sb in ["all", "independent"]:
        for met in ["bacc", "ea_interval", "ea_exact"]:
            for c in ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored"]:
                key = f"RQ2_{ev}" if met == "bacc" else f"RQ2EA_{ev}"
                add(f"RQ2_{ev}_{sb}_{met}_{c}", "Table 3; Figure 4" if sb == "all" else "Table 3", "RQ2", ev, "aft_xgb", c, met, sb,
                    pub=(key, c, met) if sb == "all" else None)
    # Table 5 / Figure 5B: RQ4 comparators
    for c in ["reg_exact_xgb", "multiclass_xgb", "linear_interval", "binary_deposited", "binary_harmonised", "amrfinder_rule", "majority"]:
        add(f"RQ4_{ev}_{c}", "Table 5; Figure 5B", "RQ4", ev, "aft_xgb", c, pub=(f"RQ4_{ev}", c, "bacc"))
    # Table 5: ablations without v7 re-scoring (methods not re-scored by A7/V1)
    add(f"ABL_{ev}_abl_aft_genes_only", "Table 5", "ablation", ev, "aft_xgb", "abl_aft_genes_only", truth="v2", pub=(f"ABL_{ev}", "abl_aft_genes_only", "bacc"))
    add(f"ABL_{ev}_abl_aft_hier", "Table 5", "ablation", ev, "aft_hier", "abl_aft_hier", truth="v2", pub=(f"ABL_{ev}", "abl_aft_hier", "bacc"))
    # Table 6 / Figure 6: RQ3 portability. Only the CLSI 2026 reference row is evaluated under CLSI 2026 with a re-scored comparator.
    add(f"RQ3_{ev}_CLSI2020_to_CLSI2026", "Table 6; Figure 6", "RQ3 (stale classifier)", ev, "aft_xgb", "binary_clsi2020", truth="v2", tasks=T20,
        scenario="CLSI 2020 -> CLSI 2026", pub=(f"RQ3_{ev}", "binary_clsi2020", "bacc"))
    add(f"RQ3_{ev}_CLSI2026_to_EUCAST2026", "Table 6; Figure 6", "RQ3 (stale classifier)", ev, "aft_xgb", "binary_harmonised", truth="v2", edition="EUCAST 2026",
        tasks=TEU, scenario="CLSI 2026 -> EUCAST 2026", pub=(f"RQ3_{ev}", "binary_harmonised", "bacc"))
    add(f"RQ3_{ev}_EUCAST2026_to_CLSI2026", "Table 6; Figure 6", "RQ3 (stale classifier)", ev, "aft_xgb", "binary_eucast2026", truth="v2", tasks=TEU,
        scenario="EUCAST 2026 -> CLSI 2026", pub=(f"RQ3_{ev}", "binary_eucast2026", "bacc"))
    add(f"RQ3ref_{ev}_CLSI2026", "Table 6; Figure 6", "reference (retrained classifier)", ev, "aft_xgb", "binary_harmonised", tasks=T20,
        scenario="CLSI 2026 retrained", pub=(f"RQ3ref_{ev}", "binary_harmonised", "bacc"))
    add(f"RQ3ref_{ev}_EUCAST2026", "Table 6; Figure 6", "reference (retrained classifier)", ev, "aft_xgb", "binary_eucast2026", truth="v2", edition="EUCAST 2026",
        tasks=TEU, scenario="EUCAST 2026 retrained", pub=(f"RQ3ref_{ev}", "binary_eucast2026", "bacc"))
    # Table 7 / Figure 5B: hierarchical features (A1, A2 controls); main tasks under v7 where both methods were re-scored
    for ts in ["main", "fresh"]:
        for c in ["aft_xgb", "reg_exact_hier", "binary_harmonised_hier", "linear_interval_hier", "logistic_hier"]:
            fam = "A1 (registered)" if c in ("aft_xgb", "reg_exact_hier", "binary_harmonised_hier") else "A2 controls (descriptive)"
            tr = "v7" if ts == "main" and c in ("aft_xgb", "binary_harmonised_hier") else "v2"
            pk = f"A1_{ts}_{ev}" if fam.startswith("A1") else f"A2ctrl_{ts}_{ev}"
            add(f"A1_{ts}_{ev}_{c}", "Table 7" + ("; Figure 5B" if ts == "main" and c != "aft_xgb" else ""), fam, ev, "aft_hier", c, truth=tr, taskset=ts,
                pub=(pk, c, "bacc"))
    # Figure 5A / Section 3.7: hierarchical minus allele-level features, same learner (post hoc)
    for h, a in [("aft_hier", "aft_xgb"), ("reg_exact_hier", "reg_exact_xgb"), ("linear_interval_hier", "linear_interval"), ("binary_harmonised_hier", "binary_harmonised")]:
        tr = "v7" if a in ("aft_xgb", "binary_harmonised") else "v2"
        add(f"PH1_{ev}_{a}", "Figure 5A", "PH1 (post hoc)", ev, h, a, truth=tr, pub=(f"PH1_{ev}", a, "bacc"))
    # Section 3.5: hierarchical classifier minus rule at the training-prevalence threshold is in statistics_a7.json (V1); not repeated here.

# Table 2: per-method summary under v7 (bAcc at threshold 0.5, EA); error-rate columns stay on the v2 truth (no v7 re-scoring of VME/ME/ECE)
MS = {}
for ev in EVS:
    b = v7_table(ev, "all", "bacc"); ei = v7_table(ev, "all", "ea_interval"); ee = v7_table(ev, "all", "ea_exact"); d = {}
    for m in b.columns:
        x = b[m].dropna()
        d[m] = dict(n_tasks=int(len(x)), bacc_median=float(x.median()), bacc_mean=float(x.mean()),
                    ea_interval_median=float(ei[m].median()) if m in ei and ei[m].notna().any() else None,
                    ea_exact_median=float(ee[m].median()) if m in ee and ee[m].notna().any() else None,
                    classifier_refitted=m in REFIT)
    MS[ev] = d

json.dump(dict(label=LABEL, note="R44-2 / Deviation D17: v7 = corrected A7 truth; rows with truth 'v2' could not be moved from stored files.",
               comparisons=C, method_summary=MS), open(f"{OUT}/main_v7.json", "w"), indent=1, default=float)
pd.concat(TL).to_csv(f"{OUT}/main_v7_task_level.csv", index=False)
for k, v in C.items():
    if v["subset"] == "all" and v["eval_set"] == "locked_test":
        print(f"{k:48s} {v['truth']} {v['mean_of_genus_means']:+.3f} [{v['t_ci95'][0]:+.3f}, {v['t_ci95'][1]:+.3f}] sf={v['signflip_p']:.3f} {v['wins']}/{v['losses']}")
