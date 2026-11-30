"""Construction of the isolate × drug MIC dataset from public NCBI data.
Inputs: data/interim/antibiograms_long.parquet, data/interim/biosamples.parquet (scripts/get_antibiograms.py),
        data/derived/pd_genotypes.csv.gz (scripts/get_pd_genotypes.py).
Output: data/interim/mic_long.parquet (one row per isolate × drug, MIC interval in mg/L) and features."""
from __future__ import annotations
import re, math, yaml
import numpy as np, pandas as pd
from .interpret import parse_mic, norm_pheno

SPECIES = ["Escherichia coli", "Salmonella enterica", "Klebsiella pneumoniae", "Acinetobacter baumannii",
           "Pseudomonas aeruginosa", "Campylobacter jejuni", "Campylobacter coli", "Staphylococcus aureus"]

def submitter_group(owner: str, rules) -> str:
    o = (owner or "").strip()
    for pat, grp in rules:
        if re.search(pat, o, flags=re.I):
            return grp
    o = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", o.lower().replace("&", " and "))).strip()
    return o if o else "unknown"

def build_mic_long(cfg_map="config/submitter_map.yaml") -> pd.DataFrame:
    rules = yaml.safe_load(open(cfg_map))
    a = pd.read_parquet("data/interim/antibiograms_long.parquet")
    s = pd.read_parquet("data/interim/biosamples.parquet")
    g = pd.read_csv("data/derived/pd_genotypes.csv.gz", usecols=["biosample_acc", "scientific_name", "PDS_acc", "AMR_genotypes", "amrfinder_version", "refgene_db_version", "collection_date"])
    g = g.drop_duplicates("biosample_acc")
    a = a[a.laboratory_typing_method == "MIC"].copy()
    a["units_ok"] = a.measurement_units.fillna("mg/L").str.lower().isin(["mg/l", "ug/ml", "µg/ml", "mg/liter"])
    a = a[a.units_ok]
    a["standard"] = a.testing_standard.replace({"NARMS": "CLSI", "NCCLS": "CLSI"})
    iv = [parse_mic(v, sg) for v, sg in zip(a.measurement, a.measurement_sign)]
    a["lo"] = [x[0] if x else np.nan for x in iv]; a["hi"] = [x[1] if x else np.nan for x in iv]
    a = a.dropna(subset=["lo", "hi"])
    a["deposited"] = a.resistance_phenotype.map(norm_pheno)
    a["drug"] = a.antibiotic.str.lower().str.strip()
    a = a.merge(s[["biosample", "organism", "owner", "submission_date", "bioproject", "geo_loc_name", "isolation_source", "host"]], on="biosample")
    a = a.merge(g, left_on="biosample", right_on="biosample_acc", how="inner")
    a["species"] = a.organism.str.replace(r"\s+subsp\..*$", "", regex=True).str.split().str[:2].str.join(" ")
    a = a[a.species.isin(SPECIES)]
    a["submitter"] = [submitter_group(o, rules) for o in a.owner]
    a["sub_year"] = pd.to_datetime(a.submission_date, errors="coerce").dt.year
    # duplicates isolate × drug: keep if identical interval, else drop all (inconsistent)
    key = ["biosample", "drug"]
    agg = a.groupby(key).agg(n=("lo", "size"), nlo=("lo", "nunique"), nhi=("hi", "nunique"))
    bad = agg[(agg.nlo > 1) | (agg.nhi > 1)].index
    a = a.set_index(key).drop(index=bad, errors="ignore").reset_index().drop_duplicates(key)
    cols = ["biosample", "species", "drug", "lo", "hi", "measurement_sign", "measurement", "deposited", "standard", "submitter", "owner",
            "bioproject", "submission_date", "sub_year", "PDS_acc", "AMR_genotypes", "amrfinder_version", "refgene_db_version", "geo_loc_name", "isolation_source", "host",
            "laboratory_typing_platform", "laboratory_typing_method_version_or_reagent"]
    out = a[cols].reset_index(drop=True)
    out.attrs["n_dropped_inconsistent_duplicates"] = int(len(bad))
    return out

def genotype_tokens(s) -> list[str]:
    if s is None or (isinstance(s, float) and math.isnan(s)) or s is pd.NA:
        return []
    return [t.strip() for t in str(s).strip('"').split(",") if t.strip()]

def feature_matrix(df: pd.DataFrame, vocab: list[str] | None = None, min_count: int = 5):
    """Binary presence/absence of AMRFinderPlus determinants (tokens incl. =POINT/=PARTIAL tags) + n_amr.
    Vocabulary must be fitted on training rows only (pass vocab for val/test)."""
    toks = df.AMR_genotypes.map(genotype_tokens)
    if vocab is not None and vocab and vocab[-1] == "__n_amr_tokens":
        vocab = vocab[:-1]
    if vocab is None:
        vc = pd.Series([t for ts in toks for t in set(ts)]).value_counts()
        vocab = sorted(vc[vc >= min_count].index.tolist())
    idx = {t: i for i, t in enumerate(vocab)}
    X = np.zeros((len(df), len(vocab) + 1), dtype=np.float32)
    for r, ts in enumerate(toks):
        for t in ts:
            j = idx.get(t)
            if j is not None:
                X[r, j] = 1.0
        X[r, -1] = len(ts)
    return X, vocab + ["__n_amr_tokens"]
