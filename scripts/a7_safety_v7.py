#!/usr/bin/env python3
"""R46-8 / R51-6 / R52-6 / R53-5: safety and secondary metrics under the corrected (amendment A7, 'v7') categorical truth.
Re-scores STORED seed-level test predictions only (results/runs_v2 for every method; results/runs_a7 for the CLSI 2026 classifiers
refitted on corrected labels, used for binary_harmonised and binary_harmonised_hier on the main tasks as in Table 8/F4). No model is
fitted or tuned. One row is written to results/test_access_log.csv per run (scripts/access_log.log_access).

Truth: E.truth_ns(rows, species, drug, "CLSI 2026") with TRUTH_VERSION = v7 (binary S vs NS; I/R-spanning censored readings = NS;
A7 QC exclusions). Under CLSI 2020 the same corrected logic applies, but CLSI 2020 is only a SOURCE edition here (stale classifier
scored under CLSI 2026). EUCAST 2026 targets cannot be re-scored: the stored prediction files hold no EUCAST 2026 probability for
the AFT/MIC models (it was computed in memory at release time), so those comparisons stay on the superseded truth (Deviation D17).

Per task x method x eval set (threshold 0.5 on the seed-averaged probability):
  bacc; VME = non-susceptible (v7) called susceptible / non-susceptible; ME = susceptible called non-susceptible / susceptible;
  VME_R = determinably resistant (whole interval >= R, QC applied) called susceptible / resistant (CLSI M52 standard numerator);
  Brier; ECE (10 bins).
Method summary (53 main tasks): pooled VME/ME/VME_R over isolates, tasks meeting VME <= 1.5% and ME <= 3%, median ECE/Brier/bAcc.
Error analysis (aft_xgb, aft_hier; locked test): error rate by distance of an exact MIC from S, share of errors within one dilution,
share of VMEs without a catalogue determinant (AMRFinderPlus class rule, bpdrift.rules.ClassRule), share of MEs with one.
Subgroups (locked test): human/clinical vs other sources; per held-out submitter (n >= 30, both classes) - as extra_analyses.part_subgroups.

Usage: python3 scripts/a7_safety_v7.py --selftest   (training rows + synthetic probabilities; opens no prediction file, logs nothing)
       python3 scripts/a7_safety_v7.py              (the single logged run)
Outputs: results/a7/safety_v7.json, results/a7/safety_v7_task_level.csv, results/a7/safety_v7_submitter.csv, results/a7/safety_v7_human.csv"""
import os, sys, glob, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E
from bpdrift.interpret import categorise
from bpdrift.metrics import binary_metrics, ece
from bpdrift.mic import step_interval
from bpdrift.rules import ClassRule

assert E.TRUTH_VERSION == "v7", "run with the corrected truth (BPDRIFT_TRUTH unset or v7)"
OUT = "results/a7"; ED = "CLSI 2026"; VME_LIM, ME_LIM = 0.015, 0.03
REFIT = {"binary_harmonised", "binary_harmonised_hier"}
SUB_METHODS = ["aft_xgb", "aft_hier", "reg_exact_xgb", "linear_interval", "linear_interval_hier", "binary_deposited", "binary_harmonised",
               "binary_harmonised_hier", "logistic_hier", "reg_exact_hier", "amrfinder_rule"]
ERR_METHODS = ["aft_xgb", "aft_hier"]
REASON = "A7 safety-metric re-scoring under corrected truth (stored predictions, no refit)"
TN = lambda s, d: f"{s.replace(' ', '_')}__{d.replace(' ', '_')}"


def human_set(d):
    u = d[["biosample", "host", "isolation_source"]].drop_duplicates("biosample")
    hum = u.host.fillna("").str.lower().str.contains("homo sapiens|human") | \
        u.isolation_source.fillna("").str.lower().str.contains("human|patient|clinical|blood|urine|sputum|wound")
    return set(u.biosample[hum])


def truths(rows, species, drug):
    """v7 binary truth, determinably-R mask (QC applied) and exact-MIC distance (dilutions) from the CLSI 2026 S breakpoint."""
    y, bp = E.truth_ns(rows, species, drug, ED)
    c3 = np.array([categorise(l, h, bp["S"], bp["R"], "CLSI") for l, h in zip(rows.lo, rows.hi)])
    isR = (c3 == "R") & ~np.isnan(y)
    st = np.array([step_interval(l, h) for l, h in zip(rows.lo, rows.hi)], float).reshape(-1, 2)
    dist = np.where(np.isfinite(st[:, 0]) & (st[:, 0] == st[:, 1]), st[:, 0] - round(np.log2(bp["S"])), np.nan)
    return y, isR, dist


def score(y, isR, p):
    k = ~np.isnan(y); yk, pk = y[k], p[k]; call = pk >= 0.5
    o = dict(n=int(k.sum()), n_ns=int((yk == 1).sum()), n_s=int((yk == 0).sum()), n_r=int(isR.sum()),
             fn=int(((yk == 1) & ~call).sum()), fp=int(((yk == 0) & call).sum()), fn_r=int((isR & (p < 0.5)).sum()))
    if o["n"] < 10 or len(np.unique(yk)) < 2: return None
    o.update(bacc=binary_metrics(yk, pk)["bacc"], vme=o["fn"] / o["n_ns"], me=o["fp"] / o["n_s"],
             vme_r=o["fn_r"] / o["n_r"] if o["n_r"] else np.nan, brier=float(np.mean((pk - yk) ** 2)), ece=ece(yk, pk))
    return o


def load(task, method, refit):
    root = "results/runs_a7" if refit else "results/runs_v2"
    fs = sorted(glob.glob(f"{root}/{task}__{method}/*/seed_*/predictions.parquet"))
    if not fs: return None
    P = pd.concat([pd.read_parquet(f, columns=["biosample", "set", "lo", "hi", "submitter", "p_ns_CLSI_2026"]) for f in fs])
    return P.groupby(["set", "biosample"], sort=False).agg(lo=("lo", "first"), hi=("hi", "first"), submitter=("submitter", "first"),
                                                         p=("p_ns_CLSI_2026", "mean")).reset_index()


def error_summary(X):
    X = X.copy(); X["error"] = np.where((X.y == 1) & (X.pred == 0), "VME", np.where((X.y == 0) & (X.pred == 1), "ME", "correct"))
    ex = X.dropna(subset=["dist"]); err_ex = ex.error != "correct"
    bd = ex.assign(dist=ex.dist.clip(-4, 4)).groupby("dist").apply(lambda g: pd.Series(dict(n=len(g), error_rate=float((g.error != "correct").mean())))).reset_index()
    nv, nm = int((X.error == "VME").sum()), int((X.error == "ME").sum())
    return dict(n_isolates=int(len(X)), n_vme=nv, n_me=nm, n_errors_exact=int(err_ex.sum()), by_distance=bd.to_dict("records"),
                vme_without_known_determinant=float(((X.error == "VME") & (X.rule_hit == 0)).sum() / max(1, nv)),
                me_with_determinant=float(((X.error == "ME") & (X.rule_hit == 1)).sum() / max(1, nm)),
                error_within_1_dilution_of_breakpoint=float((err_ex & ex.dist.between(-1, 1)).sum() / max(1, err_ex.sum())))


def summarise(T, H, S, ERR):
    ms = {}
    for ev in ["locked_test", "external_temporal"]:
        x = T[(T.taskset == "main") & (T.eval_set == ev) & T.primary]; d = {}
        for m, g in x.groupby("method"):
            d[m] = dict(n_tasks=int(len(g)), vme_pooled=float(g.fn.sum() / g.n_ns.sum()), me_pooled=float(g.fp.sum() / g.n_s.sum()),
                        vme_r_pooled=float(g.fn_r.sum() / g.n_r.sum()) if g.n_r.sum() else None,
                        vme_median=float(g.vme.median()), me_median=float(g.me.median()),
                        tasks_meeting_limits=int(((g.vme <= VME_LIM) & (g.me <= ME_LIM)).sum()),
                        ece_median=float(g.ece.median()), brier_median=float(g.brier.median()), bacc_median=float(g.bacc.median()),
                        classifier_refitted=m in REFIT)
        ms[ev] = d
    L = ms["locked_test"]; a, r = L["aft_xgb"], L["amrfinder_rule"]
    ratio = dict(vme_aft_over_rule=a["vme_pooled"] / r["vme_pooled"] if r["vme_pooled"] else None,
                 vme_r_aft_over_rule=(a["vme_r_pooled"] / r["vme_r_pooled"]) if a["vme_r_pooled"] and r["vme_r_pooled"] else None,
                 me_rule_over_aft=r["me_pooled"] / a["me_pooled"] if a["me_pooled"] else None)
    hum = H.groupby(["method", "subgroup"]).bacc.median()
    human = {f"{m}@{g}": float(v) for (m, g), v in hum.items()}
    human["n_tasks_human"] = int(((H.subgroup == "human") & (H.method == "aft_xgb")).sum())
    sa = S[S.method == "aft_xgb"]; g = sa.groupby("task").bacc.agg(["count", "min", "max"]); g = g[g["count"] >= 2]
    sub = dict(aft_min=float(sa.bacc.min()), aft_max=float(sa.bacc.max()), aft_median_range=float((g["max"] - g["min"]).median()),
               aft_max_range=float((g["max"] - g["min"]).max()), n_tasks_multi=int(len(g)))
    sub_methods = {}
    for m, sm in S.groupby("method"):
        gg = sm.groupby("task").bacc.agg(["count", "min", "max"]); gg = gg[gg["count"] >= 2]; rg = gg["max"] - gg["min"]
        sub_methods[m] = dict(tasks_with_2plus_test_submitters=int(len(gg)), median_within_task_range=float(rg.median()) if len(rg) else None,
                              max_within_task_range=float(rg.max()) if len(rg) else None)
    return dict(truth="v7 (amendment A7 corrected CLSI 2026 binary truth)", edition=ED, threshold=0.5, limits=dict(vme=VME_LIM, me=ME_LIM),
                definitions=dict(vme="non-susceptible (v7) called susceptible / non-susceptible", me="susceptible called non-susceptible / susceptible",
                                 vme_r="determinably resistant (QC applied) called susceptible / resistant"),
                classifier_note="binary_harmonised and binary_harmonised_hier: refitted on corrected labels (results/runs_a7) on the main tasks; "
                                "fresh-task binary_harmonised_hier and all stale-edition classifiers were trained on pre-A7 labels and are only re-scored",
                not_rescored="EUCAST 2026 targets (no stored EUCAST 2026 probabilities for the MIC models): stay on superseded truth (v2)",
                method_summary=ms, ratios_locked=ratio, errors=ERR, human=human, sub=sub, sub_methods=sub_methods)


def main(selftest=False):
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); meas = d.set_index(["biosample", "drug"]).measurement
    HUM = human_set(d)
    ts = pd.concat([pd.read_csv("data/splits/task_selection.csv").query("selected").assign(taskset="main"),
                    pd.read_csv("data/splits/task_selection_fresh.csv").query("selected").assign(taskset="fresh")])
    if selftest:   # exercise every code path on TRAINING rows of one task with synthetic probabilities; no prediction file is opened
        sp_ = pd.read_csv("data/splits/isolate_splits.csv"); r = ts.iloc[0]
        x = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp_[["biosample", "split"]], on="biosample").query("split == 'train'").drop_duplicates("biosample").reset_index(drop=True)
        y, isR, dist = truths(x, r.species, r.drug); p = np.clip(np.nan_to_num(y, nan=0.5) * 0.45 + np.random.default_rng(0).random(len(x)) * 0.55, 0, 1)
        print("selftest score:", score(y, isR, p)); k = ~np.isnan(y)
        X = pd.DataFrame(dict(y=y[k], pred=(p[k] >= 0.5).astype(int), dist=dist[k], rule_hit=np.asarray(ClassRule(drug=r.drug).predict_rows(x[k]).p_ns_fixed, float).astype(int)))
        print("selftest errors:", {kk: v for kk, v in error_summary(X).items() if kk != "by_distance"}); return
    from access_log import log_access
    log_access("all_main_and_A1_tasks", "all_stored_methods", REASON)
    rows, hum, sub, err = [], [], [], {m: [] for m in ERR_METHODS}
    geno = d[["biosample", "drug", "AMR_genotypes"]].drop_duplicates(["biosample", "drug"])
    for r in ts.itertuples():
        task = TN(r.species, r.drug)
        ms = sorted({p.split(f"{task}__")[1] for p in glob.glob(f"results/runs_v2/{task}__*") if not p.endswith("_ed")})
        cache = {}
        for m in ms:
            variants = [(m, False, m not in REFIT or r.taskset != "main")]
            if m in REFIT and r.taskset == "main": variants = [(m, True, True), (m, False, False)]
            for meth, refit, primary in variants:
                P = load(task, meth, refit)
                if P is None:
                    continue
                for ev in ["locked_test", "external_temporal"]:
                    Pe = P[P.set == ev].reset_index(drop=True)
                    if Pe.empty: continue
                    ck = (ev, tuple(Pe.biosample))
                    if ck not in cache:
                        Pe["measurement"] = [meas.get((b, r.drug)) for b in Pe.biosample]
                        cache[ck] = truths(Pe, r.species, r.drug)
                    y, isR, dist = cache[ck]; p = Pe.p.values.astype(float); o = score(y, isR, p)
                    if o is not None:
                        rows.append(dict(task=task, species=r.species, drug=r.drug, taskset=r.taskset, method=meth, eval_set=ev,
                                         refitted=refit, primary=primary, **o))
                    if ev != "locked_test" or r.taskset != "main" or not primary: continue
                    k = ~np.isnan(y); x = Pe[k].assign(y=y[k])
                    if meth in SUB_METHODS:
                        for name, g in [("all", x), ("human", x[x.biosample.isin(HUM)]), ("non_human", x[~x.biosample.isin(HUM)])]:
                            if len(g) >= 30 and g.y.nunique() == 2:
                                hum.append(dict(task=task, method=meth, subgroup=name, n=len(g), bacc=binary_metrics(g.y.values, g.p.values)["bacc"]))
                        for s_, g in x.groupby("submitter"):
                            if len(g) >= 30 and g.y.nunique() == 2:
                                sub.append(dict(task=task, method=meth, submitter=s_, n=len(g), bacc=binary_metrics(g.y.values, g.p.values)["bacc"]))
                    if meth in ERR_METHODS:
                        xg = x.merge(geno[geno.drug == r.drug], on="biosample", how="left")
                        err[meth].append(pd.DataFrame(dict(task=task, y=xg.y.values, pred=(xg.p.values >= 0.5).astype(int), dist=dist[k],
                                                           rule_hit=np.asarray(ClassRule(drug=r.drug).predict_rows(xg).p_ns_fixed, float).astype(int))))
        print(task, flush=True)
    T = pd.DataFrame(rows); H = pd.DataFrame(hum); S = pd.DataFrame(sub)
    T.to_csv(f"{OUT}/safety_v7_task_level.csv", index=False); H.to_csv(f"{OUT}/safety_v7_human.csv", index=False); S.to_csv(f"{OUT}/safety_v7_submitter.csv", index=False)
    pd.concat([pd.concat(v).assign(method=m) for m, v in err.items()]).to_csv(f"{OUT}/safety_v7_error_records.csv.gz", index=False, compression="gzip")
    finish()


def finish():
    """Summaries from the files written by the logged run (re-runnable without opening any prediction file; no access row)."""
    T = pd.read_csv(f"{OUT}/safety_v7_task_level.csv"); H = pd.read_csv(f"{OUT}/safety_v7_human.csv"); S = pd.read_csv(f"{OUT}/safety_v7_submitter.csv")
    R = pd.read_csv(f"{OUT}/safety_v7_error_records.csv.gz"); ERR = {m: error_summary(g.drop(columns="method")) for m, g in R.groupby("method")}
    json.dump(summarise(T, H, S, ERR), open(f"{OUT}/safety_v7.json", "w"), indent=1, default=float)
    print(json.dumps(summarise(T, H, S, ERR)["method_summary"]["locked_test"]["aft_xgb"]))


if __name__ == "__main__":
    finish() if "--summarise-only" in sys.argv else main(selftest="--selftest" in sys.argv)
