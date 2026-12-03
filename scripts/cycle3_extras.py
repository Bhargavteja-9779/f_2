#!/usr/bin/env python3
"""Review cycle 3 (R30-R37) descriptive and sensitivity extras. No new test-set access: every input is an existing stored result
(task-level tables computed by registered or amendment analyses) or TRAIN-only E1 folds.
  s2: collapse/interval bAcc in E1 folds whose synthetic limit leaves the S breakpoint inside a censored interval (R32-1),
      and the within-task difference between strata (indeterminate minus determinate gain).
  tprev: AFT vs rule and vs hierarchical learners at the training-prevalence threshold (R36-5), A4/S5 inference.
  e1h1: registered E1-H1 dose-response (R35-3), copied from statistics_a3.json.
  salm: discard penalty (aft_xgb - abl_aft_drop_censored, CLSI 2026 bAcc) excluding Salmonella gentamicin/cefoxitin (R36-9).
  dbver: AMRFinderPlus database version share by species and split (R33-5).
Inference: species-cluster bootstrap (10,000, seed 20261203) plus species-level sign-flip (A4/S5 helpers).
Output: results/cycle3_extras.json, results/cycle3_dbversion_by_split.csv."""
import glob, json, sys
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd

src = open("scripts/a4_statistics.py").read().split("tasks = pd.read_csv")[0]
ns = {"__name__": "a4_funcs"}; exec(compile(src, "a4_statistics_funcs", "exec"), ns)
ns["compare"].__globals__["SEED"] = 20261203
both, kS = ns["both"], None
from bpdrift.breakpoints import lookup
import math
OUT = {}
tasks = pd.read_csv("data/splits/task_selection.csv"); tasks = tasks[tasks.selected]
TS = {f"{r.species.replace(' ', '_')}__{r.drug.replace(' ', '_')}": (r.species, r.drug) for r in tasks.itertuples()}


def ks(t):
    bp = lookup(*TS[t], "CLSI 2026"); return round(math.log2(bp["S"])) if bp else np.nan


# ---- s2 ----
e1 = pd.concat([pd.read_csv(f) for f in glob.glob("results/a3/e1/*.csv")])
e1 = e1[e1.skipped.isna()] if "skipped" in e1 else e1; e1 = e1[e1.frac > 0].copy()
e1["kS"] = e1.task.map({t: ks(t) for t in e1.task.unique()})
e1["indeterminate"] = ((e1.side.isin(["right", "both"]) & (e1.U < e1.kS)) | (e1.side.isin(["left", "both"]) & (e1.L > e1.kS)))
W = e1.pivot_table(index=["task", "species", "side", "frac", "fold", "indeterminate"], columns="treatment", values="bacc").reset_index()
W["d"] = W["interval"] - W["collapse"]
s2 = {}
for ind, g in W.groupby("indeterminate"):
    lab = "indeterminate" if ind else "determinate"
    s2[lab] = dict(n_folds=int(len(g)), n_tasks=int(g.task.nunique()), collapse_median=float(g.collapse.median()),
                   interval_median=float(g.interval.median()), collapse_share_le052=float((g.collapse <= 0.52).mean()),
                   interval_share_le052=float((g.interval <= 0.52).mean()))
P = W.groupby(["task", "species", "indeterminate"])["d"].mean().unstack("indeterminate").dropna()
P.columns = ["det", "ind"] if list(P.columns) == [False, True] else P.columns
r = both((P["ind"] - P["det"]).values, P.reset_index().species.values, "bacc"); r["n_tasks"] = int(len(P))
s2["strata_difference"] = r
OUT["s2"] = s2

# ---- tprev ----
R = pd.read_csv("results/a3/rescore_task_level.csv")
R = R[(R.subset == "all") & (R.edition == "CLSI 2026")]
tp = {}
for ev in ("locked_test", "external_temporal"):
    X = R[R.eval_set == ev].pivot_table(index=["task", "species"], columns="method", values="bacc_tprev").reset_index()
    for c in ("amrfinder_rule", "binary_harmonised", "binary_harmonised_hier", "logistic_hier", "aft_hier"):
        if c in X and "aft_xgb" in X:
            x = X[["species", "aft_xgb", c]].dropna()
            tp[f"{ev}|{c}"] = both((x.aft_xgb - x[c]).values, x.species.values, "bacc")
            tp[f"{ev}|{c}"]["n_species_below"] = int(((x.aft_xgb - x[c]).groupby(x.species).mean() < 0).sum())
OUT["tprev"] = tp

# ---- e1h1 ----
A3 = json.load(open("results/a3/statistics_a3.json"))
OUT["e1h1"] = A3["E1"]["dose_response"]

# ---- salm ----
T = pd.read_csv("results/task_level_v2.csv")
T = T[(T.taskset == "main") & (T.edition == "CLSI 2026")]
excl = {"Salmonella_enterica__gentamicin", "Salmonella_enterica__cefoxitin"}
sa = {}
for ev in ("locked_test", "external_temporal"):
    X = T[T.eval_set == ev].pivot_table(index=["task", "species"], columns="method", values="bacc").reset_index()
    x = X[["task", "species", "aft_xgb", "abl_aft_drop_censored"]].dropna()
    for lab, y in (("all", x), ("excl_salm_gen_fox", x[~x.task.isin(excl)])):
        sa[f"{ev}|{lab}"] = both((y.aft_xgb - y.abl_aft_drop_censored).values, y.species.values, "bacc")
OUT["salm"] = sa
OUT["salm_excluded_present"] = sorted(excl & set(T.task))

# ---- dbver ----
d = pd.read_parquet("data/frozen/mic_long_v2.parquet", columns=["biosample", "species", "refgene_db_version"]).drop_duplicates("biosample")
sp = pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "split"]]
d = d.merge(sp, on="biosample")
d["db"] = d.refgene_db_version.fillna("missing").astype(str).str[:7]
tab = d.groupby(["species", "split"]).db.agg(lambda s: s.value_counts(normalize=True).iloc[0]).rename("modal_share").to_frame()
tab["modal_version"] = d.groupby(["species", "split"]).db.agg(lambda s: s.value_counts().index[0])
tab["n_versions"] = d.groupby(["species", "split"]).db.nunique()
tab.reset_index().to_csv("results/cycle3_dbversion_by_split.csv", index=False)
OUT["dbver"] = dict(n_versions_total=int(d.db.nunique()),
                    min_modal_share=float(tab.modal_share.min()), max_modal_share=float(tab.modal_share.max()),
                    n_species_split_modal_differs_from_train=int(sum(tab.loc[(s, x), "modal_version"] != tab.loc[(s, "train"), "modal_version"]
                                                                   for s, x in tab.index if x != "train" and (s, "train") in tab.index)),
                    n_species_split=int(sum(1 for s, x in tab.index if x != "train")))
# ---- uni: one reporting rule (A4/S5) applied to every headline contrast (Supplementary Table S10) ----
rows = []; uni = {}
TT = pd.read_csv("results/task_level_v2.csv"); TT = TT[TT.taskset == "main"]
def add(ev, metric, ed, a_, b_, X, lab=None):
    if a_ not in X or b_ not in X: return
    x = X[["species", a_, b_]].dropna()
    if len(x) < 5: return
    r = both((x[a_] - x[b_]).values, x.species.values, metric); sl = r["species_level"]
    key = f"{ev}|{metric}|{ed}|{a_}-{b_}"; uni[key] = r
    rows.append(dict(eval_set=ev, metric=metric, edition_or_threshold=ed, contrast=f"{a_} - {b_}", n_tasks=r["n_tasks"], n_species=r["n_species"],
                     mean=r["mean"], ci95_lo=r["ci95"][0], ci95_hi=r["ci95"][1], species_t_lo=sl.get("t_ci95", [np.nan] * 2)[0],
                     species_t_hi=sl.get("t_ci95", [np.nan] * 2)[1], signflip_p=sl.get("signflip_p"),
                     signflip_floor=2.0 / 2 ** sl.get("n_species", 1), verdict=r["text_verdict"]))
for ev in ("locked_test", "external_temporal"):
    X = TT[(TT.eval_set == ev) & (TT.edition == "CLSI 2026")].pivot_table(index=["task", "species"], columns="method", values="bacc").reset_index()
    for c in ("reg_exact_xgb", "abl_aft_exactified", "abl_aft_drop_censored", "linear_interval", "multiclass_xgb", "binary_deposited", "binary_harmonised", "amrfinder_rule", "majority"):
        add(ev, "bacc", "CLSI 2026 (t=0.5)", "aft_xgb", c, X)
    add(ev, "bacc", "CLSI 2026 (t=0.5)", "binary_harmonised", "amrfinder_rule", X)
    add(ev, "bacc", "CLSI 2026 (t=0.5)", "aft_hier", "aft_xgb", X)
    V_ = TT[(TT.eval_set == ev) & (TT.edition == "CLSI 2026")].pivot_table(index=["task", "species"], columns="method", values="vme_std").reset_index()
    add(ev, "vme_std", "CLSI 2026 (t=0.5)", "aft_xgb", "amrfinder_rule", V_)
    for m in ("ea_interval", "ea_exact"):
        X = TT[(TT.eval_set == ev) & (TT.edition == "EA")].pivot_table(index=["task", "species"], columns="method", values=m).reset_index()
        for c in ("reg_exact_xgb", "abl_aft_exactified", "majority"): add(ev, m, "EA", "aft_xgb", c, X)
    X = R[R.eval_set == ev].pivot_table(index=["task", "species"], columns="method", values="bacc_tprev").reset_index()
    for a_, b_ in (("aft_xgb", "amrfinder_rule"), ("binary_harmonised_hier", "amrfinder_rule"), ("binary_harmonised", "amrfinder_rule"), ("aft_xgb", "binary_harmonised")):
        add(ev, "bacc", "CLSI 2026 (t=training prevalence)", a_, b_, X)
pd.DataFrame(rows).to_csv("results/cycle3_unified_inference.csv", index=False)
OUT["uni"] = uni
json.dump(OUT, open("results/cycle3_extras.json", "w"), indent=1, default=float)


def short(o):
    return {k: (round(o[k], 3) if isinstance(o.get(k), float) else o.get(k)) for k in ("mean", "ci95", "n_tasks", "n_species", "text_verdict")} | \
           {"sp_p": o.get("species_level", {}).get("signflip_p")}


print(json.dumps(s2["indeterminate"]), json.dumps(s2["determinate"]))
print("strata", short(s2["strata_difference"]))
for k, v in tp.items(): print("tprev", k, short(v), v["n_species_below"])
for k, v in sa.items(): print("salm", k, short(v))
print(OUT["dbver"]); print(OUT["salm_excluded_present"])
