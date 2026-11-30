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
RUNS = "results/runs"; rng = np.random.default_rng(7)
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
                c = np.array([categorise(l, h, bp["S"], bp["R"], "CLSI") for l, h in zip(x.lo, x.hi)])
                y = np.where(c == "S", 0, np.where(np.isin(c, ["I", "R"]), 1, -1)); k = y >= 0; y = y[k]; p = x["p_ns_CLSI_2026"].values[k]
                if len(np.unique(y)) < 2: continue
                est = binary_metrics(y, p)["bacc"]; bs = []
                for _ in range(2000):
                    i = rng.integers(0, len(y), len(y))
                    if len(np.unique(y[i])) == 2: bs.append(binary_metrics(y[i], p[i])["bacc"])
                out.append(dict(task=tn, method=m, eval_set=s, n=int(len(y)), bacc=est, ci_lo=float(np.percentile(bs, 2.5)), ci_hi=float(np.percentile(bs, 97.5))))
    pd.DataFrame(out).to_csv("results/task_ci.csv", index=False); print("results/task_ci.csv", len(out))

def part_errors(method="aft_xgb"):
    rows = []
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet")[["biosample", "drug", "AMR_genotypes"]]
    for r in tasks().itertuples():
        tn = task_name(r.species, r.drug); bp = lookup(r.species, r.drug, "CLSI 2026"); P = load_preds(tn, method)
        if P is None: continue
        x = P[P.set == "locked_test"].merge(d[d.drug == r.drug], on="biosample", how="left")
        c = np.array([categorise(l, h, bp["S"], bp["R"], "CLSI") for l, h in zip(x.lo, x.hi)])
        y = np.where(c == "S", 0, np.where(np.isin(c, ["I", "R"]), 1, -1)); x = x[y >= 0].copy(); x["y"] = y[y >= 0]
        x["pred"] = (x.p_ns_CLSI_2026 >= 0.5).astype(int)
        rule = ClassRule(drug=r.drug).predict_rows(x).p_ns_fixed; x["rule_hit"] = rule.astype(int)
        st = np.array([step_interval(l, h) for l, h in zip(x.lo, x.hi)]); kS = round(np.log2(bp["S"]))
        x["dist"] = np.where(np.isfinite(st[:, 0]) & (st[:, 0] == st[:, 1]), st[:, 0] - kS, np.nan)
        x["species"] = r.species; x["task"] = tn; rows.append(x[["task", "species", "submitter", "y", "pred", "rule_hit", "dist", "p_ns_CLSI_2026"]])
    X = pd.concat(rows); X["error"] = np.where((X.y == 1) & (X.pred == 0), "VME", np.where((X.y == 0) & (X.pred == 1), "ME", "correct"))
    X.to_csv(f"results/error_records_{method}.csv.gz", index=False, compression="gzip")
    summ = dict(
        by_rule_hit=X.groupby(["rule_hit", "y"]).error.value_counts(normalize=True).rename("share").reset_index().to_dict("records"),
        by_distance=X.dropna(subset=["dist"]).assign(dist=lambda z: z.dist.clip(-4, 4)).groupby("dist").apply(lambda g: pd.Series(dict(n=len(g), error_rate=float((g.error != "correct").mean())))).reset_index().to_dict("records"),
        by_species=X.groupby("species").apply(lambda g: pd.Series(dict(n=len(g), vme_rate=float(((g.error == "VME").sum()) / max(1, (g.y == 1).sum())), me_rate=float(((g.error == "ME").sum()) / max(1, (g.y == 0).sum()))))).reset_index().to_dict("records"),
        vme_without_known_determinant=float(((X.error == "VME") & (X.rule_hit == 0)).sum() / max(1, (X.error == "VME").sum())),
        me_with_determinant=float(((X.error == "ME") & (X.rule_hit == 1)).sum() / max(1, (X.error == "ME").sum())),
        error_within_1_dilution_of_breakpoint=float(((X.error != "correct") & X.dist.between(0, 1)).sum() / max(1, ((X.error != "correct") & X.dist.notna()).sum())))
    json.dump(summ, open(f"results/error_analysis_{method}.json" if method != "aft_xgb" else "results/error_analysis.json", "w"), indent=1, default=float); print(f"error analysis written for {method}")

def part_shap(method="aft_xgb"):
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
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
    S = pd.DataFrame(out); S.to_csv(f"results/shap_top10_{method}.csv", index=False)
    top = S[~S.determinant.isin(["__n_amr_tokens", "N:n_tokens"])]
    print(f"results/shap_top10_{method}.csv; share of top-10 determinants whose catalogue subclass covers the drug:", round(top.subclass_covers_drug.mean(), 3))

def part_lcurve(fracs=(0.25, 0.5, 1.0), seeds=range(5), methods=("aft_xgb", "binary_harmonised", "reg_exact_xgb", "aft_hier")):
    import run_all
    d = pd.read_parquet("data/frozen/mic_long_v1.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv"); out = []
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
        pd.DataFrame(out).to_csv("results/learning_curve.csv", index=False)
    print("results/learning_curve.csv", len(out))

def part_cost():
    rows = []
    for f in glob.glob(f"{RUNS}/*/*/seed_*/log.txt"):
        t = open(f).read(); m = re.search(r"^(\S+) (\S+) seed=(\d+) seconds=([\d.]+) tuning_seconds=([\d.]+)", t)
        if m: rows.append(dict(task=m.group(1), method=m.group(2), seed=int(m.group(3)), fit_eval_seconds=float(m.group(4)), tuning_seconds=float(m.group(5))))
    C = pd.DataFrame(rows); C.to_csv("results/cost_raw.csv", index=False)
    s = C.groupby("method").agg(fit_eval_s_median=("fit_eval_seconds", "median"), tuning_s_median=("tuning_seconds", "median")).reset_index()
    s.to_csv("results/cost_summary.csv", index=False); print(s.to_string(index=False))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", required=True); ap.add_argument("--method", default=None); a = ap.parse_args()
    f = dict(ci=part_ci, errors=part_errors, shap=part_shap, lcurve=part_lcurve, cost=part_cost)[a.part]
    f(a.method) if a.method else f()
