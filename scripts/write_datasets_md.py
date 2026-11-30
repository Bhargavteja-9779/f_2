#!/usr/bin/env python3
"""Generate data/DATASETS.md from the frozen dataset, splits and task table."""
import pandas as pd
d=pd.read_parquet("data/frozen/mic_long_v1.parquet"); sp=pd.read_csv("data/splits/isolate_splits.csv")
t=pd.read_csv("data/splits/task_selection.csv"); sel=t[t.selected]
cens=d.measurement_sign.isin(["<=","<",">",">="]).mean()
L=["# DATASETS (F.3)","","## D1 — NCBI BioSample antibiograms (phenotype)","- Source: NCBI BioSample records with an `Antibiogram` table (Entrez query `antibiogram[filter]`), retrieved 2026-11-29 via E-utilities (`scripts/get_antibiograms.py`). 43,544 BioSamples; 554,881 antibiogram rows.",
"- Licence: NCBI data are public; NCBI places no restrictions on use of its databases' data (submitters' data are public by deposition). Cite NCBI BioSample and Pathogen Detection.",
"- Content per row: antibiotic, deposited S/I/R call, MIC sign + value + units, method, platform, panel/reagent, testing standard (CLSI/EUCAST/NARMS/NCCLS/SFM).",
"- Known issues: deposited categories reflect the submitter's breakpoint edition (not recorded); MIC values frequently censored; panel ranges vary by laboratory; inconsistent duplicate isolate × drug pairs dropped (1,380).",
"","## D2 — NCBI Pathogen Detection (genotype)","- Pathogen Detection `latest_snps` metadata + SNP-cluster tables for 8 taxgroups (versions: `data/derived/pd_versions.json`), retrieved 2026-11-29/30 (`scripts/get_pd_genotypes.py`). Fields: AMRFinderPlus `AMR_genotypes` (genes + point mutations with tags), `PDS_acc`, AMRFinderPlus version (4.2.5/4.2.7; DB 2025-12-03.1 to 2026-08-07.1).",
"- Linked to D1 by BioSample accession: 32,041 isolates.","",
"## D3 — Versioned clinical breakpoints","- AMR R package `clinical_breakpoints` (CLSI 2011–2026, EUCAST 2011–2026; GPL-2), pinned commit bcd1d06444fb059aea149820634447d36f69c681. Gap: CLSI Enterobacterales MIC rows only from 2019/2020.","",
"## D4 — AMRFinderPlus reference catalogue","- ReferenceGeneCatalog.txt and AMRProt-mutation.tsv, database 2026-10-29.1 (drug class/subclass for the rule baseline).","",
"## Frozen analysis dataset",f"- `data/frozen/mic_long_v1.parquet`: one row per isolate × drug with MIC interval [lo, hi] (mg/L), deposited call, standard, submitter group, dates, genotype tokens. {len(d):,} rows, {d.biosample.nunique():,} isolates, 8 species; censored share {cens:.3f}.",
"- Authoritative for all analyses (NCBI content changes daily). Checksums in `data/SHA256SUMS`.","",
"## Splits (isolate level, `data/splits/isolate_splits.csv`)","",pd.crosstab(sp.species,sp.split,margins=True).to_markdown(),"",
f"## Selected tasks (`data/splits/task_selection.csv`): {len(sel)} species × drug tasks","Rule (train data only): ≥500 train records, ≥100 locked-test records, ≥3 train submitters, CLSI 2026 MIC breakpoint available, minority category (S vs non-S, CLSI 2026) ≥5% in train.","",
sel.groupby("species").drug.apply(lambda x: ", ".join(sorted(x))).to_frame("drugs").to_markdown(),"",
"## Prior benchmark protocols","Prior genome→MIC work used single-programme data with random CV (Nguyen et al. 2018) or LOO CV in one hospital (Lancet Microbe 2025). No public multi-laboratory split exists; this study defines submitter-held-out and temporal splits."]
open("data/DATASETS.md","w").write("\n".join(L)+"\n"); print("ok")
