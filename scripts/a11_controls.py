#!/usr/bin/env python3
"""Amendment A11 (registered as A8 on the session-18 branch, commit 75a85a664; TRAIN only, no test access): cycle-5 competitor controls on the A7/W2 submitter-grouped folds.
C1 tuned rule: (a) registered ClassRule coding; (b) coding chosen on fold-train between (a)-style keys with and without point mutations;
   (c) keys with drug-relevant determinants removed whose fold-train carriers (>= 5) are mostly susceptible. Validation bAcc, CLSI 2026, corrected truth.
C2 rule-call MIC baseline: modal exactly measured fold-train step within each rule call; exact EA and interval-aware EA on the validation fold.
AFT interval-arm fold scores are read from results/a7/sym (same folds). Output: results/a11/fold_level.csv, results/a11/statistics_a11.json"""
import os
for _v in ["OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"]: os.environ.setdefault(_v, "1")
import sys, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E, rules as Ru
from bpdrift.dataset import genotype_tokens
from bpdrift.metrics import binary_metrics, essential_agreement
from bpdrift.mic import step_interval
from a3_traincv import load_task, tname, TASKS
from genus_inference import genus_level

OUT = "results/a11"; os.makedirs(OUT, exist_ok=True)


def hits(rows, drug, skip_point=False, drop=frozenset()):
    keys = Ru.DRUG_KEYS.get(drug, set()); out, toks = [], []
    for g in rows.AMR_genotypes:
        h = 0.0; tt = []
        for t in genotype_tokens(g):
            if skip_point and "=POINT" in t: continue
            sc = Ru.token_subclass(t)
            if sc and keys & set(sc.split("/")):
                tt.append(t)
                if t not in drop: h = 1.0
        out.append(h); toks.append(tt)
    return np.array(out), toks


def bacc(y, p):
    k = ~np.isnan(y)
    return binary_metrics(y[k], p[k])["bacc"] if k.sum() >= 2 and len(np.unique(y[k])) == 2 else np.nan


T = pd.read_csv(TASKS); T = T[T.selected]; rows = []
for r in T.itertuples():
    tr = load_task(r.species, r.drug); task = tname(r.species, r.drug)
    y, _ = E.truth_ns(tr, r.species, r.drug, E.PRIMARY_EDITION)
    s = np.array([step_interval(l, h) for l, h in zip(tr.lo, tr.hi)]).astype(float)
    qc = E.qc_exclude(tr, r.drug, "CLSI", for_ea=True); s[qc] = np.nan
    preg = Ru.ClassRule(drug=r.drug).predict_rows(tr).p_ns_fixed.astype(float)
    sym = pd.read_csv(f"results/a7/sym/{task}.csv"); sym = sym[sym.arm == "interval"].set_index("fold")
    for fold, (a, b) in enumerate(E.inner_folds(tr, 5)):
        if fold not in sym.index: continue
        A, B = tr.iloc[a], tr.iloc[b]; ya, yb = y[a], y[b]
        row = dict(task=task, species=r.species, drug=r.drug, fold=fold, aft_bacc=sym.loc[fold, "bacc"], aft_ea_exact=sym.loc[fold, "ea_exact"],
                   aft_ea_interval=sym.loc[fold, "ea_interval"])
        row["rule_registered"] = bacc(yb, preg[b])
        pa_full, _ = hits(A, r.drug); pa_np, _ = hits(A, r.drug, True)
        pb_full, _ = hits(B, r.drug); pb_np, _ = hits(B, r.drug, True)
        choose_np = bacc(ya, pa_np) > bacc(ya, pa_full)
        row["rule_chosen"] = bacc(yb, pb_np if choose_np else pb_full); row["chose_no_point"] = bool(choose_np)
        _, ta = hits(A, r.drug); cnt = {}
        for tt, yy in zip(ta, ya):
            if np.isnan(yy): continue
            for t in set(tt): cnt.setdefault(t, []).append(yy)
        drop = frozenset(t for t, v in cnt.items() if len(v) >= 5 and np.mean(v) < 0.5)
        pp, _ = hits(B, r.drug, drop=drop); row["rule_pruned"] = bacc(yb, pp); row["n_pruned"] = len(drop)
        sa, sb = s[a], s[b]; ra, rb = preg[a], preg[b]; ex = (sa[:, 0] == sa[:, 1]) & ~np.isnan(sa[:, 0])
        mode = {v: (pd.Series(sa[ex & (ra == v), 0]).mode().iloc[0] if (ex & (ra == v)).any() else (pd.Series(sa[ex, 0]).mode().iloc[0] if ex.any() else 0.0)) for v in (0.0, 1.0)}
        pred = np.where(rb > 0.5, mode[1.0], mode[0.0]); ok = ~np.isnan(sb[:, 0])
        row["callmode_ea_interval"], _ = essential_agreement(pred[ok], sb[ok, 0], sb[ok, 1])
        row["callmode_ea_exact"], _ = essential_agreement(pred[ok], sb[ok, 0], sb[ok, 1], exact_only=True)
        rows.append(row)
    print(task, flush=True)
D = pd.DataFrame(rows); D.to_csv(f"{OUT}/fold_level.csv", index=False)
Tk = D.groupby(["task", "species"]).mean(numeric_only=True).reset_index(); R = {"n_tasks": int(len(Tk))}
for nm, a, b in [("aft_minus_rule_registered", "aft_bacc", "rule_registered"), ("aft_minus_rule_chosen", "aft_bacc", "rule_chosen"),
                 ("aft_minus_rule_pruned", "aft_bacc", "rule_pruned"), ("aft_minus_callmode_ea_exact", "aft_ea_exact", "callmode_ea_exact"),
                 ("aft_minus_callmode_ea_interval", "aft_ea_interval", "callmode_ea_interval")]:
    x = Tk.dropna(subset=[a, b]); o = genus_level((x[a] - x[b]).values, x.species.values)
    R[nm] = dict(g=o["mean_of_genus_means"], lo=o["t_ci95"][0], hi=o["t_ci95"][1], p=o["t_p"], med=o["median_over_tasks"], n=o["n_tasks"], k=o["n_genera"],
                 wins=int(((x[a] - x[b]) > 0).sum()), losses=int(((x[a] - x[b]) < 0).sum()))
R["mean_scores"] = {c: float(Tk[c].mean()) for c in ["aft_bacc", "rule_registered", "rule_chosen", "rule_pruned", "aft_ea_exact", "callmode_ea_exact", "aft_ea_interval", "callmode_ea_interval"]}
json.dump(R, open(f"{OUT}/statistics_a11.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
