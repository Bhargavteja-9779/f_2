#!/usr/bin/env python3
"""Pre-specified additional analyses (PREREGISTRATION §12), run after the release run.
  --part ci        per-task bootstrap CIs (isolates) of primary metric from seed-averaged predictions
  --part errors    error analysis of aft_xgb on locked test (distance to breakpoint, rule hit, species, submitter)
  --part shap      determinant contributions (TreeSHAP on ln MIC) of aft_xgb refitted with seed 0 on train
  --part lcurve    learning curve (25/50/100% of training submitter groups; seeds 0-4) — release access, logged
  --part cost      fit/tuning time per method from run logs (same hardware)"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, glob, json, argparse, random, re, time; sys.path.insert(0, "src"); sys.path.insert(0, ".")
import numpy as np, pandas as pd, xgboost as xgb
from bpdrift import experiment as E
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise
from bpdrift.metrics import binary_metrics
from bpdrift.rules import ClassRule, DRUG_KEYS, token_subclass
from bpdrift.mic import step_interval
RUNS = os.environ.get("BPD_RUNS", "results/runs_v2"); SFX = "" if RUNS == "results/runs" else "_v2"; rng = np.random.default_rng(7)
def task_name(sp, dr): return f"{sp.replace(' ', '_')}__{dr.replace(' ', '_')}"
def tasks():
    t = pd.read_csv("data/splits/task_selection.csv"); return t[t.selected]
def load_preds(task, method):
    fs = glob.glob(f"{RUNS}/{task}__{method}/*/seed_*/predictions.parquet")
    if not fs: return None
    P = pd.concat([pd.read_parquet(f).assign(seed=int(f.split("seed_")[1].split("/")[0])) for f in fs])
    cols = [c for c in P if c.startswith("p_ns_")] + ["pred_step"]
    return P.groupby(["set", "biosample"]).agg({**{c: "mean" for c in cols}, "lo": "first", "hi": "first", "submitter": "first", "deposited": "first"}).reset_index()

def part_ci(methods=("aft_xgb", "aft_hier", "binary_harmonised_hier", "reg_exact_hier", "binary_harmonised", "reg_exact_xgb", "binary_deposited", "amrfinder_rule", "linear_interval", "multiclass_xgb")):
    out = []
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug); bp = lookup(r.species, r.drug, "CLSI 2026")
        for m in methods:
            P = load_preds(tn, m)
            if P is None: continue
            for s in ["locked_test", "external_temporal"]:
                x = P[P.set == s]
                if len(x) < 30: continue
                c = np.array([categorise(l, h, bp["S"], bp["S"], "EUCAST") for l, h in zip(x.lo, x.hi)])  # A7: binary NS from S only
                y = np.where(c == "S", 0, np.where(np.isin(c, ["I", "R"]), 1, -1)); k = y >= 0; y = y[k]; p = x["p_ns_CLSI_2026"].values[k]
                if len(np.unique(y)) < 2: continue
                est = binary_metrics(y, p)["bacc"]; bs = []
                for _ in range(2000):
                    i = rng.integers(0, len(y), len(y))
                    if len(np.unique(y[i])) == 2: bs.append(binary_metrics(y[i], p[i])["bacc"])
                out.append(dict(task=tn, method=m, eval_set=s, n=int(len(y)), bacc=est, ci_lo=float(np.percentile(bs, 2.5)), ci_hi=float(np.percentile(bs, 97.5))))
    pd.DataFrame(out).to_csv(f"results/task_ci{SFX}.csv", index=False); print(f"results/task_ci{SFX}.csv", len(out))

def part_errors(method="aft_xgb"):
    rows = []
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet")[["biosample", "drug", "AMR_genotypes"]]
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug); bp = lookup(r.species, r.drug, "CLSI 2026"); P = load_preds(tn, method)
        if P is None: continue
        x = P[P.set == "locked_test"].merge(d[d.drug == r.drug], on="biosample", how="left")
        c = np.array([categorise(l, h, bp["S"], bp["S"], "EUCAST") for l, h in zip(x.lo, x.hi)])  # A7: binary NS from S only
        y = np.where(c == "S", 0, np.where(np.isin(c, ["I", "R"]), 1, -1)); x = x[y >= 0].copy(); x["y"] = y[y >= 0]
        x["pred"] = (x.p_ns_CLSI_2026 >= 0.5).astype(int)
        rule = ClassRule(drug=r.drug).predict_rows(x).p_ns_fixed; x["rule_hit"] = rule.astype(int)
        st = np.array([step_interval(l, h) for l, h in zip(x.lo, x.hi)]); kS = round(np.log2(bp["S"]))
        x["dist"] = np.where(np.isfinite(st[:, 0]) & (st[:, 0] == st[:, 1]), st[:, 0] - kS, np.nan)
        x["species"] = r.species; x["task"] = tn; rows.append(x[["task", "species", "submitter", "y", "pred", "rule_hit", "dist", "p_ns_CLSI_2026"]])
    X = pd.concat(rows); X["error"] = np.where((X.y == 1) & (X.pred == 0), "VME", np.where((X.y == 0) & (X.pred == 1), "ME", "correct"))
    X.to_csv(f"results/error_records_{method}{SFX}.csv.gz", index=False, compression="gzip")
    summ = dict(
        by_rule_hit=X.groupby(["rule_hit", "y"]).error.value_counts(normalize=True).rename("share").reset_index().to_dict("records"),
        by_distance=X.dropna(subset=["dist"]).assign(dist=lambda z: z.dist.clip(-4, 4)).groupby("dist").apply(lambda g: pd.Series(dict(n=len(g), error_rate=float((g.error != "correct").mean())))).reset_index().to_dict("records"),
        by_species=X.groupby("species").apply(lambda g: pd.Series(dict(n=len(g), vme_rate=float(((g.error == "VME").sum()) / max(1, (g.y == 1).sum())), me_rate=float(((g.error == "ME").sum()) / max(1, (g.y == 0).sum()))))).reset_index().to_dict("records"),
        vme_without_known_determinant=float(((X.error == "VME") & (X.rule_hit == 0)).sum() / max(1, (X.error == "VME").sum())),
        me_with_determinant=float(((X.error == "ME") & (X.rule_hit == 1)).sum() / max(1, (X.error == "ME").sum())),
        error_at_breakpoint_or_one_above=float(((X.error != "correct") & X.dist.between(0, 1)).sum() / max(1, ((X.error != "correct") & X.dist.notna()).sum())),
        error_within_1_dilution_of_breakpoint=float(((X.error != "correct") & X.dist.between(-1, 1)).sum() / max(1, ((X.error != "correct") & X.dist.notna()).sum())))
    json.dump(summ, open(f"results/error_analysis_{method}{SFX}.json", "w"), indent=1, default=float); print(f"error analysis written for {method}")

def part_shap(method="aft_xgb"):
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
    out = []
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug); tj = f"{RUNS}/{tn}__{method}/tuning.json"
        if not os.path.exists(tj): continue
        best = json.load(open(tj))["best"]
        g = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp[["biosample", "split"]], on="biosample"); tr = g[g.split == "train"].reset_index(drop=True)
        X, _, _ = E.features(tr, tr.iloc[:2], method); vocab = list(E._LAST_VOCAB[0]) if method in E.HIER else E.feature_matrix(tr)[1]
        m = E.make_model(method, best, 0, r.drug).fit(X, tr)
        contrib = m.m.predict(xgb.DMatrix(X), pred_contribs=True)[:, :-1] / np.log(2)   # log2-MIC units
        imp = np.abs(contrib).mean(0); order = np.argsort(-imp)[:10]
        if method in E.HIER:
            from bpdrift.hierfeat import monotone_vector
            REL = monotone_vector(vocab, r.drug)
        keys = DRUG_KEYS.get(r.drug, set())
        for rank, j in enumerate(order, 1):
            tok = vocab[j]; sc = (token_subclass(tok[2:]) if tok.startswith("A:") else (tok[2:] if tok.startswith("S:") else None)) if method in E.HIER else (token_subclass(tok) if tok != "__n_amr_tokens" else None)
            present = X[:, j] > 0
            out.append(dict(task=tn, rank=rank, determinant=tok, mean_abs_log2=float(imp[j]),
                            mean_effect_when_present_log2=float(contrib[present, j].mean()) if present.any() and tok != "__n_amr_tokens" else np.nan,
                            prevalence=float(present.mean()) if tok != "__n_amr_tokens" else np.nan, catalogue_subclass=sc,
                            subclass_covers_drug=(bool(REL[j]) if method in E.HIER else (bool(keys & set(sc.split("/"))) if sc else False))))
    S = pd.DataFrame(out); S.to_csv(f"results/shap_top10_{method}{SFX}.csv", index=False)
    top = S[~S.determinant.isin(["__n_amr_tokens", "N:n_tokens"])]
    print(f"results/shap_top10_{method}.csv; share of top-10 determinants whose catalogue subclass covers the drug:", round(top.subclass_covers_drug.mean(), 3))

def part_lcurve(fracs=(0.25, 0.5, 1.0), seeds=range(5), methods=("aft_xgb", "binary_harmonised", "reg_exact_xgb", "aft_hier")):
    import run_all
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv"); out = []
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug)
        g = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp[["biosample", "split"]], on="biosample")
        tr = g[g.split == "train"]; te = g[g.split == "locked_test"].reset_index(drop=True); subs = sorted(tr.submitter.unique())
        for m in methods:
            tj = f"{RUNS}/{tn}__{m}/tuning.json"
            if not os.path.exists(tj): continue
            best = json.load(open(tj))["best"]; run_all.log_test_access(tn, m + "_lcurve", ["locked_test"], "prereg §12 learning curve")
            for f in fracs:
                for s in seeds:
                    rr = random.Random(1000 + s); k = max(1, int(round(f * len(subs)))); keep = rr.sample(subs, k)
                    t2 = tr[tr.submitter.isin(keep)].reset_index(drop=True)
                    lab = E.labels_for(m, t2, r.species, r.drug)
                    if len(t2) < 50 or (lab is not None and len(np.unique(lab[~np.isnan(lab)])) < 2): continue
                    Xa, Xb, _ = E.features(t2, te, m); pb = E.fit_predict(m, best, s, Xa, t2, Xb, te, r.species, r.drug)
                    ev = E.evaluate(pb, te, r.species, r.drug, editions=["CLSI 2026"])
                    if "CLSI 2026" in ev: out.append(dict(task=tn, method=m, frac=f, seed=s, n_train=len(t2), bacc=ev["CLSI 2026"]["bacc"]))
        pd.DataFrame(out).to_csv(f"results/learning_curve{SFX}.csv", index=False)
    print("results/learning_curve.csv", len(out))

def part_cost():
    rows = []
    for f in glob.glob(f"{RUNS}/*/*/seed_*/log.txt"):
        t = open(f).read(); m = re.search(r"^(\S+) (\S+) seed=(\d+) seconds=([\d.]+) tuning_seconds=([\d.]+)", t)
        if m: rows.append(dict(task=m.group(1), method=m.group(2), seed=int(m.group(3)), fit_eval_seconds=float(m.group(4)), tuning_seconds=float(m.group(5))))
    C = pd.DataFrame(rows); C.to_csv(f"results/cost_raw{SFX}.csv", index=False)
    s = C.groupby("method").agg(fit_eval_s_median=("fit_eval_seconds", "median"), tuning_s_median=("tuning_seconds", "median")).reset_index()
    s.to_csv(f"results/cost_summary{SFX}.csv", index=False); print(s.to_string(index=False))

def part_subgroups(methods=("aft_xgb", "aft_hier", "reg_exact_xgb", "linear_interval", "linear_interval_hier", "binary_deposited", "binary_harmonised",
                             "binary_harmonised_hier", "logistic_hier", "reg_exact_hier", "amrfinder_rule")):
    """A2: (a) human-source isolates only; (b) per held-out submitter balanced accuracy (CLSI 2026, locked test, seed-averaged predictions)."""
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet")[["biosample", "host", "isolation_source"]].drop_duplicates("biosample")
    hum = d.host.fillna("").str.lower().str.contains("homo sapiens|human") | d.isolation_source.fillna("").str.lower().str.contains("human|patient|clinical|blood|urine|sputum|wound")
    human = set(d.biosample[hum]); rows, sub = [], []
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug); bp = lookup(r.species, r.drug, "CLSI 2026")
        for m in methods:
            P = load_preds(tn, m)
            if P is None: continue
            x = P[P.set == "locked_test"]
            c = np.array([categorise(l, h, bp["S"], bp["S"], "EUCAST") for l, h in zip(x.lo, x.hi)])  # A7: binary NS from S only
            y = np.where(c == "S", 0, np.where(np.isin(c, ["I", "R"]), 1, -1)); x = x[y >= 0].assign(y=y[y >= 0])
            for name, g in [("all", x), ("human", x[x.biosample.isin(human)]), ("non_human", x[~x.biosample.isin(human)])]:
                if len(g) >= 30 and g.y.nunique() == 2:
                    rows.append(dict(task=tn, method=m, subgroup=name, n=len(g), bacc=binary_metrics(g.y.values, g.p_ns_CLSI_2026.values)["bacc"]))
            for s_, g in x.groupby("submitter"):
                if len(g) >= 30 and g.y.nunique() == 2:
                    sub.append(dict(task=tn, method=m, submitter=s_, n=len(g), bacc=binary_metrics(g.y.values, g.p_ns_CLSI_2026.values)["bacc"]))
    pd.DataFrame(rows).to_csv(f"results/subgroup_human{SFX}.csv", index=False); pd.DataFrame(sub).to_csv(f"results/per_submitter{SFX}.csv", index=False)
    print("subgroups written", len(rows), len(sub))

def part_predcost(methods=("aft_xgb", "aft_hier", "binary_harmonised_hier", "linear_interval_hier", "logistic_hier", "reg_exact_hier", "amrfinder_rule")):
    """A2: fit time, prediction time per isolate and serialized model size, measured on 5 tasks, seed 0, same 4-core machine."""
    import pickle, tracemalloc
    d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv"); out = []
    for r in tasks().head(53).iloc[::11].itertuples():
        tn = task_name(r.species, r.drug)
        g = d[(d.species == r.species) & (d.drug == r.drug)].merge(sp[["biosample", "split"]], on="biosample")
        tr = g[g.split == "train"].reset_index(drop=True); te = g[g.split == "external_temporal"].reset_index(drop=True)
        te = te if len(te) >= 50 else tr.sample(min(500, len(tr)), random_state=0).reset_index(drop=True)   # timing only, no metrics
        for m in methods:
            tj = f"{RUNS}/{tn}__{m}/tuning.json"
            if not os.path.exists(tj): continue
            best = json.load(open(tj))["best"]; Xa, Xb, _ = E.features(tr, te, m)
            mod = E.make_model(m, best, 0, r.drug); tracemalloc.start(); t0 = time.time()
            if hasattr(mod, "predict_rows"): t1 = time.time(); mod.predict_rows(te); tp = time.time() - t1; tf = 0.0; size = 0
            else:
                lab = E.labels_for(m, tr, r.species, r.drug)
                (mod.fit(Xa, tr, y=lab) if lab is not None else mod.fit(Xa, tr)); tf = time.time() - t0
                t1 = time.time(); mod.predict(Xb); tp = time.time() - t1
                size = len(pickle.dumps(mod.m if hasattr(mod, "m") else mod))
            peak = tracemalloc.get_traced_memory()[1]; tracemalloc.stop()
            out.append(dict(task=tn, method=m, n_train=len(tr), n_pred=len(te), fit_s=tf, predict_ms_per_isolate=1000 * tp / len(te), model_bytes=size, peak_python_mem_mb=peak / 1e6))
    pd.DataFrame(out).to_csv(f"results/pred_cost{SFX}.csv", index=False); print(pd.DataFrame(out).groupby("method")[["fit_s", "predict_ms_per_isolate", "model_bytes"]].median())

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", required=True); ap.add_argument("--method", default=None); a = ap.parse_args()
    f = dict(ci=part_ci, errors=part_errors, shap=part_shap, lcurve=part_lcurve, cost=part_cost, subgroups=part_subgroups, predcost=part_predcost)[a.part]
    f(a.method) if a.method else f()
