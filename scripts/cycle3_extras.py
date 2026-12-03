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
# ---- splits: submitter concentration of the test sets and collection timing of the external set (R33-3, R33-4) ----
dd = pd.read_parquet("data/frozen/mic_long_v2.parquet", columns=["biosample", "species", "submitter", "sub_year"]).drop_duplicates("biosample")
iso = dd.merge(pd.read_csv("data/splits/isolate_splits.csv")[["biosample", "split"]], on="biosample")
conc = []
for (s_, sl), g in iso.groupby(["species", "split"]):
    vc = g.submitter.value_counts(normalize=True); conc.append(dict(species=s_, split=sl, top_share=float(vc.iloc[0]), eff_n=float(1 / (vc ** 2).sum())))
conc = pd.DataFrame(conc); lt = conc[conc.split == "locked_test"]; ex = conc[conc.split == "external_temporal"]
g_ = pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc", "collection_date"]).drop_duplicates("biosample_acc")
iso = iso.merge(g_, left_on="biosample", right_on="biosample_acc", how="left")
iso["cyear"] = pd.to_numeric(iso.collection_date.astype(str).str[:4], errors="coerce")
tr90 = iso[iso.split == "train"].groupby("species").cyear.quantile(0.9)
e_ = iso[iso.split == "external_temporal"]
OUT["splits"] = dict(locked_top_share_median=float(lt.top_share.median()), locked_top_share_min=float(lt.top_share.min()), locked_top_share_max=float(lt.top_share.max()),
                     locked_eff_n_median=float(lt.eff_n.median()), locked_n_species_top_ge_80=int((lt.top_share >= 0.8).sum()), n_species=int(len(lt)),
                     external_eff_n_median=float(ex.eff_n.median()),
                     ext_cyear_median=float(e_.cyear.median()), locked_cyear_median=float(iso[iso.split == "locked_test"].cyear.median()),
                     train_cyear_median=float(iso[iso.split == "train"].cyear.median()),
                     ext_share_within_train_p90=float((e_.cyear <= e_.species.map(tr90))[e_.cyear.notna()].mean()),
                     ext_share_collected_ge_2025=float((e_.cyear >= 2025)[e_.cyear.notna()].mean()),
                     ext_lag_median=float((e_.sub_year - e_.cyear).median()), ext_cyear_missing=float(e_.cyear.isna().mean()))
# ---- independent subset per test set (R35-19, R37-15) ----
from a4_rescore import subsets as _subsets
_d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); _sp = pd.read_csv("data/splits/isolate_splits.csv")
_ind = _subsets(_d, _sp)["independent"]; _spl = _sp.set_index("biosample").split
OUT["independent_by_set"] = {k: int(sum(_spl.get(b) == k for b in _ind)) for k in ("locked_test", "external_temporal")}
OUT["independent_by_set"]["total"] = len(_ind)
json.dump(OUT, open("results/cycle3_extras.json", "w"), indent=1, default=float)


def short(o):
    return {k: (round(o[k], 3) if isinstance(o.get(k), float) else o.get(k)) for k in ("mean", "ci95", "n_tasks", "n_species", "text_verdict")} | \
           {"sp_p": o.get("species_level", {}).get("signflip_p")}


print(json.dumps(s2["indeterminate"]), json.dumps(s2["determinate"]))
print("strata", short(s2["strata_difference"]))
for k, v in tp.items(): print("tprev", k, short(v), v["n_species_below"])
for k, v in sa.items(): print("salm", k, short(v))
print(OUT["dbver"]); print(OUT["salm_excluded_present"])

# ---- Supplementary Tables S10 (unified inference) and S11 (AMRFinderPlus database version by split) ----
NAMES = {"aft_xgb": "AFT", "reg_exact_xgb": "censored-as-exact regression", "abl_aft_exactified": "AFT on collapsed values",
         "abl_aft_drop_censored": "AFT without censored records", "linear_interval": "linear interval regression", "multiclass_xgb": "multiclass MIC model",
         "binary_deposited": "classifier on deposited labels", "binary_harmonised": "CLSI 2026 classifier", "amrfinder_rule": "AMRFinderPlus rule",
         "majority": "constant (training mode)", "aft_hier": "hierarchical AFT", "binary_harmonised_hier": "hierarchical CLSI 2026 classifier"}
U = pd.DataFrame(rows)
U["Contrast"] = U.contrast.map(lambda c: " minus ".join(NAMES.get(x.strip(), x.strip()) for x in c.split(" - ")))
U["Test set"] = U.eval_set.map({"locked_test": "locked", "external_temporal": "external"})
U["Metric"] = U.metric.map({"bacc": "bAcc", "vme_std": "VME", "ea_interval": "interval EA", "ea_exact": "exact EA"}) + ", " + U.edition_or_threshold.str.replace("CLSI 2026 ", "").str.replace("EA", "").str.strip("(), ")
U["Metric"] = U.Metric.str.rstrip(", ")
S10 = U[["Test set", "Metric", "Contrast", "n_tasks", "n_species", "mean", "ci95_lo", "ci95_hi", "signflip_p", "signflip_floor", "verdict"]].rename(columns={
    "n_tasks": "Tasks", "n_species": "Species", "mean": "Mean difference", "ci95_lo": "Species-cluster 95% CI, lower", "ci95_hi": "Species-cluster 95% CI, upper",
    "signflip_p": "Species-level sign-flip p", "signflip_floor": "Smallest attainable p", "verdict": "Verdict"})
S10.to_csv("tables/TableS10_unified_inference.csv", index=False)
fmt = lambda v: f"{v:+.3f}" if isinstance(v, float) else str(v)
with open("tables/TableS10_unified_inference.md", "w") as fh:
    fh.write("| " + " | ".join(S10.columns) + " |\n|" + "---|" * len(S10.columns) + "\n")
    for r_ in S10.itertuples(index=False):
        v = list(r_); v[8] = f"{v[8]:.3f}"; v[9] = f"{v[9]:.3f}"
        fh.write("| " + " | ".join(fmt(x) if i not in (8, 9) else x for i, x in enumerate(v)) + " |\n")
S11 = pd.read_csv("results/cycle3_dbversion_by_split.csv").rename(columns={"species": "Species", "split": "Split", "modal_share": "Share of isolates with the modal version",
                                                                          "modal_version": "Modal reference-gene database version (year-month)", "n_versions": "Versions present"})
S11["Split"] = S11.Split.map({"train": "training", "locked_test": "locked test", "external_temporal": "external"})
S11.to_csv("tables/TableS11_amrfinder_db_by_split.csv", index=False)
with open("tables/TableS11_amrfinder_db_by_split.md", "w") as fh:
    fh.write("| " + " | ".join(S11.columns) + " |\n|" + "---|" * len(S11.columns) + "\n")
    for r_ in S11.itertuples(index=False): fh.write(f"| {r_[0]} | {r_[1]} | {r_[2]:.2f} | {r_[3]} | {r_[4]} |\n")
