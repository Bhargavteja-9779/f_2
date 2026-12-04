#!/usr/bin/env python3
"""Amendment A10 X5: archive-wide prevalence of D_min < 0.10 among species-drug pairs (>=100 records, CLSI 2026 breakpoint), NCBI (all splits)
and EBI. Descriptive; no model or outcome. Output results/a10/prevalence.csv, results/a10/prevalence.json."""
import sys, json
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E

out = []
for arch, path in (("NCBI", "data/frozen/mic_long_v2.parquet"), ("EBI", "data/ebi/ebi_long.parquet")):
    d = pd.read_parquet(path)
    for (sp, dr), t in d.groupby(["species", "drug"]):
        if len(t) < 100: continue
        t = t.reset_index(drop=True)
        try: y, bp = E.truth_ns(t, sp, dr, "CLSI 2026")
        except Exception: continue
        if bp is None: continue
        ex = (t.lo == t.hi).values; ok = ~np.isnan(y); ye = y[ex & ok]
        dmin = float(min(ye.mean(), 1 - ye.mean())) if len(ye) else 0.0
        out.append(dict(archive=arch, species=sp, drug=dr, n=len(t), censored_share=float((~ex).mean()), n_exact_cat=int(len(ye)),
                        ns_share_all=float(np.nanmean(y)) if ok.any() else np.nan, D_min=dmin))
P = pd.DataFrame(out); P.to_csv("results/a10/prevalence.csv", index=False)
S = {}
for a, g in P.groupby("archive"):
    r = g.D_min < 0.10; both = g[(g.ns_share_all >= 0.10) & (g.ns_share_all <= 0.90)]; rb = both.D_min < 0.10
    S[a] = dict(n_pairs=int(len(g)), n_records=int(g.n.sum()), share_pairs_at_risk=float(r.mean()), share_records_at_risk=float(g.n[r].sum() / g.n.sum()),
                n_pairs_balanced=int(len(both)), share_balanced_pairs_at_risk=float(rb.mean()), median_censored_share=float(g.censored_share.median()),
                n_species=int(g.species.nunique()), n_drugs=int(g.drug.nunique()))
json.dump(S, open("results/a10/prevalence.json", "w"), indent=1); print(json.dumps(S, indent=1))
