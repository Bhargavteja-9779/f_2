"""R33 control 5: AMRFinderPlus database-version heterogeneity across splits and its effect on feature vocabularies.
For each species: token prevalence by DB version (isolate level) and tokens that occur in >=2% of isolates of one version
but never in another version with >=50 isolates. Frozen data only."""
import pandas as pd, numpy as np, sys
sys.path.insert(0,"src")
from bpdrift.dataset import genotype_tokens
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
iso = d.drop_duplicates("biosample").merge(s[["biosample","split"]], on="biosample")
iso["toks"] = iso.AMR_genotypes.map(lambda x: set(genotype_tokens(x)))
iso["ntok"] = iso.toks.map(len)
iso["n_point"] = iso.toks.map(lambda t: sum("=POINT" in x for x in t))
iso["n_partial"] = iso.toks.map(lambda t: sum("PARTIAL" in x or "=MISTRANSLATION" in x or "=HMM" in x for x in t))
print(iso.groupby(["species","refgene_db_version"]).agg(n=("biosample","size"), ntok=("ntok","mean"), n_point=("n_point","mean"), n_partial=("n_partial","mean")).round(2).to_string())
for sp, g in iso.groupby("species"):
    vers = [v for v,c in g.refgene_db_version.value_counts().items() if c>=50]
    if len(vers)<2: continue
    prev = {}
    for v in vers:
        h = g[g.refgene_db_version==v]
        vc = pd.Series([t for ts in h.toks for t in ts]).value_counts()/len(h)
        prev[v]=vc
    P = pd.DataFrame(prev).fillna(0)
    excl = P[(P.max(axis=1)>=0.02)&(P.min(axis=1)==0)]
    print(f"\n== {sp}: versions {vers}; tokens >=2% in one version and absent in another: {len(excl)}")
    print(excl.sort_values(excl.columns[0], ascending=False).head(15).round(3).to_string())
