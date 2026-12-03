#!/usr/bin/env python3
"""Amendment A4 statistics (S1, S1b, S2, S3, S4, S5). Primary inference as A3 (species-cluster bootstrap, compare());
S5 adds species-level t-interval and exact sign-flip p. Inputs: results/a4/*, results/a3/*. Output: results/a4/statistics_a4.json"""
import glob, json, os, sys, itertools, math
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import spearmanr, t as tdist
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise

import importlib.util
spec = importlib.util.spec_from_file_location("a3s_funcs", "scripts/a3_statistics.py")
src = open("scripts/a3_statistics.py").read().split("S = {}")[0]          # reuse cluster_boot/compare/load without running A3
ns = {}; exec(compile(src, "a3_statistics_funcs", "exec"), ns)
compare = ns["compare"]
OUT = "results/a4"; S = {}

def species_level(diff, species):
    s = pd.Series(np.asarray(diff, float), index=np.asarray(species)).dropna()
    m = s.groupby(level=0).mean(); k = len(m)
    if k < 2: return dict(n_species=k)
    mean = float(m.mean()); se = float(m.std(ddof=1) / math.sqrt(k)); q = tdist.ppf(0.975, k - 1)
    flips = [abs(np.mean(m.values * np.array(sg))) for sg in itertools.product([1, -1], repeat=k)]
    p = float(np.mean([f >= abs(mean) - 1e-15 for f in flips]))
    return dict(n_species=k, mean_of_species_means=mean, t_ci95=[mean - q * se, mean + q * se], signflip_p=p,
                species_means={str(a): float(b) for a, b in m.items()})

def both(diff, species, metric):
    c = compare(diff, species, metric); c["species_level"] = species_level(diff, species)
    sl = c["species_level"]; sup = c.get("verdict", "").startswith("supported")
    c["text_verdict"] = ("supported" if sup and sl.get("signflip_p", 1) < 0.05 else "supported at task level only" if sup else c.get("verdict"))
    return c

def kS(species, drug):
    bp = lookup(species, drug, "CLSI 2026"); return (bp["S"], round(math.log2(bp["S"]))) if bp else (None, None)

tasks = pd.read_csv("data/splits/task_selection.csv"); tasks = tasks[tasks.selected]
TS = {f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}": (r.species, r.drug) for r in tasks.itertuples()}

# ---------------- S1 known-truth simulation ----------------
fs = glob.glob(f"{OUT}/e9sim/*.csv")
if fs:
    D = pd.concat([pd.read_csv(f) for f in fs]); D = D[D.get("skipped").isna()] if "skipped" in D else D
    trt = [c[4:] for c in D.columns if c.startswith("est_")]
    for t in trt: D[f"err_{t}"] = D[f"est_{t}"] - D.true_shift
    F = D.groupby(["task", "species", "family"]).agg(true_shift=("true_shift", "first"), rc=("share_carriers_right_censored", "mean"),
                                                     n_carriers=("n_carriers", "first"), **{f"err_{t}": (f"err_{t}", "mean") for t in trt},
                                                     **{f"abs_{t}": (f"err_{t}", lambda x: float(np.abs(x).mean())) for t in trt}).reset_index()
    F["n_finite_upper"] = F.n_carriers * (1 - F.rc)
    F.to_csv(f"{OUT}/e9sim_family_level.csv", index=False)
    out = dict(n_families=int(len(F)), n_tasks=int(F.task.nunique()), n_reps=int(D.rep.nunique()))
    buckets = [("all", F.rc >= 0), ("rc<0.25", F.rc < 0.25), ("0.25<=rc<0.5", (F.rc >= 0.25) & (F.rc < 0.5)), ("rc>=0.5", F.rc >= 0.5)]
    for lab, m in buckets:
        G = F[m]; o = dict(n_families=int(len(G)))
        for t in trt:
            g = G.dropna(subset=[f"err_{t}"])
            o[t] = dict(mean_signed_error=float(g[f"err_{t}"].mean()), median_signed_error=float(g[f"err_{t}"].median()), mae=float(g[f"abs_{t}"].mean()))
        g = G.dropna(subset=["err_collapse", "err_interval"])
        o["collapse_minus_interval_signed"] = compare((g.err_collapse - g.err_interval).values, g.species.values, "mae")
        o["abs_interval_minus_abs_collapse"] = compare((g.abs_interval - g.abs_collapse).values, g.species.values, "mae")
        if "interval_ridge" in trt:
            o["abs_ridge_minus_abs_interval"] = compare((g.abs_interval_ridge - g.abs_interval).values, g.species.values, "mae")
        out[lab] = o
    g = F[F.n_finite_upper < 10]
    out["few_finite_upper(<10)"] = dict(n_families=int(len(g)), abs_ridge_minus_abs_interval=compare((g.abs_interval_ridge - g.abs_interval).values, g.species.values, "mae") if len(g) >= 3 else None)
    out["H1_collapse_more_negative_rc>=0.5"] = out["rc>=0.5"]["collapse_minus_interval_signed"].get("verdict")
    S["S1"] = out

# ---------------- S1b real-data E9: identified families, ridge, median ----------------
if os.path.exists(f"{OUT}/e9_real_ridge.csv"):
    Rr = pd.read_csv(f"{OUT}/e9_real_ridge.csv"); W3 = pd.read_csv("results/a3/e9_family_level.csv")
    P = Rr.pivot_table(index=["task", "species", "family"], columns="treatment", values="shift_ridge").reset_index()
    idf = Rr.groupby(["task", "family"]).identified.first().reset_index()
    W = W3.merge(P, on=["task", "species", "family"], suffixes=("", "_ridge")).merge(idf, on=["task", "family"])
    W["att_collapse_ridge"] = W.collapse_ridge - W.interval_ridge; W.to_csv(f"{OUT}/e9_real_family_level.csv", index=False)
    out = dict(n_families=int(len(W)), n_identified=int(W.identified.sum()), n_interval_shift_gt8=int((W.interval.abs() > 8).sum()),
               interval_max=float(W.interval.abs().max()), interval_ridge_max=float(W.interval_ridge.abs().max()))
    for lab, m in [("all", W.rc >= 0), ("rc>=0.5", W.rc >= 0.5)]:
        for sub, mm in [("all_families", m), ("identified", m & W.identified)]:
            G = W[mm]
            out[f"{lab}|{sub}"] = dict(n=int(len(G)), att_collapse=both(G.att_collapse.values, G.species.values, "mae"),
                                       att_collapse_median=float(G.att_collapse.median()),
                                       att_collapse_ridge=both(G.att_collapse_ridge.values, G.species.values, "mae"),
                                       att_collapse_ridge_median=float(G.att_collapse_ridge.median()))
    G = W[W.identified]; rho, p = spearmanr(G.rc, G.att_collapse_ridge); out["identified_spearman_rc_vs_att_ridge"] = dict(rho=float(rho), p=float(p))
    S["S1b"] = out

# ---------------- S2 E1 by limit position ----------------
fs = glob.glob("results/a3/e1/*.csv")
if fs:
    e1 = pd.concat([pd.read_csv(f) for f in fs]); e1 = e1[e1.get("skipped").isna()] if "skipped" in e1 else e1; e1 = e1[e1.frac > 0]
    ks = {t: kS(*TS[t])[1] for t in e1.task.unique()}; e1["kS"] = e1.task.map(ks)
    e1["indeterminate"] = ((e1.side.isin(["right", "both"]) & (e1.U < e1.kS)) | (e1.side.isin(["left", "both"]) & (e1.L > e1.kS)))
    W = e1.pivot_table(index=["task", "species", "side", "frac", "fold", "indeterminate"], columns="treatment", values=["bacc", "ea_exact"]).reset_index()
    W["d_bacc"] = W[("bacc", "interval")] - W[("bacc", "collapse")]; W["d_ea"] = W[("ea_exact", "interval")] - W[("ea_exact", "collapse")]
    W.columns = [a if not b else f"{a}_{b}" for a, b in W.columns]
    out = dict(share_indeterminate_folds={f"{s}{int(f * 100)}": float(g.indeterminate.mean()) for (s, f), g in W.groupby(["side", "frac"])},
               realised_frac={f"{s}{int(f * 100)}": float(g.realised_frac.mean()) for (s, f), g in e1.groupby(["side", "frac"])})
    for ind, g in W.groupby("indeterminate"):
        T = g.groupby(["task", "species"])[["d_bacc", "d_ea"]].mean().reset_index()
        out["indeterminate" if ind else "determinate"] = dict(n_fold_scenarios=int(len(g)), bacc=both(T.d_bacc.values, T.species.values, "bacc"),
                                                              ea_exact=both(T.d_ea.values, T.species.values, "ea_exact"))
        for (s, f), h in g.groupby(["side", "frac"]):
            T = h.groupby(["task", "species"])[["d_bacc"]].mean().reset_index()
            out[f"{'indeterminate' if ind else 'determinate'}|{s}{int(f * 100)}"] = dict(n_tasks=int(len(T)), mean_d_bacc=float(T.d_bacc.mean()))
    S["S2"] = out

# ---------------- S4 paired common configuration (+ S2 real-data link) ----------------
fs = glob.glob(f"{OUT}/pair/*.csv")
if fs:
    P = pd.concat([pd.read_csv(f) for f in fs])
    T = P.groupby(["task", "species", "config", "treatment"])[["bacc", "ea_interval", "ea_exact"]].mean().reset_index()
    out = {}
    d0 = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
    d0 = d0.merge(sp[["biosample", "split"]], on="biosample"); d0 = d0[d0.split == "train"]
    ind = {}
    for t, (s_, dr) in TS.items():
        bS = kS(s_, dr)[0]; x = d0[(d0.species == s_) & (d0.drug == dr)]
        ind[t] = float(np.mean([categorise(l, h, bS, bS, "CLSI") == "indeterminate" for l, h in zip(x.lo, x.hi)])) if bS and len(x) else np.nan
    for c, g in T.groupby("config"):
        W = g.pivot_table(index=["task", "species"], columns="treatment", values=["bacc", "ea_interval", "ea_exact"]).dropna()
        sp_ = W.index.get_level_values("species"); o = {}
        for m in ["bacc", "ea_interval", "ea_exact"]: o[m] = both((W[(m, "interval")] - W[(m, "collapse")]).values, sp_, m)
        dd = (W[("bacc", "interval")] - W[("bacc", "collapse")]); ii = pd.Series([ind[t] for t in W.index.get_level_values("task")], index=dd.index)
        rho, p = spearmanr(ii, dd, nan_policy="omit"); o["spearman_indeterminate_share_vs_d_bacc"] = dict(rho=float(rho), p=float(p))
        out[c] = o
    out["median_task_indeterminate_share_train"] = float(np.nanmedian(list(ind.values())))
    pd.Series(ind, name="indeterminate_share").to_csv(f"{OUT}/task_indeterminate_share.csv")
    S["S4"] = out

# ---------------- S3 submitter-composition control ----------------
fs = glob.glob(f"{OUT}/e2s/*.csv")
if fs:
    A = pd.concat([pd.read_csv(f) for f in fs]); B = pd.read_csv("results/a3/e2_task_level.csv")
    T = pd.concat([A.groupby(["task", "species", "treatment"])[["bacc", "ea_interval"]].mean().reset_index(), B[["task", "species", "treatment", "bacc", "ea_interval"]]])
    W = T.pivot_table(index=["task", "species"], columns="treatment", values=["bacc", "ea_interval"]).dropna()
    sp_ = W.index.get_level_values("species"); out = {}
    for m in ["bacc", "ea_interval"]:
        a, x, z, zs = W[(m, "all")], W[(m, "exact_only")], W[(m, "size_matched")], W[(m, "size_submitter_matched")]
        o = dict(total=both((a - x).values, sp_, m), size=both((a - z).values, sp_, m), submitter_composition=both((z - zs).values, sp_, m),
                 within_submitter_selection=both((zs - x).values, sp_, m))
        if (m, "size_submitter_class_matched") in W:
            zc = W[(m, "size_submitter_class_matched")]; o["within_submitter_after_class_match"] = both((zc - x).values, sp_, m)
        tot = (a - x).mean(); o["shares"] = dict(size=float((a - z).mean() / tot), submitter_composition=float((z - zs).mean() / tot), within_submitter=float((zs - x).mean() / tot))
        out[m] = o
    out["n_tasks"] = int(len(W)); S["S3"] = out

# ---------------- S5 species-level sensitivity for headline contrasts ----------------
R = pd.read_csv("results/a3/rescore_task_level.csv")
def tdiff(evset, a, b, metric="bacc_t05", subset="all", ed="CLSI 2026"):
    x = R[(R.eval_set == evset) & (R.subset == subset) & (R.edition == ed)].pivot_table(index=["task", "species"], columns="method", values=metric).dropna(subset=[a, b])
    return (x[a] - x[b]).values, x.index.get_level_values("species")
hl = {}
for ev in ["locked_test", "external_temporal"]:
    for b in ["abl_aft_drop_censored", "abl_aft_exactified", "amrfinder_rule", "binary_clsi2026" if "binary_clsi2026" in R.method.unique() else "binary_harmonised"]:
        d, s_ = tdiff(ev, "aft_xgb", b); hl[f"{ev}|aft_xgb-{b}|bacc"] = both(d, s_, "bacc")
    d, s_ = tdiff(ev, "aft_xgb", "majority", "ea_exact"); hl[f"{ev}|aft_xgb-majority|ea_exact"] = both(d, s_, "ea_exact")
S3a = json.load(open("results/a3/statistics_a3.json"))
e2t = pd.read_csv("results/a3/e2_task_level.csv").pivot_table(index=["task", "species"], columns="treatment", values="bacc").dropna(subset=["all", "exact_only", "size_matched"])
hl["E2|all-exact_only"] = both((e2t["all"] - e2t.exact_only).values, e2t.index.get_level_values("species"), "bacc")
hl["E2|all-size_matched"] = both((e2t["all"] - e2t.size_matched).values, e2t.index.get_level_values("species"), "bacc")
W9 = pd.read_csv("results/a3/e9_family_level.csv"); hl["E9|att_collapse"] = both(W9.att_collapse.values, W9.species.values, "mae")
S["S5"] = hl

# ---------------- S6 rule-coding sensitivity (TRAIN) ----------------
if os.path.exists(f"{OUT}/rule_sens_train.csv"):
    RS = pd.read_csv(f"{OUT}/rule_sens_train.csv"); e2 = pd.read_csv("results/a3/e2_task_level.csv"); e2 = e2[e2.treatment == "all"][["task", "bacc"]].rename(columns={"bacc": "aft_cv"})
    J = RS.merge(e2, on="task"); out = dict(n_tasks=int(len(J)), rule_mean={v: float(J[v].mean()) for v in ["v2", "v1_with_intrinsic", "no_point"]})
    for v in ["v2", "v1_with_intrinsic", "no_point"]: out[f"aft_cv-rule_{v}"] = both((J.aft_cv - J[v]).values, J.species.values, "bacc")
    out["n_tasks_coding_changes_gt0.05"] = dict(v1_with_intrinsic=int(((J.v2 - J.v1_with_intrinsic).abs() > 0.05).sum()), no_point=int(((J.v2 - J.no_point).abs() > 0.05).sum()))
    S["S6"] = out

# ---------------- S7 re-scoring subsets + all E4 contrasts ----------------
if os.path.exists(f"{OUT}/rescore_task_level.csv"):
    Q = pd.read_csv(f"{OUT}/rescore_task_level.csv"); out = dict(subset_sizes=json.load(open(f"{OUT}/rescore_subsets.json")))
    pairs = [("aft_xgb", "abl_aft_drop_censored"), ("aft_xgb", "abl_aft_exactified"), ("aft_xgb", "amrfinder_rule"), ("aft_xgb", "binary_harmonised"),
             ("binary_harmonised", "amrfinder_rule"), ("aft_hier", "amrfinder_rule"), ("binary_harmonised_hier", "amrfinder_rule")]
    for (ev, sub), g in Q.groupby(["eval_set", "subset"]):
        for thr in ["t05", "tprev"]:
            W = g.pivot_table(index=["task", "species"], columns="method", values=f"bacc_{thr}")
            for a, b in pairs:
                if a in W and b in W:
                    x = W[[a, b]].dropna()
                    if len(x) >= 3: out[f"{ev}|{sub}|{thr}|{a}-{b}"] = both((x[a] - x[b]).values, x.index.get_level_values("species"), "bacc")
    R4 = R[(R.subset == "all") & (R.edition == "CLSI 2026")]
    for ev, g in R4.groupby("eval_set"):
        W = g.pivot_table(index=["task", "species"], columns="method", values="bacc_tprev")
        for b in [m for m in W.columns if m not in ("aft_xgb", "majority")]:
            x = W[["aft_xgb", b]].dropna()
            if len(x) >= 3: out[f"E4all|{ev}|tprev|aft_xgb-{b}"] = both((x.aft_xgb - x[b]).values, x.index.get_level_values("species"), "bacc")
    S["S7"] = out

json.dump(S, open(f"{OUT}/statistics_a4.json", "w"), indent=1, default=float); print("wrote", f"{OUT}/statistics_a4.json", list(S))
