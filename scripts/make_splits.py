#!/usr/bin/env python3
"""Isolate-level splits and task selection (pre-registration-defining; uses no model outputs).
- external_temporal: submission_date >= 2025-01-01 (never used for any decision)
- locked_test: submitter groups held out from the pre-2025 pool (~20% of each species' isolates; seed 20261130)
- train: remaining pre-2025 isolates (inner CV = GroupKFold by submitter)
Task selection uses TRAIN records only (plus test-set availability counts)."""
import sys, json, random; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift.breakpoints import lookup
from bpdrift.interpret import categorise
SEED = 20261130; CUT = "2025-01-01"
d = pd.read_parquet("data/interim/mic_long.parquet")
iso = d.drop_duplicates("biosample")[["biosample", "species", "submitter", "submission_date", "PDS_acc"]].copy()
iso["split"] = np.where(pd.to_datetime(iso.submission_date, errors="coerce") >= pd.Timestamp(CUT), "external_temporal", "dev")
rng = random.Random(SEED)
for sp, g in iso[iso.split == "dev"].groupby("species"):
    n = len(g); counts = g.submitter.value_counts()
    groups = sorted(counts.index); rng.shuffle(groups)
    taken = 0
    for grp in groups:
        if taken >= 0.2 * n: break
        if counts[grp] > 0.5 * n: continue
        iso.loc[(iso.species == sp) & (iso.split == "dev") & (iso.submitter == grp), "split"] = "locked_test"
        taken += counts[grp]
iso.loc[iso.split == "dev", "split"] = "train"
train_clusters = set(iso[(iso.split == "train") & iso.PDS_acc.notna()].PDS_acc)
iso["cluster_in_train"] = iso.PDS_acc.isin(train_clusters) & (iso.split != "train")
iso.sort_values("biosample")[["biosample", "species", "submitter", "split", "cluster_in_train"]].to_csv("data/splits/isolate_splits.csv", index=False)
print(pd.crosstab(iso.species, iso.split, margins=True).to_string())
# task selection
d = d.merge(iso[["biosample", "split"]], on="biosample")
rows = []
for (sp, drug), g in d.groupby(["species", "drug"]):
    tr = g[g.split == "train"]; te = g[g.split == "locked_test"]
    bp = lookup(sp, drug, "CLSI 2026")
    if bp is None: continue
    cats = [categorise(l, h, bp["S"], bp["R"], "CLSI 2026") for l, h in zip(tr.lo, tr.hi)]
    cats = pd.Series(cats); det = cats[cats.isin(["S", "I", "R"])]
    minority = min((det == "S").mean(), (det != "S").mean()) if len(det) else 0
    ok = len(tr) >= 500 and len(te) >= 100 and tr.submitter.nunique() >= 3 and minority >= 0.05
    rows.append(dict(species=sp, drug=drug, n_train=len(tr), n_locked_test=len(te), n_external=int((g.split == "external_temporal").sum()),
                     train_submitters=tr.submitter.nunique(), clsi2026_S=bp["S"], clsi2026_R=bp["R"], minority_share_train=round(minority, 3), selected=ok))
t = pd.DataFrame(rows).sort_values(["selected", "n_train"], ascending=False)
t.to_csv("data/splits/task_selection.csv", index=False)
print(t[t.selected].to_string(index=False)); print("selected tasks:", int(t.selected.sum()))
