"""R33 control 8: collection year (NCBI Pathogen Detection collection_date) of training, locked-test and external isolates,
to test the claim that the external set probes temporal change. Frozen data + committed genotype metadata only."""
import pandas as pd, numpy as np
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
g = pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc","collection_date"]).drop_duplicates("biosample_acc")
iso = d.drop_duplicates("biosample")[["biosample","species","sub_year"]].merge(s[["biosample","split"]], on="biosample").merge(g, left_on="biosample", right_on="biosample_acc", how="left")
iso["cyear"] = pd.to_numeric(iso.collection_date.astype(str).str[:4], errors="coerce")
print("missing collection year by split:", iso.groupby("split").cyear.apply(lambda x: round(x.isna().mean(),3)).to_dict())
print(iso.groupby(["species","split"]).cyear.describe(percentiles=[.1,.5,.9])[["count","10%","50%","90%"]].to_string())
tr_max = iso[iso.split=="train"].groupby("species").cyear.quantile(0.9)
e = iso[iso.split=="external_temporal"].copy()
e["within_train_range"] = e.cyear <= e.species.map(tr_max)
print("\nexternal isolates collected no later than the training 90th percentile collection year:", round(e.within_train_range.mean(),3), "of", e.cyear.notna().sum())
print("external collection year <=2022:", round((e.cyear<=2022).mean(),3), "; >=2025:", round((e.cyear>=2025).mean(),3))
l = iso[iso.split=="locked_test"]; t = iso[iso.split=="train"]
print("median collection year train/locked/external:", t.cyear.median(), l.cyear.median(), e.cyear.median())
print("lag submission-collection (years), external median:", (e.sub_year - e.cyear).median())
