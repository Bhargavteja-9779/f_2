# DATASETS (F.3)

## D1 — NCBI BioSample antibiograms (phenotype)
- Source: NCBI BioSample records with an `Antibiogram` table (Entrez query `antibiogram[filter]`), retrieved 2026-11-29 via E-utilities (`scripts/get_antibiograms.py`). 43,544 BioSamples; 554,881 antibiogram rows.
- Licence: NCBI data are public; NCBI places no restrictions on use of its databases' data (submitters' data are public by deposition). Cite NCBI BioSample and Pathogen Detection.
- Content per row: antibiotic, deposited S/I/R call, MIC sign + value + units, method, platform, panel/reagent, testing standard (CLSI/EUCAST/NARMS/NCCLS/SFM).
- Known issues: deposited categories reflect the submitter's breakpoint edition (not recorded); MIC values frequently censored; panel ranges vary by laboratory; inconsistent duplicate isolate × drug pairs dropped (1,380).

## D2 — NCBI Pathogen Detection (genotype)
- Pathogen Detection `latest_snps` metadata + SNP-cluster tables for 8 taxgroups (versions: `data/derived/pd_versions.json`), retrieved 2026-11-29/30 (`scripts/get_pd_genotypes.py`). Fields: AMRFinderPlus `AMR_genotypes` (genes + point mutations with tags), `PDS_acc`, AMRFinderPlus version (4.2.5/4.2.7; DB 2025-12-03.1 to 2026-08-07.1).
- Linked to D1 by BioSample accession: 32,041 isolates.

## D3 — Versioned clinical breakpoints
- AMR R package `clinical_breakpoints` (CLSI 2011–2026, EUCAST 2011–2026; GPL-2), pinned commit bcd1d06444fb059aea149820634447d36f69c681. Gap: CLSI Enterobacterales MIC rows only from 2019/2020.

## D4 — AMRFinderPlus reference catalogue
- ReferenceGeneCatalog.txt and AMRProt-mutation.tsv, database 2026-10-29.1 (drug class/subclass for the rule baseline).

## Frozen analysis dataset
- `data/frozen/mic_long_v1.parquet`: one row per isolate × drug with MIC interval [lo, hi] (mg/L), deposited call, standard, submitter group, dates, genotype tokens. 419,410 rows, 30,475 isolates, 8 species; censored share 0.580.
- Authoritative for all analyses (NCBI content changes daily). Checksums in `data/SHA256SUMS`.

## Splits (isolate level, `data/splits/isolate_splits.csv`)

| species                 |   external_temporal |   locked_test |   train |   All |
|:------------------------|--------------------:|--------------:|--------:|------:|
| Acinetobacter baumannii |                  96 |           221 |     824 |  1141 |
| Campylobacter coli      |                  26 |           380 |    1020 |  1426 |
| Campylobacter jejuni    |                 400 |           616 |    1979 |  2995 |
| Escherichia coli        |                1453 |          1965 |    7287 | 10705 |
| Klebsiella pneumoniae   |                 419 |           404 |    1249 |  2072 |
| Pseudomonas aeruginosa  |                 228 |           141 |     401 |   770 |
| Salmonella enterica     |                  37 |          3937 |    5948 |  9922 |
| Staphylococcus aureus   |                 476 |           262 |     706 |  1444 |
| All                     |                3135 |          7926 |   19414 | 30475 |

## Selected tasks (`data/splits/task_selection.csv`): 53 species × drug tasks
Rule (train data only): ≥500 train records, ≥100 locked-test records, ≥3 train submitters, CLSI 2026 MIC breakpoint available, minority category (S vs non-S, CLSI 2026) ≥5% in train.

| species                 | drugs                                                                                                                                                                                                                                                                                                    |
|:------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Acinetobacter baumannii | amikacin, ampicillin-sulbactam, ciprofloxacin, gentamicin, imipenem                                                                                                                                                                                                                                      |
| Campylobacter coli      | ciprofloxacin, erythromycin, tetracycline                                                                                                                                                                                                                                                                |
| Campylobacter jejuni    | ciprofloxacin, tetracycline                                                                                                                                                                                                                                                                              |
| Escherichia coli        | amikacin, amoxicillin-clavulanic acid, ampicillin, aztreonam, cefazolin, cefepime, cefotaxime, cefoxitin, cefpodoxime, ceftazidime, ceftriaxone, chloramphenicol, ciprofloxacin, doxycycline, gentamicin, levofloxacin, piperacillin-tazobactam, tetracycline, tobramycin, trimethoprim-sulfamethoxazole |
| Klebsiella pneumoniae   | amikacin, amoxicillin-clavulanic acid, cefepime, ceftazidime, ceftriaxone, ciprofloxacin, ertapenem, gentamicin, imipenem, levofloxacin, meropenem, piperacillin-tazobactam, tetracycline, tobramycin, trimethoprim-sulfamethoxazole                                                                     |
| Salmonella enterica     | amoxicillin-clavulanic acid, ampicillin, cefoxitin, ceftriaxone, gentamicin, tetracycline                                                                                                                                                                                                                |
| Staphylococcus aureus   | clindamycin, gentamicin                                                                                                                                                                                                                                                                                  |

## Prior benchmark protocols
Prior genome→MIC work used single-programme data with random CV (Nguyen et al. 2018) or LOO CV in one hospital (Lancet Microbe 2025). No public multi-laboratory split exists; this study defines submitter-held-out and temporal splits.
