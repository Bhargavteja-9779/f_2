#!/usr/bin/env python3
"""Amendment A8: build the independent EBI AMR Portal external set in the frozen NCBI record format.
Input: data/ebi/phenotype.parquet, data/ebi/genotype.parquet (release 2026-07; md5 in data/ebi/CHECKSUMS).
Rules (experiments/PREREGISTRATION.md, A8): MIC in mg/L (not disk diffusion), main-task species-drug pairs, parse as NCBI (parse_mic),
off-series QC 0.15 log2 units, isolate x drug duplicates with conflicting intervals dropped, independence = BioSample not in
data/frozen/mic_long_v2.parquet and record not sourced from NCBI antibiograms/NDARO (stand-in for the raw NCBI pull, which is not kept),
genotype tokens mapped to the NCBI Pathogen Detection format; isolates without genotype rows excluded.
Output: data/ebi/ebi_long.parquet, results/a8/build_summary.json. No model is fitted and no outcome is scored here."""
import sys, json, os
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift.interpret import parse_mic, norm_pheno

SUFFIX = {"EXACTP": "", "BLASTP": "", "ALLELEP": "", "POINTP": "=POINT", "PARTIALP": "=PARTIAL",
          "PARTIAL_CONTIG_ENDP": "=PARTIAL_END_OF_CONTIG", "INTERNAL_STOP": "=MISTRANSLATION", "HMM": "=HMM"}
os.makedirs("results/a8", exist_ok=True); S = {}
tasks = pd.read_csv("data/splits/task_selection.csv"); tasks = tasks[tasks.selected]
pairs = set(zip(tasks.species, tasks.drug))
p = pd.read_parquet("data/ebi/phenotype.parquet")
S["n_rows_raw"] = int(len(p))
p = p[p.measurement_units.astype(str).str.lower().isin(["mg/l", "ug/ml", "µg/ml"]) & (p.laboratory_typing_method.fillna("") != "disk diffusion")].copy()
p["drug"] = p.antibiotic_name.astype(str).str.lower().str.strip()
p["species"] = p.species.astype(str).str.replace(r"\s+subsp\..*$", "", regex=True)
p = p[[ (s, d) in pairs for s, d in zip(p.species, p.drug)]].copy()
S["n_rows_task_pairs_mic"] = int(len(p))
nb = set(pd.read_parquet("data/frozen/mic_long_v2.parquet", columns=["biosample"]).biosample)
src_ncbi = p.database.fillna("").str.contains("NCBI_antibiogram|NDARO")
in_frozen = p.BioSample_ID.isin(nb) | p.BioSample_ID.isna()
S["excluded_in_frozen_ncbi"] = int(in_frozen.sum()); S["excluded_sourced_from_ncbi"] = int((src_ncbi & ~in_frozen).sum())
p = p[~in_frozen & ~src_ncbi].copy()
sign = p.measurement_sign.replace({"==": "=", ">,<": None})
iv = [parse_mic(v, sg) if sg is not None else None for v, sg in zip(p.measurement, sign)]
p["lo"] = [x[0] if x else np.nan for x in iv]; p["hi"] = [x[1] if x else np.nan for x in iv]
p["measurement_sign"] = sign
p = p.dropna(subset=["lo", "hi"])
v = np.where(p.lo > 0, p.lo, p.hi).astype(float); l = np.log2(v); off = np.abs(l - np.round(l)) > 0.15
S["removed_off_series"] = int(off.sum()); p = p[~off]
key = ["BioSample_ID", "drug"]
agg = p.groupby(key).agg(nlo=("lo", "nunique"), nhi=("hi", "nunique"))
bad = agg[(agg.nlo > 1) | (agg.nhi > 1)].index
S["dropped_conflicting_duplicates"] = int(len(bad))
p = p.set_index(key).drop(index=bad, errors="ignore").reset_index().drop_duplicates(key)
g = pd.read_parquet("data/ebi/genotype.parquet", columns=["BioSample_ID", "amr_element_symbol", "amrfinderplus_method", "annotation_tool_version"])
g = g[g.BioSample_ID.isin(set(p.BioSample_ID))]
g["tok"] = g.amr_element_symbol.astype(str) + g.amrfinderplus_method.map(SUFFIX).fillna("")
geno = g.groupby("BioSample_ID").tok.apply(lambda s: ",".join(sorted(set(s))))
S["isolates_without_genotype"] = int((~p.BioSample_ID.isin(geno.index)).sum())
p = p[p.BioSample_ID.isin(geno.index)].copy()
p["AMR_genotypes"] = p.BioSample_ID.map(geno)
p["deposited"] = p.resistance_phenotype.map(norm_pheno)
p["standard"] = p.ast_standard.fillna("unknown")
p["submitter"] = "EBI:" + p.database.fillna("unknown").astype(str)
out = p.rename(columns={"BioSample_ID": "biosample", "platform": "laboratory_typing_platform"})[
    ["biosample", "species", "drug", "lo", "hi", "measurement_sign", "measurement", "deposited", "standard", "submitter", "database",
     "collection_year", "country", "host", "isolation_source", "laboratory_typing_platform", "laboratory_typing_method", "AMR_genotypes"]].reset_index(drop=True)
out["laboratory_typing_method_version_or_reagent"] = ""
out.to_parquet("data/ebi/ebi_long.parquet", index=False)
S.update(n_records=int(len(out)), n_isolates=int(out.biosample.nunique()),
         per_task=out.groupby(["species", "drug"]).size().rename("n").reset_index().assign(task=lambda x: x.species.str.replace(" ", "_") + "__" + x.drug.str.replace(" ", "_")).set_index("task").n.to_dict(),
         by_database=out.drop_duplicates("biosample").database.value_counts().to_dict(),
         censored_share=float(((out.lo <= 0) | ~np.isfinite(out.hi)).mean()),
         annotation_versions=g.drop_duplicates("BioSample_ID").annotation_tool_version.value_counts().to_dict())
json.dump(S, open("results/a8/build_summary.json", "w"), indent=1, default=int)
print(json.dumps({k: v for k, v in S.items() if k != "per_task"}, indent=1)); print(len(S["per_task"]), "task pairs present")
