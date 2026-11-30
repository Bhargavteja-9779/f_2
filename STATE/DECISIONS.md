# DECISIONS

## 2026-11-29T21:59:12Z — D1: Target journal = Frontiers in Microbiology
- Alternatives considered: all 25 Q1 Frontiers titles with timeline samples (see journal_selection/journal_comparison.md). Runners-up: Plant Science (3.65; chosen by sibling f_1), Physiology (3.30), Medicine (fails ≤70 d on larger sample, 73 d), AI/Digital Health/Bioinformatics (best fit but medians 70.5–80 d, fail D.2.3).
- Reason: highest weighted score (3.80) among journals passing all hard filters; fastest measured median (57 d, n=361); JIF 5.8, Q1 MICROBIOLOGY; strong computational/genomic sections; different domain from sibling f_1.
- Violated preference: median ≤50 d not met (57 d); no candidate with computational fit met it.

## 2026-11-29T22:03:26Z — D2: Topic (tentative) = C1 breakpoint drift in public AST labels
- Alternatives: 17 candidates in literature/candidates.md; C2 merged into C1; C3 killed by PLoS Biol 2025; C14 rejected (engineering, simpler baseline likely equal); C4/C5/C6/C9 crowded.
- Reason: highest score (32/35); public data large (43.5k antibiograms with raw MICs); CPU-feasible; real gap per searches; strong fit to section Antimicrobials, Resistance and Chemotherapy.
- Condition: abandon if the empirical share of legacy-interpreted MIC records is negligible.
- Breakpoint source: AMR R package clinical_breakpoints (CLSI/EUCAST 2011–2026), pinned commit bcd1d06444fb059aea149820634447d36f69c681.

## 2026-11-30T04:39:46Z — D2b: Empirical condition for C1 satisfied
- Development-stage descriptive check (no models, no test set): 2.6% of 254,990 interpretable MIC-based calls disagree with CLSI/EUCAST 2026; pairs with revised breakpoints 5–48% (K. pneumoniae amikacin 27%, polymyxin B 42%, Campylobacter jejuni ciprofloxacin 48%, A. baumannii tobramycin 16%). Topic retained.
