#!/usr/bin/env python3
"""A7/W4 reporting (R33-4, R33-8): testing standard and platform mix by split, and number of submitter groups per genus in each test set,
over the 53 main tasks' records. TRAIN/locked/external descriptive only (no predictions). Output: results/a7/method_mix.json"""
import json
import pandas as pd
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
t = pd.read_csv("data/splits/task_selection.csv").query("selected"); keep = set(zip(t.species, t.drug))
d = d[[(a, b) in keep for a, b in zip(d.species, d.drug)]].merge(s[["biosample", "split"]], on="biosample")
plat = d.laboratory_typing_platform.fillna("").str.lower()
d["auto"] = plat.str.contains("vitek|phoenix|microscan")
d["eucast_std"] = d.standard.fillna("").str.upper().str.contains("EUCAST")
d["genus"] = d.species.str.split().str[0]
out = {"by_split": {sp: dict(n=int(len(g)), share_automated=float(g.auto.mean()), share_eucast_standard=float(g.eucast_std.mean())) for sp, g in d.groupby("split")}}
out["submitters_by_genus"] = {f"{sp}@{gen}": int(g.submitter.nunique()) for (sp, gen), g in d[d.split != "train"].groupby(["split", "genus"])}
out["eucast_share_by_genus_external"] = {gen: float(g.eucast_std.mean()) for gen, g in d[d.split == "external_temporal"].groupby("genus")}
g = pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc", "amrfinder_analysis_type"]).rename(columns={"biosample_acc": "biosample"})
x = pd.read_csv("data/splits/isolate_splits.csv").merge(g, on="biosample"); x["nuc"] = x.amrfinder_analysis_type.astype(str).str.upper().eq("NUCLEOTIDE")
out["nucleotide_only"] = {f"{a}@{b}": float(v) for (a, b), v in x.groupby(["species", "split"]).nuc.mean().items()}   # R49-6
json.dump(out, open("results/a7/method_mix.json", "w"), indent=1); print(json.dumps(out, indent=1))
