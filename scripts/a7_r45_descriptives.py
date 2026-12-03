#!/usr/bin/env python3
"""Descriptive statistics requested by review cycle R39-R45 (no refitting, no new test-set evaluation).
Reads only stored results files, plus the stored A7 isolate-level test predictions (results/a7/isolate_preds.parquet) for one
re-scoring of the AFT-minus-rule contrast on test isolates related to training (logged once via scripts/access_log.py).
Outputs results/a7/r45_descriptives.json:
  W3band   - the W3 determinant-shift simulation by generating-shift band (rep-level errors against the oracle, task means, genus level)
  W3regime - share of simulated vs real (E9) families with >= 50% of carriers right-censored; share of family-replicates fully right-censored
  F90      - genus-level 90% t-intervals for F4 and F5 (equivalence margin check)
  holm     - Holm adjustment over family F under the t-test, the exact sign-flip test and the wild cluster bootstrap
  mde      - minimum detectable effect of F1 at 80% power (noncentral t, df = k - 1, SD of the F1 genus means)
  xgenus   - share of locked-test isolates whose submitter group contributes locked-test isolates in more than one genus
  rule     - AFT minus rule on related vs independent locked-test isolates and their paired difference; genera below zero
  e2       - exact-only training sets (E2, shared configuration) with fewer than ten records in a category"""
import sys, glob, json, math, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from scipy.stats import t as tdist, nct
from genus_inference import genus_level, GENUS
from bpdrift.metrics import binary_metrics
from a7_rescore import alias
from access_log import log_access

OUT = "results/a7/r45_descriptives.json"; R = {}
S = json.load(open("results/a7/statistics_a7.json")); F = S["F"]


def gl_point(diff, species):
    """genus-level summary without p-values (used for simulation output, where a test would measure the design)."""
    g = genus_level(diff, species, B=0)
    return dict(g=g.get("mean_of_genus_means"), med=g.get("median_over_tasks"), n=g.get("n_tasks"), k=g.get("n_genera"),
                lo=(g.get("t_ci95") or [None, None])[0], hi=(g.get("t_ci95") or [None, None])[1])


# ---------- W3 by generating shift ----------
D = pd.concat([pd.read_csv(f) for f in glob.glob("results/a7/w3/*.csv")])
D = D[D["skipped"].isna()] if "skipped" in D else D
for t in ["interval", "collapse", "exact_only"]:
    D["e_" + t] = D["est_" + t] - D.est_oracle; D["ae_" + t] = D["e_" + t].abs()
bands = {"b0_4": D.beta_generating <= 4, "b5_6": D.beta_generating.between(5, 6), "b7_8": D.beta_generating.between(7, 8),
         "b9_10": D.beta_generating >= 9, "b6_10": D.beta_generating >= 6, "all": D.beta_generating >= 0}
W = {}
for lab, m in bands.items():
    T = D[m].groupby(["task", "species"]).agg(e_i=("e_interval", "mean"), e_c=("e_collapse", "mean"), ae_i=("ae_interval", "mean"),
                                                ae_c=("ae_collapse", "mean"), rc=("share_carriers_right_censored", "mean")).reset_index()
    W[lab] = dict(n_rows=int(m.sum()), rc_mean=float(D[m].share_carriers_right_censored.mean()),
                  abs_gain=gl_point((T.ae_c - T.ae_i).values, T.species), bias_interval=gl_point(T.e_i.values, T.species),
                  bias_collapse=gl_point(T.e_c.values, T.species))
R["W3band"] = W
fam = pd.read_csv("results/a7/w3_family_level.csv"); real = pd.read_csv("results/a3/e9_family_level.csv")
R["W3regime"] = dict(sim_n=int(len(fam)), sim_rcge50=int((fam.rc >= 0.5).sum()), sim_share_rcge50=float((fam.rc >= 0.5).mean()),
                     real_n=int(len(real)), real_rcge50=int((real.rc >= 0.5).sum()), real_share_rcge50=float((real.rc >= 0.5).mean()),
                     sim_median_rc=float(fam.rc.median()), real_median_rc=float(real.rc.median()),
                     share_reps_all_rc=float((D.share_carriers_right_censored >= 1).mean()), shift_mean=float(D.beta_generating.mean()))

# ---------- 90% intervals for F4, F5 (equivalence margin 0.02) ----------
def t90(gm):
    v = np.array(list(gm.values())); k = len(v); se = v.std(ddof=1) / math.sqrt(k); q = tdist.ppf(0.95, k - 1)
    return dict(g=float(v.mean()), lo90=float(v.mean() - q * se), hi90=float(v.mean() + q * se))
R["F90"] = {"F4": t90(F["F4_aft_minus_binary_locked"]["genus_means"]), "F5": t90(F["F5_interval_minus_collapse_bacc_trainCV"]["genus_means"])}

# ---------- Holm over F under three tests ----------
def holm(p):
    k = sorted(p, key=p.get); m = len(k); out = {}; run = 0.0
    for i, key in enumerate(k):
        run = max(run, min(1.0, (m - i) * p[key])); out[key] = run
    return out
short = {k: k.split("_")[0] for k in F}
H = {}
for test, col in [("t", "t_p"), ("signflip", "signflip_p"), ("wcb", "wcb_p")]:
    adj = holm({short[k]: v[col] for k, v in F.items()})
    H[test] = dict(adj={a: float(b) for a, b in adj.items()}, survivors=sorted(a for a, b in adj.items() if b < 0.05),
                   n_survivors=int(sum(b < 0.05 for b in adj.values())), min_adj=float(min(adj.values())))
    H[test]["survivors_text"] = ", ".join(H[test]["survivors"]) if H[test]["survivors"] else "none"
R["holm"] = H

# ---------- minimum detectable effect, F1 ----------
gm = np.array(list(F["F1_discard_locked"]["genus_means"].values())); k = len(gm); sd = float(gm.std(ddof=1))
def mde(alpha, power=0.8):
    q = tdist.ppf(1 - alpha / 2, k - 1); se = sd / math.sqrt(k); lo, hi = 0.0, 10 * sd
    for _ in range(200):
        mid = (lo + hi) / 2; nc = mid / se; pw = nct.sf(q, k - 1, nc) + nct.cdf(-q, k - 1, nc)
        lo, hi = (mid, hi) if pw < power else (lo, mid)
    return float(hi)
R["mde"] = dict(k=k, sd_genus=sd, power="80%", mde_holm_first=mde(0.05 / len(F)), mde_unadj=mde(0.05), effect=float(gm.mean()))

# ---------- cross-genus submitter groups in the locked test ----------
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
sp = sp[sp.biosample.isin(set(d.biosample))]; L = sp[sp.split == "locked_test"].copy(); L["genus"] = L.species.map(GENUS)
ng = L.groupby("submitter").genus.nunique(); multi = set(ng[ng > 1].index)
L["alias"] = L.submitter.map(alias); nga = L.groupby("alias").genus.nunique(); multia = set(nga[nga > 1].index)
R["xgenus"] = dict(n_groups=int(len(ng)), n_multi_groups=int(len(multi)), share_isolates=float(L.submitter.isin(multi).mean()),
                   n_alias=int(len(nga)), n_multi_alias=int(len(multia)), share_isolates_alias=float(L.alias.isin(multia).mean()))

# ---------- AFT minus rule on related vs independent locked-test isolates (stored predictions) ----------
g = d.drop_duplicates("biosample").set_index("biosample").join(sp.set_index("biosample")[["split"]], how="inner")
g["alias"] = sp.set_index("biosample").submitter.reindex(g.index).map(alias)
tr = g[g.split == "train"]; tr_alias = tr.groupby("species").alias.apply(set); tr_bp = set(tr.bioproject.dropna()); tr_snp = set(tr.PDS_acc.dropna())
lt = g[g.split != "train"]
IND = set(lt.index[[(b not in tr_bp) and (p not in tr_snp) and (a not in tr_alias.get(s, set())) for a, b, p, s in zip(lt.alias, lt.bioproject, lt.PDS_acc, lt.species)]])
import os
if os.environ.get("R45_DRY"): json.dump(R, open("/dev/stdout","w"), indent=1, default=float); sys.exit()
log_access("all_main_tasks", "aft_xgb+amrfinder_rule", "R45 descriptive re-scoring of stored A7 predictions (related vs independent, no refit)", sets="locked_test")
I = pd.read_parquet("results/a7/isolate_preds.parquet", columns=["task", "species", "eval_set", "method", "biosample", "p", "y_v7"])
I = I[(I.eval_set == "locked_test") & I.method.isin(["aft_xgb", "amrfinder_rule"])]
I["ind"] = I.biosample.isin(IND)
rows = []
for (task, sp_, ind, m), x in I.groupby(["task", "species", "ind", "method"]):
    x = x[~x.y_v7.isna()]
    if len(x) >= 10 and x.y_v7.nunique() == 2: rows.append(dict(task=task, species=sp_, ind=ind, method=m, bacc=binary_metrics(x.y_v7.values, x.p.values, 0.5)["bacc"]))
Bq = pd.DataFrame(rows).pivot_table(index=["task", "species", "ind"], columns="method", values="bacc").reset_index()
Bq["d"] = Bq.aft_xgb - Bq.amrfinder_rule
rel = Bq[~Bq.ind]; ind = Bq[Bq.ind]
pair = rel.merge(ind, on=["task", "species"], suffixes=("_rel", "_ind")); pair["dd"] = pair.d_ind - pair.d_rel
def gl(diff, species):
    o = genus_level(diff, species)
    return dict(g=o.get("mean_of_genus_means"), lo=o["t_ci95"][0], hi=o["t_ci95"][1], p=o.get("t_p"), sf=o.get("signflip_p"), n=o.get("n_tasks"), k=o.get("n_genera"),
                n_neg=int(sum(v < 0 for v in o["genus_means"].values())), max_genus=float(max(o["genus_means"].values())))
V1 = S["V1"]
def neg(key):
    v = V1[key]["genus_means"]; return dict(n_neg=int(sum(x < 0 for x in v.values())), k=len(v), max_genus=float(max(v.values())), min_abs=float(min(abs(x) for x in v.values())))
R["rule"] = dict(related=gl(rel.d.values, rel.species), independent_recomputed=gl(ind.d.values, ind.species), interaction=gl(pair.dd.values, pair.species),
                 n_related_isolates=int((~I[I.method == "aft_xgb"].ind).sum()), n_independent_isolates=int(I[I.method == "aft_xgb"].ind.sum()),
                 indep_t05=neg("locked_test|independent|aft_rule|t05|v7"), all_tprev=neg("locked_test|all|aft_rule|tprev|v7"))

# ---------- E2 exact-only training sets with < 10 records in a category (shared configuration, superseded truth) ----------
E = pd.concat([pd.read_csv(f) for f in glob.glob("results/a3/e2/*.csv")])
X = E[(E.treatment == "exact_only")].drop_duplicates(["task", "fold"]).copy()
X["n_ns"] = X.n_fit * X.prev_fit; X["n_s"] = X.n_fit * (1 - X.prev_fit); X["small"] = (X[["n_ns", "n_s"]].min(axis=1) < 10)
tk = X.groupby("task").small.agg(["any", "mean"])
R["e2"] = dict(n_tasks=int(len(tk)), n_tasks_any_fold_lt10=int(tk["any"].sum()), n_folds=int(len(X)), n_folds_lt10=int(X.small.sum()),
               median_discarded_share=float(1 - json.load(open("results/a3/statistics_a3.json"))["E2"]["median_exact_share"]))

json.dump(R, open(OUT, "w"), indent=1, default=float)
print(json.dumps(R, indent=1, default=float)[:6000])
