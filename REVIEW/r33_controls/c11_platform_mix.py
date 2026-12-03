"""R33 control 11: AST platform mix (deposited laboratory_typing_platform, normalised) by species and split (record level).
Frozen data only."""
import pandas as pd, numpy as np, re
d = pd.read_parquet("data/frozen/mic_long_v2.parquet"); s = pd.read_csv("data/splits/isolate_splits.csv")
d = d.merge(s[["biosample","split"]], on="biosample")
def norm(p, m):
    a = (str(p) if p is not None else "").lower(); b = (str(m) if m is not None else "").lower()
    if re.search(r"e-?test|strip|gradient", a+" "+b): return "gradient strip"
    if "agar" in b: return "agar dilution"
    if "sensit" in a: return "Sensititre"
    if "vitek" in a: return "Vitek"
    if "phoenix" in a: return "Phoenix"
    if "microscan" in a: return "MicroScan"
    return "missing/other"
d["platform"] = [norm(p,m) for p,m in zip(d.laboratory_typing_platform.fillna(""), d.laboratory_typing_method_version_or_reagent.fillna(""))]
t = pd.crosstab([d.species, d.split], d.platform, normalize="index").round(2)
print(t.to_string())
