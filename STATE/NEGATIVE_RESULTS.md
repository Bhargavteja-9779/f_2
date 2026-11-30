# NEGATIVE RESULTS (ideas that failed and why)

## 2026-11-30T04:42:49Z — C1 as originally framed (pure breakpoint-drift audit + concordance consequences) is too close to prior work
- bioRxiv 2026 10.64898/2026.06.28.734076 already relabels NCBI AST data with current CLSI breakpoints ("up to 19% label swap") as ML preprocessing.
- OSF 2026 preregistration 10.17605/osf.io/aeqy9 ("Two clocks") targets breakpoint-edition and catalogue-version effects on genotype–phenotype discordance (E. coli, K. pneumoniae, NCBI PD, EUCAST editions).
- Frontiers in Microbiology 2025 Opinion 10.3389/fmicb.2025.1674968 raises breakpoint drift as a surveillance confounder (conceptual).
- Lancet Microbe 2025 10.1016/j.lanmic.2025.101183 uses interval regression of AMRFinder determinants on E. coli MICs (single centre).
- Consequence: an audit alone would be a combination of known parts → reframed (DECISIONS D3).

## 2026-11-30 — v1 release: censored likelihood not superior on the primary locked test
- AFT vs censored-as-exact regression: median Δ balanced accuracy +0.000 (Holm p = 0.0625, 26/21 tasks); gains concentrated in right-censored K. pneumoniae / levofloxacin tasks. Supported on the external temporal set only. RQ3 portability supported for EUCAST→CLSI only. Reported unchanged.
## 2026-11-30 — monotone constraints (iteration 1) add no gain on inner CV (−0.0019, p = 0.55); dropped from the method, kept as ablation.
