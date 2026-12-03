"""R33 control 1: submitter concentration per species and split; drug-name variants; SXT/combination value scale by platform.
Training/frozen data only; no model evaluation."""
import pandas as pd, numpy as np
d = pd.read_parquet("data/frozen/mic_long_v2.parquet")
s = pd.read_csv("data/splits/isolate_splits.csv")
iso = d.drop_duplicates("biosample")[["biosample","species","submitter","bioproject","PDS_acc","host","laboratory_typing_platform"]].merge(s[["biosample","split"]], on="biosample")
print("== submitter concentration (isolates) ==")
rows=[]
for (sp, sl), g in iso.groupby(["species","split"]):
    vc = g.submitter.value_counts(normalize=True)
    rows.append(dict(species=sp, split=sl, n=len(g), n_sub=len(vc), top=vc.index[0], top_share=round(vc.iloc[0],3), eff_n=round(1/(vc**2).sum(),2)))
print(pd.DataFrame(rows).to_string())
print("\n== drug name variants containing '-' or '/' ==")
for sp,g in d.groupby("species"):
    names = sorted(g.drug.unique())
    sus = [n for n in names if any(k in n for k in ["sulfa","trimeth","tazo","clav","sulb"])]
    print(sp, sus)
