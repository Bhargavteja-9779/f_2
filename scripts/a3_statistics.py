#!/usr/bin/env python3
"""Amendment A3 statistics. Primary inference: mean paired difference over tasks with a two-stage species-cluster bootstrap
95% CI (resample species, then tasks within species; 10,000 resamples, seed 20261202); 'supported' iff the CI excludes 0.
Equivalence (TOST): 90% CI within +-0.02 (bAcc) or +-0.05 (EA, MAE in steps: +-0.25). Task-level Wilcoxon p is secondary.
Inputs: results/a3/{e1,e2,e5,e9}/*.csv, results/a3/rescore_task_level.csv. Output: results/a3/statistics_a3.json and CSV tables."""
import glob, json, os
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, spearmanr

SEED = 20261202; NB = 10000; OUT = "results/a3"
MARGIN = dict(bacc=0.02, ea_exact=0.05, ea_interval=0.05, mae=0.25, bias=0.25, ece=0.02)

def cluster_boot(vals, species, stat=np.mean, n=NB):
    rng = np.random.default_rng(SEED); s = pd.Series(np.asarray(vals, float), index=np.asarray(species)).dropna()
    groups = [g.values for _, g in s.groupby(level=0)]; k = len(groups); out = np.empty(n)
    for i in range(n):
        pick = rng.integers(0, k, k)
        out[i] = stat(np.concatenate([groups[j][rng.integers(0, len(groups[j]), len(groups[j]))] for j in pick]))
    return out

def compare(diff, species, metric):
    d = pd.Series(np.asarray(diff, float)); ok = d.notna().values; d = d[ok].values; sp = np.asarray(species)[ok]
    if len(d) < 3: return dict(n_tasks=int(len(d)))
    b = cluster_boot(d, sp); m = MARGIN.get(metric, 0.02)
    lo95, hi95 = np.percentile(b, [2.5, 97.5]); lo90, hi90 = np.percentile(b, [5, 95])
    try: p = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
    except ValueError: p = float("nan")
    verdict = "supported (CI excludes 0)" if (lo95 > 0 or hi95 < 0) else ("equivalent" if (lo90 > -m and hi90 < m) else "inconclusive")
    return dict(mean=float(d.mean()), median=float(np.median(d)), ci95=[float(lo95), float(hi95)], ci90=[float(lo90), float(hi90)], margin=m,
                verdict=verdict, wins=int((d > 0).sum()), losses=int((d < 0).sum()), n_tasks=int(len(d)), n_species=int(len(set(sp))), wilcoxon_p=p)

def load(part):
    fs = glob.glob(f"{OUT}/{part}/*.csv"); return pd.concat([pd.read_csv(f) for f in fs], ignore_index=True) if fs else pd.DataFrame()

S = {}
# ---------------- E1 re-censoring ----------------
e1 = load("e1")
if len(e1):
    e1 = e1[e1.get("skipped").isna()] if "skipped" in e1 else e1
    T = e1.groupby(["task", "species", "side", "frac", "treatment"])[["ea_exact", "mae", "bias", "bacc", "realised_frac"]].mean().reset_index()
    T.to_csv(f"{OUT}/e1_task_level.csv", index=False)
    res = []
    pairs = [("interval", "collapse"), ("interval", "reg_exact"), ("collapse_half", "collapse"), ("size_matched", "drop"), ("interval", "drop")]
    for (side, frac), g in T[T.frac > 0].groupby(["side", "frac"]):
        W = g.pivot_table(index=["task", "species"], columns="treatment", values=["ea_exact", "mae", "bias", "bacc"])
        for a, b in pairs:
            for met in ["ea_exact", "mae", "bacc"]:
                if (met, a) not in W or (met, b) not in W: continue
                dif = (W[(met, a)] - W[(met, b)]); r = compare(dif.values, dif.index.get_level_values("species"), met)
                res.append(dict(side=side, frac=frac, contrast=f"{a} - {b}", metric=met, realised_frac=float(g.realised_frac.mean()), **r))
    # reference: censoring cost of each treatment relative to the uncensored fit (f = 0, interval)
    ref = T[T.frac == 0].set_index(["task", "species"]).query("treatment == 'interval'")[["ea_exact", "bacc"]]
    for (side, frac, tr), g in T[T.frac > 0].groupby(["side", "frac", "treatment"]):
        gg = g.set_index(["task", "species"]).join(ref, rsuffix="_ref", how="inner")
        for met in ["ea_exact", "bacc"]:
            dif = gg[met] - gg[met + "_ref"]
            res.append(dict(side=side, frac=frac, contrast=f"{tr} - uncensored", metric=met, realised_frac=float(g.realised_frac.mean()), **compare(dif.values, dif.index.get_level_values("species"), met)))
    R = pd.DataFrame(res); R.to_csv(f"{OUT}/e1_contrasts.csv", index=False)
    # E1-H1 dose-response: interval - collapse EA gain vs realised censored fraction, by side (task-level Spearman)
    dose = {}
    for side, g in T[T.frac > 0].groupby("side"):
        W = g.pivot_table(index=["task", "frac"], columns="treatment", values=["ea_exact", "realised_frac"])
        d = (W[("ea_exact", "interval")] - W[("ea_exact", "collapse")]); f = W[("realised_frac", "interval")]
        rho, p = spearmanr(f, d, nan_policy="omit"); dose[side] = dict(spearman_rho=float(rho), p=float(p), n=int(d.notna().sum()))
    S["E1"] = dict(n_tasks=int(T.task.nunique()), n_species=int(T.species.nunique()), dose_response=dose,
                   contrasts=R.to_dict("records"))

# ---------------- E2 size-matched discard control ----------------
e2 = load("e2")
if len(e2):
    T2 = e2.groupby(["task", "species", "treatment"])[["bacc", "ea_interval", "ea_exact", "n_fit", "prev_fit"]].mean().reset_index()
    T2.to_csv(f"{OUT}/e2_task_level.csv", index=False)
    W = T2.pivot_table(index=["task", "species"], columns="treatment", values=["bacc", "ea_interval"]).dropna()
    sp = W.index.get_level_values("species"); out = {}
    for met in ["bacc", "ea_interval"]:
        A, X, Z = W[(met, "all")], W[(met, "exact_only")], W[(met, "size_matched")]
        out[met] = {"all - exact_only": compare((A - X).values, sp, met), "all - size_matched": compare((A - Z).values, sp, met),
                    "size_matched - exact_only": compare((Z - X).values, sp, met)}
        if (met, "size_class_matched") in W:
            C = W[(met, "size_class_matched")]; out[met]["size_class_matched - exact_only"] = compare((C - X).values, sp, met)
        # share of the discard penalty explained by size = mean(all - size_matched) / mean(all - exact_only) (registered formula, A3 E2), species-cluster CI
        # Deviation D12: versions before 2026-12-03 reported 1 - this ratio (the share NOT explained by size) under this name.
        rng = np.random.default_rng(SEED); s = pd.DataFrame(dict(a=(A - Z).values, b=(A - X).values), index=sp)
        groups = [g.values for _, g in s.groupby(level=0)]; bs = []
        for _ in range(NB):
            pick = rng.integers(0, len(groups), len(groups)); v = np.concatenate([groups[j][rng.integers(0, len(groups[j]), len(groups[j]))] for j in pick])
            bs.append(v[:, 0].mean() / v[:, 1].mean() if v[:, 1].mean() != 0 else np.nan)
        share_size = s.a.mean() / s.b.mean()
        out[met]["share_of_penalty_explained_by_size"] = dict(estimate=float(share_size), ci95=[float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))])
        out[met]["share_of_penalty_not_explained_by_size"] = dict(estimate=float(1 - share_size), ci95=[float(1 - np.nanpercentile(bs, 97.5)), float(1 - np.nanpercentile(bs, 2.5))])
    out["median_exact_share"] = float(e2[e2.treatment == "all"].exact_share.median()); out["n_tasks"] = int(len(W))
    S["E2"] = out

# ---------------- E5 AFT scale ----------------
e5 = load("e5")
if len(e5):
    T5 = e5.groupby(["task", "species", "scale"])[["bacc", "ea_interval", "ea_exact", "ece", "val_nll"]].mean().reset_index()
    tuned = e5.groupby("task").tuned_scale.first()
    T5.to_csv(f"{OUT}/e5_task_level.csv", index=False)
    by = T5.groupby("scale")[["bacc", "ea_interval", "ea_exact", "ece", "val_nll"]].mean()
    nllsel = T5.loc[T5.groupby("task").val_nll.idxmin()].set_index("task"); tun = T5.set_index(["task", "scale"]).loc[[(t, s) for t, s in tuned.items()]].reset_index("scale")
    j = nllsel.join(tun, rsuffix="_tuned", how="inner")
    S["E5"] = dict(by_scale=by.reset_index().to_dict("records"), tuned_scale_counts={str(k): int(v) for k, v in tuned.value_counts().items()},
                   nll_selected_scale_counts={str(k): int(v) for k, v in nllsel.scale.value_counts().items()},
                   **{f"nll_selected - bacc_tuned [{m}]": compare((j[m] - j[m + "_tuned"]).values, j.species.values, m) for m in ["bacc", "ea_interval", "ea_exact", "ece"]})

# ---------------- E9 determinant shifts ----------------
e9 = load("e9")
if len(e9):
    e9 = e9[e9.get("skipped").isna()] if "skipped" in e9 else e9
    e9 = e9[e9.estimable.astype(bool)]
    W = e9.pivot_table(index=["task", "species", "family"], columns="treatment", values="shift").dropna()
    rc = e9.groupby(["task", "species", "family"]).share_carriers_right_censored.first().reindex(W.index)
    W["att_collapse"] = W["collapse"] - W["interval"]; W["att_exact"] = W["exact_only"] - W["interval"]; W["rc"] = rc
    W.reset_index().to_csv(f"{OUT}/e9_family_level.csv", index=False)
    sp = W.index.get_level_values("species"); out = dict(n_families=int(len(W)), n_tasks=int(W.index.get_level_values("task").nunique()))
    for a in ["att_collapse", "att_exact"]:
        rho, p = spearmanr(W.rc, W[a]); out[a] = dict(overall=compare(W[a].values, sp, "mae"), spearman_vs_right_censored=dict(rho=float(rho), p=float(p)))
        for lab, m in [("rc<0.25", W.rc < 0.25), ("0.25<=rc<0.5", (W.rc >= 0.25) & (W.rc < 0.5)), ("rc>=0.5", W.rc >= 0.5)]:
            out[a][lab] = compare(W.loc[m, a].values, sp[m.values], "mae")
    # agreement of interval-model shifts with the one-isolate-per-SNP-cluster refit
    q = e9[e9.treatment == "interval"].dropna(subset=["shift_one_per_cluster"])
    out["interval_vs_one_per_cluster"] = dict(spearman=float(spearmanr(q["shift"], q.shift_one_per_cluster)[0]), mean_abs_diff=float((q["shift"] - q.shift_one_per_cluster).abs().mean()), n=int(len(q)))
    out["interval_ci_excludes_0_share"] = float(((q.ci_lo > 0) | (q.ci_hi < 0)).mean())
    S["E9"] = out

# ---------------- E3/E4/E7/E6 re-scoring ----------------
rp = f"{OUT}/rescore_task_level.csv"
if os.path.exists(rp):
    R = pd.read_csv(rp); out = {}
    def pv(evset, subset, edition, metric):
        a = R[(R.eval_set == evset) & (R.subset == subset) & (R.edition == edition)]
        return a.pivot_table(index=["task", "species"], columns="method", values=metric)
    def cmp(W, a, b, met):
        if a not in W or b not in W: return None
        x = (W[a] - W[b]).dropna(); return compare(x.values, x.index.get_level_values("species"), met)
    for ev in ["locked_test", "external_temporal"]:
        e = {}
        # E3: constant predictor vs MIC models on exact and interval EA
        for met in ["ea_exact", "ea_interval"]:
            W = pv(ev, "all", "CLSI 2026", met)
            e[f"E3_{met}"] = {m: cmp(W, m, "majority", met) for m in ["aft_xgb", "aft_hier", "abl_aft_exactified", "abl_aft_drop_censored", "reg_exact_xgb", "reg_exact_hier", "linear_interval", "linear_interval_hier", "multiclass_xgb"]}
        # E4: prevalence threshold
        for met in ["bacc", "vme_std", "me_std"]:
            for thr in ["t05", "tprev"]:
                W = pv(ev, "all", "CLSI 2026", f"{met}_{thr}")
                e[f"E4_{met}_{thr}"] = {f"{a} - {b}": cmp(W, a, b, "bacc") for a, b in [("aft_xgb", "binary_harmonised"), ("aft_hier", "binary_harmonised_hier"), ("aft_xgb", "reg_exact_xgb"),
                                         ("aft_xgb", "abl_aft_exactified"), ("binary_harmonised_hier", "amrfinder_rule"), ("aft_hier", "amrfinder_rule"), ("logistic_hier", "amrfinder_rule"), ("aft_xgb", "amrfinder_rule")]}
        # E6: RQ3 with edition-tuned stale classifiers (both thresholds)
        st = json.load(open("results/statistics_v2.json"))["RQ3_tasks"]
        for thr in ["t05", "tprev"]:
            e[f"E6_RQ3_{thr}"] = {}
            for lab, edn, comp, tasks in [("CLSI 2020 -> CLSI 2026", "CLSI 2026", "binary_clsi2020_ed", st["clsi2020_vs_2026_differ"]),
                                          ("EUCAST 2026 -> CLSI 2026", "CLSI 2026", "binary_eucast2026_ed", st["clsi2026_vs_eucast2026_differ"]),
                                          ("CLSI 2026 -> EUCAST 2026 (positive class changes NS -> R)", "EUCAST 2026", "binary_harmonised", st["clsi2026_vs_eucast2026_differ"]),
                                          ("CLSI 2020 -> CLSI 2026 [v2 comparator]", "CLSI 2026", "binary_clsi2020", st["clsi2020_vs_2026_differ"])]:
                W = pv(ev, "all", edn, f"bacc_{thr}"); W = W[W.index.get_level_values("task").isin(tasks)]
                e[f"E6_RQ3_{thr}"][lab] = cmp(W, "aft_xgb", comp, "bacc")
        # E7 subsets: RQ2/RQ4 key contrasts
        if ev == "locked_test":
            for sub in ["all", "no_twins", "multi_submitter"]:
                W = pv(ev, sub, "CLSI 2026", "bacc_t05")
                e[f"E7_{sub}_bacc"] = {f"aft_xgb - {b}": cmp(W, "aft_xgb", b, "bacc") for b in ["reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored", "binary_harmonised", "amrfinder_rule"]}
                e[f"E7_{sub}_bacc"]["aft_hier - aft_xgb"] = cmp(W, "aft_hier", "aft_xgb", "bacc")
                W = pv(ev, sub, "CLSI 2026", "ea_interval")
                e[f"E7_{sub}_ea_interval"] = {f"aft_xgb - {b}": cmp(W, "aft_xgb", b, "ea_interval") for b in ["reg_exact_xgb", "abl_aft_exactified"]}
        out[ev] = e
    S["rescore"] = out
    S["rescore_subsets"] = json.load(open(f"{OUT}/rescore_subsets.json"))

json.dump(S, open(f"{OUT}/statistics_a3.json", "w"), indent=1, default=float)
print("wrote", f"{OUT}/statistics_a3.json", list(S))
