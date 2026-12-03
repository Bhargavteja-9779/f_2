#!/usr/bin/env python3
"""Diagnostic for the E. coli cefotaxime AFT bAcc of 0.500 at threshold 0.5 (A7 response item).
Reads TRAIN labels and the already-saved A7 isolate predictions (results/a7/isolate_preds.parquet); reads stored test predictions (logged, Deviation D16).
Output: results/a7/ecoli_cefotaxime_diag.json"""
import sys, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import pandas as pd
from a3_determinants import DATA, SPLITS
d = pd.read_parquet(DATA); sp = pd.read_csv(SPLITS)
d = d[(d.species == "Escherichia coli") & (d.drug == "cefotaxime")].merge(sp[["biosample", "split"]], on="biosample")
t = d[d.split == "train"]
out = dict(n_train=int(len(t)), n_train_submitters=int(t.submitter.nunique()),
           train_share_ns=float((t.lo > 1).mean()), train_share_right_censored=float((t.hi == float("inf")).mean()))
from access_log import log_access
log_access("Escherichia_coli__cefotaxime", "aft_xgb", "A7 cefotaxime diagnostic (stored predictions, no refit)")
p = pd.read_parquet("results/a7/isolate_preds.parquet")
q = p[(p.task == "Escherichia_coli__cefotaxime") & (p.method == "aft_xgb")]
for es, g in q.groupby("eval_set"):
    out[es] = dict(n=int(len(g)), p_min=float(g.p.min()), p_median=float(g.p.median()), share_called_ns_t05=float((g.p >= 0.5).mean()),
                   share_ns_v7=float(g.y_v7.mean()))
json.dump(out, open("results/a7/ecoli_cefotaxime_diag.json", "w"), indent=1); print(json.dumps(out, indent=1))
