#!/usr/bin/env python3
"""Review cycle 5 (R49-5, R49-6): training-data label selection and genotyping-pipeline shift between splits.
Uses TRAIN labels only for label shares; split-level metadata (AMRFinderPlus software and database versions) for all splits; no test labels or predictions.
Output: results/a7/c5_data_audit.json
  indeterminate - per main task: share of TRAIN records without a CLSI 2026 category (corrected truth), NS share among categorised train
                  records and NS share of the deposited categories of the uncategorised records; summary over tasks
  pipeline      - per species and split: share of isolates genotyped with AMRFinderPlus 4.2.5 and with the modal database version"""
import sys, json
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import numpy as np, pandas as pd
from bpdrift import experiment as E

d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); sp = pd.read_csv("data/splits/isolate_splits.csv")
d = d.merge(sp[["biosample", "split"]], on="biosample"); ts = pd.read_csv("results/tasks.csv") if False else None
from a3_traincv import TASKS
T = pd.read_csv(TASKS); T = T[T.selected]
rows = []
for r in T.itertuples():
    x = d[(d.species == r.species) & (d.drug == r.drug) & (d.split == "train")].reset_index(drop=True)
    y, _ = E.truth_ns(x, r.species, r.drug, "CLSI 2026")
    und = np.isnan(y); dep = x.deposited.fillna("").str.lower()
    dep_ns = x.deposited.isin(["R", "I", "NS", "SDD"])[und]; dep_ns = dep_ns[x.deposited[und].isin(["S", "R", "I", "NS", "SDD"])]
    rows.append(dict(task=f"{r.species}__{r.drug}", n_train=len(x), share_uncategorised=float(und.mean()),
                     ns_share_categorised=float(np.nanmean(y)) if (~und).any() else None,
                     deposited_ns_share_uncategorised=float(dep_ns.mean()) if und.any() else None))
I = pd.DataFrame(rows).sort_values("share_uncategorised", ascending=False)
R = dict(indeterminate=dict(median=float(I.share_uncategorised.median()), n_ge_30=int((I.share_uncategorised >= 0.3).sum()), n_tasks=len(I),
                            top=I.head(6).to_dict("records")))
g = d.drop_duplicates("biosample")
top_db = g.refgene_db_version.mode().iloc[0]
P = {}
for (s, spl), x in g.groupby(["species", "split"]):
    P.setdefault(s, {})[spl] = dict(n=int(len(x)), amrfinder_4_2_5=float((x.amrfinder_version == "4.2.5").mean()), modal_db=float((x.refgene_db_version == top_db).mean()))
R["pipeline"] = dict(modal_db=str(top_db), by_species=P,
                     overall={spl: dict(amrfinder_4_2_5=float((x.amrfinder_version == "4.2.5").mean()), modal_db=float((x.refgene_db_version == top_db).mean()))
                              for spl, x in g.groupby("split")})
ns = []
for r in T.itertuples():
    x = d[(d.species == r.species) & (d.drug == r.drug) & (d.split == "train")]; ns.append(x.submitter.nunique())
ns = np.array(ns); R["folds"] = dict(n_tasks_lt5_submitters=int((ns < 5).sum()), min_submitters=int(ns.min()), n_tasks=int(len(ns)))
json.dump(R, open("results/a7/c5_data_audit.json", "w"), indent=1, default=float)
print(json.dumps(R["indeterminate"], indent=1, default=float)[:1500]); print(json.dumps(R["pipeline"]["overall"], indent=1))
