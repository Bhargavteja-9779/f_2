#!/usr/bin/env python3
"""Amendment A7 statistics (W0 inference; V1, V2, V3, W1, W2, W3, W4 summaries). Output: results/a7/statistics_a7.json
W0: clusters = genera (C. coli + C. jejuni merged). Effect = mean of genus means of task-level differences (median over tasks
also given). Primary: t-interval over genus means (df = k-1) and t-test p, Holm over family F (F1-F8). Sensitivity: exact
sign-flip p over genera (with its attainable minimum) and wild cluster bootstrap-t with Webb six-point weights (9,999 draws)."""
import os, sys, glob, json, math, itertools
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import t as tdist, spearmanr
from bpdrift import experiment as E
from bpdrift.metrics import binary_metrics, essential_agreement
from bpdrift.mic import step_interval

OUT = "results/a7"; S = {}; SEED = 20261203
GENUS = lambda s: str(s).split()[0]
WEBB = np.array([-math.sqrt(1.5), -1, -math.sqrt(0.5), math.sqrt(0.5), 1, math.sqrt(1.5)])


def genus_level(diff, species, B=9999):
    s = pd.Series(np.asarray(diff, float), index=[GENUS(x) for x in species]).dropna()
    if s.empty: return dict(n_tasks=0)
    g = s.groupby(level=0).mean(); k = len(g); out = dict(n_tasks=int(len(s)), n_genera=k, median_over_tasks=float(s.median()),
                                                          mean_over_tasks=float(s.mean()), genus_means={a: float(b) for a, b in g.items()})
    mean = float(g.mean()); out["mean_of_genus_means"] = mean
    if k < 2: return out
    se = float(g.std(ddof=1) / math.sqrt(k)); q = tdist.ppf(0.975, k - 1)
    tstat = mean / se if se > 0 else np.inf
    out.update(t_ci95=[mean - q * se, mean + q * se], t_p=float(2 * tdist.sf(abs(tstat), k - 1)))
    flips = [abs(np.mean(g.values * np.array(sg))) for sg in itertools.product([1, -1], repeat=k)]
    out["signflip_p"] = float(np.mean([f >= abs(mean) - 1e-15 for f in flips])); out["signflip_min_attainable_p"] = 2 / 2 ** k
    rng = np.random.default_rng(SEED); u = g.values - mean; ts = []          # null-imposed wild cluster bootstrap-t
    for _ in range(B):
        w = rng.choice(WEBB, k); gs = w * u; m = gs.mean(); sd = gs.std(ddof=1) / math.sqrt(k)
        ts.append(m / sd if sd > 0 else 0.0)
    out["wcb_p"] = float(np.mean(np.abs(ts) >= abs(tstat))); return out


def holm(ps):
    keys = [k for k, p in ps.items() if p is not None and not np.isnan(p)]; order = sorted(keys, key=lambda k: ps[k]); m = len(order); adj = {}; run = 0
    for i, k in enumerate(order):
        run = max(run, min(1.0, (m - i) * ps[k])); adj[k] = run
    return adj


def task_diff(df, a, b, col):
    x = df.pivot_table(index=["task", "species"], columns="method", values=col)
    if a not in x or b not in x: return pd.Series(dtype=float)
    return (x[a] - x[b]).dropna()


F = {}
# ---------- V1 re-scoring (corrected vs pre-A7 truth) ----------
R = pd.read_csv(f"{OUT}/rescore_task_level.csv")
v1 = {}
for ev in ["locked_test", "external_temporal"]:
    for sb in ["all", "independent", "bmd_only"]:
        X = R[(R.eval_set == ev) & (R.subset == sb)]
        for nm, (a, b) in dict(discard=("aft_xgb", "abl_aft_drop_censored"), aft_rule=("aft_xgb", "amrfinder_rule"),
                               aft_binary=("aft_xgb", "binary_harmonised"), hier_rule=("binary_harmonised_hier", "amrfinder_rule")).items():
            for tag in ["v2", "v7"]:
                for thr in ["t05", "tprev"]:
                    d = task_diff(X, a, b, f"bacc_{thr}_{tag}")
                    if len(d): v1[f"{ev}|{sb}|{nm}|{thr}|{tag}"] = genus_level(d.values, d.index.get_level_values(1))
        for tag in ["v2", "v7"]:
            for nm, (a, b) in dict(interval_minus_collapse_exactEA=("aft_xgb", "abl_aft_exactified"), aft_minus_constant_exactEA=("aft_xgb", "majority"),
                                   interval_minus_collapse_intervalEA=("aft_xgb", "abl_aft_exactified")).items():
                col = ("ea_exact_" if "exactEA" in nm else "ea_interval_") + tag
                d = task_diff(X, a, b, col)
                if len(d): v1[f"{ev}|{sb}|{nm}|{tag}"] = genus_level(d.values, d.index.get_level_values(1))
S["V1"] = v1; S["V1_subsets"] = json.load(open(f"{OUT}/rescore_subsets.json"))
# truth-change counts per split
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
ts = pd.read_csv("data/splits/task_selection.csv").query("selected"); cnt = []
for r in ts.itertuples():
    x = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp[["biosample", "split"]], on="biosample")
    os.environ["BPDRIFT_TRUTH"] = "v2"; E.TRUTH_VERSION = "v2"; y2, _ = E.truth_ns(x, r.species, r.drug, "CLSI 2026")
    E.TRUTH_VERSION = "v7"; y7, _ = E.truth_ns(x, r.species, r.drug, "CLSI 2026")
    for spl in ["train", "locked_test", "external_temporal"]:
        m = (x.split == spl).values
        cnt.append(dict(task=f"{r.species}|{r.drug}", split=spl, gained_ns=int((np.isnan(y2) & (y7 == 1) & m).sum()),
                        qc_excluded=int((~np.isnan(y2) & np.isnan(y7) & m).sum()), indeterminate_v2=int((np.isnan(y2) & m).sum()), indeterminate_v7=int((np.isnan(y7) & m).sum())))
C = pd.DataFrame(cnt); C.to_csv(f"{OUT}/truth_change_counts.csv", index=False)
S["V1_counts"] = C.groupby("split")[["gained_ns", "qc_excluded", "indeterminate_v2", "indeterminate_v7"]].sum().to_dict()
key = lambda ev, nm, thr="t05": v1.get(f"{ev}|all|{nm}|{thr}|v7", {})
F["F1_discard_locked"] = key("locked_test", "discard"); F["F2_discard_external"] = key("external_temporal", "discard")
F["F3_aft_minus_rule_locked"] = key("locked_test", "aft_rule")
F["F6_interval_minus_collapse_exactEA_locked"] = v1.get("locked_test|all|interval_minus_collapse_exactEA|v7", {})
F["F8_aft_minus_constant_exactEA_external"] = v1.get("external_temporal|all|aft_minus_constant_exactEA|v7", {})

# ---------- V2 binary classifiers refitted with corrected labels ----------
from access_log import log_access
log_access("all_main_tasks", "binary_harmonised+binary_harmonised_hier+aft_xgb+amrfinder_rule", "A7 statistics V2 re-scoring (stored predictions, no refit)")
v2 = {}
def score_preds(task, method, root):
    fs = sorted(glob.glob(f"{root}/{task}__{method}/*/seed_*/predictions.parquet"))
    if not fs: return None
    P = pd.concat([pd.read_parquet(f) for f in fs]).groupby(["biosample", "set"], sort=False).agg(lo=("lo", "first"), hi=("hi", "first"), p=("p_ns_CLSI_2026", "mean")).reset_index()
    return P
rows = []
meas = d.set_index(["biosample", "drug"]).measurement
for r in ts.itertuples():
    task = f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}"
    for m, root in [("binary_harmonised", "results/runs_a7"), ("binary_harmonised_hier", "results/runs_a7"), ("aft_xgb", "results/runs_v2"), ("amrfinder_rule", "results/runs_v2")]:
        P = score_preds(task, m, root)
        if P is None: continue
        for ev in ["locked_test", "external_temporal"]:
            Pe = P[P.set == ev].reset_index(drop=True)
            if Pe.empty: continue
            Pe["measurement"] = [meas.get((b, r.drug)) for b in Pe.biosample]; y, _ = E.truth_ns(Pe, r.species, r.drug, "CLSI 2026"); k = ~np.isnan(y)
            if k.sum() >= 10 and len(np.unique(y[k])) == 2:
                rows.append(dict(task=task, species=r.species, method=m, eval_set=ev, bacc=binary_metrics(y[k], Pe.p.values[k])["bacc"]))
V = pd.DataFrame(rows)
if len(V) and (V.method == "binary_harmonised").any():
    V.to_csv(f"{OUT}/v2_task_level.csv", index=False)
    for ev in ["locked_test", "external_temporal"]:
        X = V[V.eval_set == ev]
        for nm, (a, b) in dict(aft_minus_binary=("aft_xgb", "binary_harmonised"), hier_minus_rule=("binary_harmonised_hier", "amrfinder_rule"),
                               binary_minus_rule=("binary_harmonised", "amrfinder_rule")).items():
            dd = task_diff(X, a, b, "bacc")
            if len(dd): v2[f"{ev}|{nm}"] = genus_level(dd.values, dd.index.get_level_values(1))
    v2["n_tasks_binary_refit"] = int(V[V.method == "binary_harmonised"].task.nunique())
    F["F4_aft_minus_binary_locked"] = v2.get("locked_test|aft_minus_binary", {})
S["V2"] = v2
if os.path.exists(f"{OUT}/labboot.json"): S["V3_labboot"] = json.load(open(f"{OUT}/labboot.json"))

# ---------- W2 symmetric / nested tuning ----------
for part in ["sym", "nested"]:
    fs = glob.glob(f"{OUT}/{part}/*.csv")
    if not fs: continue
    W = pd.concat([pd.read_csv(f) for f in fs]); o = dict(n_tasks=int(W.task.nunique()))
    T = W.groupby(["task", "species", "arm"])[["bacc", "ea_interval", "ea_exact"]].mean().reset_index()
    for nm, (a, b) in dict(all_minus_exact_only=("interval", "exact_only"), interval_minus_collapse=("interval", "collapse")).items():
        for col in ["bacc", "ea_interval", "ea_exact"]:
            x = T.pivot_table(index=["task", "species"], columns="arm", values=col)
            if a in x and b in x:
                dd = (x[a] - x[b]).dropna(); o[f"{nm}|{col}"] = genus_level(dd.values, dd.index.get_level_values(1))
    S[f"W2_{part}"] = o
    if part == "sym": F["F5_interval_minus_collapse_bacc_trainCV"] = o.get("interval_minus_collapse|bacc", {})

# ---------- W1 discard-penalty direction (train CV folds, corrected truth) ----------
if "W2_sym" in S:
    from a3_traincv import load_task
    W = pd.concat([pd.read_csv(f) for f in glob.glob(f"{OUT}/sym/*.csv")]); rows = []
    for (task, species, drug), g in W.groupby(["task", "species", "drug"]):
        tr = load_task(species, drug); y, _ = E.truth_ns(tr, species, drug, "CLSI 2026")
        for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
            A = tr.iloc[a]; yA = y[a]; ex = (A.lo.values == A.hi.values); ya, ye = yA[~np.isnan(yA)], yA[ex & ~np.isnan(yA)]
            gg = g[g.fold == fold].set_index("arm")
            if "exact_only" not in gg.index or "interval" not in gg.index: continue
            ns_all = float(ya.mean()) if len(ya) else np.nan; ns_ex = float(ye.mean()) if len(ye) else np.nan
            minority = min(ns_ex, 1 - ns_ex) if len(ye) else np.nan
            rows.append(dict(task=task, species=species, fold=fold, penalty=gg.loc["interval", "bacc"] - gg.loc["exact_only", "bacc"],
                             ns_all=ns_all, ns_exact=ns_ex, d_ns=ns_ex - ns_all, minority_exact=minority))
    Q = pd.DataFrame(rows); Q.to_csv(f"{OUT}/w1_discard_direction.csv", index=False)
    Tq = Q.groupby(["task", "species"]).mean(numeric_only=True).reset_index()
    Tq["kind"] = np.where(Tq.minority_exact < 0.05, "near_single_class", np.where(Tq.d_ns < 0, "loses_NS", "loses_S"))
    tot = Tq.penalty.clip(lower=0).sum()
    S["W1"] = dict(n_tasks=int(len(Tq)), by_kind={k: dict(n_tasks=int(len(g)), mean_penalty=float(g.penalty.mean()), share_of_total_positive_penalty=float(g.penalty.clip(lower=0).sum() / tot))
                                                for k, g in Tq.groupby("kind")},
                   spearman_penalty_vs_abs_dns=float(spearmanr(Tq.penalty, Tq.d_ns.abs(), nan_policy="omit").correlation),
                   spearman_penalty_vs_dns=float(spearmanr(Tq.penalty, Tq.d_ns, nan_policy="omit").correlation))

# ---------- W3 non-circular simulation ----------
fs = glob.glob(f"{OUT}/w3/*.csv")
if fs:
    D = pd.concat([pd.read_csv(f) for f in fs]); D = D[D.get("skipped").isna()] if "skipped" in D else D
    for t in ["interval", "collapse", "exact_only"]:
        if f"est_{t}" in D: D[f"err_{t}"] = D[f"est_{t}"] - D.est_oracle
    Fm = D.groupby(["task", "species", "family"]).agg(rc=("share_carriers_right_censored", "mean"),
                                                       **{f"err_{t}": (f"err_{t}", "mean") for t in ["interval", "collapse", "exact_only"] if f"err_{t}" in D},
                                                       **{f"abs_{t}": (f"err_{t}", lambda x: float(np.abs(x).mean())) for t in ["interval", "collapse", "exact_only"] if f"err_{t}" in D}).reset_index()
    Fm.to_csv(f"{OUT}/w3_family_level.csv", index=False); o = dict(n_tasks=int(Fm.task.nunique()), n_families=int(len(Fm)), n_reps=int(D.rep.nunique()))
    for lab, m in [("all", Fm.rc >= 0), ("rc>=0.5", Fm.rc >= 0.5)]:
        G = Fm[m].groupby(["task", "species"]).mean(numeric_only=True).reset_index(); oo = dict(n_families=int(m.sum()), n_tasks=int(len(G)))
        oo["abs_collapse_minus_abs_interval"] = genus_level((G.abs_collapse - G.abs_interval).values, G.species)
        for t in ["interval", "collapse", "exact_only"]:
            if f"err_{t}" in G: oo[f"bias_{t}"] = genus_level(G[f"err_{t}"].values, G.species); oo[f"mae_{t}_mean_over_tasks"] = float(G[f"abs_{t}"].mean())
        o[lab] = oo
    S["W3"] = o; F["F7_determinant_abs_collapse_minus_abs_interval_rc>=0.5"] = o["rc>=0.5"]["abs_collapse_minus_abs_interval"]


# ---------- descriptive disclosures (R33-6, R33-9) ----------
iso = d.drop_duplicates("biosample").merge(sp[["biosample", "split"]], on="biosample")
iso = iso[iso.biosample.isin(set(sp.biosample))]
ctry = iso.geo_loc_name.fillna("missing").str.split(":").str[0].str.strip()
S["desc"] = dict(usa_share=float((ctry == "USA").mean()), usa_share_by_split={k: float((ctry[iso.split == k] == "USA").mean()) for k in iso.split.unique()},
                 missing_country_share=float(ctry.isin(["missing", "not applicable", "not collected", "missing: not provided"]).mean()),
                 n_countries=int(ctry.nunique()), n_db_versions=int(iso.refgene_db_version.nunique()),
                 db_versions_by_split={k: int(iso[iso.split == k].refgene_db_version.nunique()) for k in iso.split.unique()},
                 modal_db_share_by_split={k: float(iso[iso.split == k].refgene_db_version.value_counts(normalize=True).iloc[0]) for k in iso.split.unique()})

# ---------- W0 family with Holm ----------
ps = {k: v.get("t_p") for k, v in F.items()}; adj = holm(ps)
for k, v in F.items():
    v["holm_p"] = adj.get(k); ci = v.get("t_ci95")
    v["text_verdict"] = ("supported" if (adj.get(k) is not None and adj[k] < 0.05 and ci and (ci[0] > 0 or ci[1] < 0)) else "not established")
S["F"] = F
json.dump(S, open(f"{OUT}/statistics_a7.json", "w"), indent=1, default=float)
for k, v in F.items(): print(k, round(v.get("mean_of_genus_means", np.nan), 4), [round(c, 4) for c in v.get("t_ci95", [])], v.get("holm_p"), v.get("text_verdict"))
