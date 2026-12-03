"""Experiment runner: per task (species × drug) and method, tune on inner submitter-grouped CV of TRAIN, refit with seeds,
evaluate on (dev) out-of-fold train predictions or (release) locked_test / external_temporal sets."""
from __future__ import annotations
import hashlib, json, math, os, random, time, platform, datetime, subprocess, zlib
import numpy as np, pandas as pd, yaml
from sklearn.model_selection import GroupKFold
from .dataset import feature_matrix
from .interpret import categorise
from .breakpoints import lookup
from .metrics import binary_metrics, essential_agreement, ece
from . import models as M
from .rules import ClassRule

PRIMARY_EDITION = "CLSI 2026"
EVAL_EDITIONS = ["CLSI 2026", "EUCAST 2026", "CLSI 2020"]

SPACE = dict(max_depth=[2, 3, 4, 6], eta=[0.03, 0.1, 0.3], n_estimators=[100, 300, 600], min_child_weight=[1, 3, 10],
             reg_lambda=[0.1, 1, 10], subsample=[0.7, 0.9], colsample=[0.5, 0.8, 1.0])
SPACE_AFT = dict(SPACE, dist=["normal", "logistic"], scale=[0.5, 1.0, 1.5])
SPACE_LIN = dict(l2=[0.01, 0.1, 1, 10, 100])

METHODS = {
 # name: (class, fixed kwargs, search space, needs_labels)
 "aft_xgb": (M.AFTBoost, {}, SPACE_AFT, None),
 "reg_exact_xgb": (M.RegExact, {}, SPACE, None),
 "multiclass_xgb": (M.MultiClass, {}, SPACE, None),
 "linear_interval": (M.LinearInterval, {}, SPACE_LIN, None),
 "binary_deposited": (M.BinaryXGB, {"label_source": "deposited"}, SPACE, "deposited"),
 "binary_harmonised": (M.BinaryXGB, {"label_source": PRIMARY_EDITION}, SPACE, PRIMARY_EDITION),
 "amrfinder_rule": (ClassRule, {}, {}, None),
 "majority": (M.MajorityStep, {}, {}, None),
 # ablations of the proposed method
 "abl_aft_drop_censored": (M.AFTBoost, {"drop_censored": True}, SPACE_AFT, None),
 "abl_aft_exactified": (M.AFTBoost, {}, SPACE_AFT, "exactify"),
 "abl_aft_genes_only": (M.AFTBoost, {}, SPACE_AFT, "genes_only"),
 # portability baselines: binary models trained under another breakpoint edition, never retrained
 "binary_clsi2020": (M.BinaryXGB, {"label_source": "CLSI 2020"}, SPACE, "CLSI 2020"),
 "binary_eucast2026": (M.BinaryXGB, {"label_source": "EUCAST 2026"}, SPACE, "EUCAST 2026"),
 # novelty iteration 1 (PREREGISTRATION amendment A1): catalogue-hierarchical features (+ monotone constraints)
 "aft_hier_mono": (M.AFTBoost, {}, SPACE_AFT, None),
 "abl_aft_hier": (M.AFTBoost, {}, SPACE_AFT, None),
 "aft_hier": (M.AFTBoost, {}, SPACE_AFT, None),   # proposed v2 (= AFT + catalogue-hierarchical features)
 "binary_harmonised_hier": (M.BinaryXGB, {"label_source": PRIMARY_EDITION}, SPACE, PRIMARY_EDITION),
 "reg_exact_hier": (M.RegExact, {}, SPACE, None),
 # amendment A2 controls (reviewer R07): every learner family given the hierarchical features
 "linear_interval_hier": (M.LinearInterval, {}, SPACE_LIN, None),
 "logistic_hier": (M.LogisticL2, {"label_source": PRIMARY_EDITION}, SPACE_LIN, PRIMARY_EDITION),
 # amendment A3 E6: stale-edition classifiers tuned on their own training edition (not on CLSI 2026)
 "binary_clsi2020_ed": (M.BinaryXGB, {"label_source": "CLSI 2020"}, SPACE, "CLSI 2020"),
 "binary_eucast2026_ed": (M.BinaryXGB, {"label_source": "EUCAST 2026"}, SPACE, "EUCAST 2026"),
}
TUNE_EDITION = {"binary_clsi2020_ed": "CLSI 2020", "binary_eucast2026_ed": "EUCAST 2026"}
HIER = {"aft_hier", "aft_hier_mono", "abl_aft_hier", "binary_harmonised_hier", "reg_exact_hier", "linear_interval_hier", "logistic_hier"}
NO_RULE_COL = {"abl_aft_hier"}
MONO = {"aft_hier_mono"}

def chash(d):
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:10]

# A7/V1: corrected binary truth (default). BPDRIFT_TRUTH=v2 reproduces records made before amendment A7.
TRUTH_VERSION = os.environ.get("BPDRIFT_TRUTH", "v7")

def _second_component(m):
    try:
        parts = str(m).replace(",", ".").split("/")
        return (float(parts[0].lstrip("<>=")), float(parts[1])) if len(parts) == 2 else (None, None)
    except ValueError:
        return (None, None)

def qc_exclude(rows, drug, std, for_ea=False):
    """A7/V1 data QC. Amoxicillin-clavulanate read with fixed 2 mg/L clavulanate ("x/2", EUCAST method) is excluded from
    CLSI categorical truth and from EA; trimethoprim-sulfamethoxazole strings whose component ratio is not 1:19 (19 +- 1)
    are excluded from all metrics. Returns a boolean mask (True = exclude)."""
    n = len(rows)
    if TRUTH_VERSION == "v2" or "measurement" not in getattr(rows, "columns", []): return np.zeros(n, bool)
    comp = [_second_component(m) for m in rows.measurement.values]
    if drug == "amoxicillin-clavulanic acid" and (for_ea or str(std).upper().startswith("CLSI")):
        return np.array([b is not None and abs(b - 2.0) < 1e-9 for a, b in comp])
    if drug == "trimethoprim-sulfamethoxazole":
        return np.array([b is not None and a not in (None, 0) and abs(b / a - 19.0) > 1.0 for a, b in comp])
    return np.zeros(n, bool)

def truth_ns(rows, species, drug, edition):
    bp = lookup(species, drug, edition)
    if bp is None: return np.full(len(rows), np.nan), None
    std = edition.split()[0]
    if std.upper().startswith("EUCAST"):
        # A2: EUCAST 'I' = susceptible, increased exposure -> negative class; positive class = R (MIC > R breakpoint)
        c = np.array([categorise(l, h, bp["R"], bp["R"], std) for l, h in zip(rows.lo, rows.hi)])
    elif TRUTH_VERSION == "v2":
        c = np.array([categorise(l, h, bp["S"], bp["R"], std) for l, h in zip(rows.lo, rows.hi)])
    else:
        # A7/V1: binary S vs NS -- a reading is NS when its whole interval lies above S (e.g. '>8' with S <= 8, R >= 32)
        c = np.array([categorise(l, h, bp["S"], bp["S"], std) for l, h in zip(rows.lo, rows.hi)])
    y = np.where(c == "S", 0.0, np.where(np.isin(c, ["I", "R"]), 1.0, np.nan))
    y[qc_exclude(rows, drug, std)] = np.nan
    return y, bp

def deposited_ns(rows):
    d = rows.deposited.values
    return np.where(d == "S", 0.0, np.where(np.isin(d, ["I", "R", "NS", "SDD"]), 1.0, np.nan))

def labels_for(method, rows, species, drug):
    kind = METHODS[method][3]
    if kind == "deposited": return deposited_ns(rows)
    if kind in ("CLSI 2026", "CLSI 2020", "EUCAST 2026"): return truth_ns(rows, species, drug, kind)[0]
    return None

def exactify(rows):
    r = rows.copy(); a = r.lo.values.copy(); b = r.hi.values.copy()
    left = a <= 0; right = ~np.isfinite(b)
    # A2 fix: <=x -> x ; >x -> 2x (lo already holds 2x for ">x", x for ">=x"), as in reg_exact
    a = np.where(left, b, a); b = np.where(right, a, b)
    r["lo"] = a; r["hi"] = b; return r

def make_model(method, params, seed, drug):
    cls, fixed, _, _ = METHODS[method]
    kw = dict(fixed); kw.update(params); kw["seed"] = seed
    return ClassRule(seed=seed, drug=drug) if cls is ClassRule else cls(**kw)

def fit_predict(method, params, seed, Xtr, rtr, Xte, rte, species, drug):
    kind = METHODS[method][3]
    if method in MONO:
        from .hierfeat import monotone_vector
        params = dict(params, monotone=monotone_vector(_LAST_VOCAB[0], drug))
    m = make_model(method, params, seed, drug)
    if isinstance(m, ClassRule): return m.predict_rows(rte)
    if isinstance(m, (M.BinaryXGB, M.LogisticL2)):
        m.fit(Xtr, rtr, y=labels_for(method, rtr, species, drug)); return m.predict(Xte)
    if kind == "exactify": rtr = exactify(rtr)
    m.fit(Xtr, rtr); return m.predict(Xte)

def evaluate(pb, rte, species, drug, editions=EVAL_EDITIONS):
    out = {}
    for ed in editions:
        y, bp = truth_ns(rte, species, drug, ed)
        if bp is None: continue
        p = pb.p_ns(bp["S"], bp["R"], ed.split()[0]); keep = ~np.isnan(y)
        if keep.sum() < 10 or len(np.unique(y[keep])) < 2: continue
        bm = binary_metrics(y[keep], np.asarray(p)[keep]); bm["ece"] = ece(y[keep], np.asarray(p)[keep]); bm["n_indeterminate"] = int((~keep).sum())
        # A2: standard error rates (CLSI M52 / ISO 20776-2 style) on the three-category truth: VME = R called S, ME = S called R
        c3 = np.array([categorise(l, h, bp["S"], bp["R"], ed.split()[0]) for l, h in zip(rte.lo, rte.hi)]); pp = np.asarray(p, float) >= 0.5
        nR, nS = int((c3 == "R").sum()), int((c3 == "S").sum())
        bm.update(vme_std=float((~pp[c3 == "R"]).mean()) if nR else float("nan"), me_std=float(pp[c3 == "S"].mean()) if nS else float("nan"), n_R=nR, n_S=nS, n_I=int((c3 == "I").sum()))
        out[ed] = bm
    if pb.step is not None and not np.all(np.isnan(np.asarray(pb.step, float))):
        from .mic import step_interval
        s = np.array([step_interval(l, h) for l, h in zip(rte.lo, rte.hi)]).astype(float)
        bad = qc_exclude(rte, drug, "any", for_ea=True)
        if bad.any(): s[bad] = np.nan     # A7/V1: excluded readings do not enter EA
        ea_all, n_all = essential_agreement(pb.step, s[:, 0], s[:, 1]); ea_ex, n_ex = essential_agreement(pb.step, s[:, 0], s[:, 1], exact_only=True)
        out["EA"] = dict(ea_interval=ea_all, n=n_all, ea_exact=ea_ex, n_exact=n_ex)
    return out

_LAST_VOCAB = [None]
def features(rtr, rte, method):
    if method in HIER:
        from .hierfeat import hier_matrix
        drug = rtr.drug.iloc[0]
        Xtr, vocab = hier_matrix(rtr, drug); Xte, _ = hier_matrix(rte, drug, vocab=vocab)
        if method in NO_RULE_COL and "R:rule_hit" in vocab:   # A2: ablation without the rule-hit column
            keep = [i for i, k in enumerate(vocab) if k != "R:rule_hit"]; Xtr, Xte, vocab = Xtr[:, keep], Xte[:, keep], [vocab[i] for i in keep]
        _LAST_VOCAB[0] = vocab; return Xtr, Xte, len(vocab)
    if METHODS[method][3] == "genes_only":
        strip = lambda df: df.assign(AMR_genotypes=df.AMR_genotypes.fillna("").map(lambda s: ",".join(t for t in str(s).strip('"').split(",") if "=POINT" not in t)))
        rtr, rte = strip(rtr), strip(rte)
    Xtr, vocab = feature_matrix(rtr); Xte, _ = feature_matrix(rte, vocab=vocab); return Xtr, Xte, len(vocab)

def inner_folds(rtr, k):
    g = rtr.submitter.values; n = min(k, len(np.unique(g)))
    return list(GroupKFold(n_splits=n).split(rtr, groups=g))

def sample_configs(space, k, seed):
    rng = random.Random(seed); keys = sorted(space)
    cfgs = []
    for _ in range(k):
        cfgs.append({kk: rng.choice(space[kk]) for kk in keys})
    return cfgs or [{}]

def tune(method, rtr, species, drug, n_configs, n_folds, seed=0):
    space = METHODS[method][2]
    # A2 fix: deterministic seed (Python hash() is salted per process)
    cfgs = sample_configs(space, n_configs if space else 0, seed=zlib.crc32(f"{method}|{species}|{drug}".encode()) % 2**31)
    if len(cfgs) == 1 and not cfgs[0]: return {}, []
    folds = inner_folds(rtr, n_folds); hist = []; ted = TUNE_EDITION.get(method, PRIMARY_EDITION)
    for c in cfgs:
        scores = []
        for tr, va in folds:
            a, b = rtr.iloc[tr], rtr.iloc[va]
            Xa, Xb, _ = features(a, b, method)
            pb = fit_predict(method, c, seed, Xa, a, Xb, b, species, drug)
            ev = evaluate(pb, b, species, drug, editions=[ted])
            if ted in ev: scores.append(ev[ted]["bacc"])
        hist.append(dict(config=c, inner_bacc=float(np.mean(scores)) if scores else float("nan"), n_folds=len(scores)))
    best = max(hist, key=lambda h: -1 if math.isnan(h["inner_bacc"]) else h["inner_bacc"])
    return best["config"], hist

def env_info():
    try:
        import xgboost, sklearn
        v = dict(xgboost=xgboost.__version__, sklearn=sklearn.__version__)
    except Exception: v = {}
    return dict(platform=platform.platform(), processor=platform.processor(), cpu_count=os.cpu_count(), python=platform.python_version(), **v,
                ram_gb=round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1))
