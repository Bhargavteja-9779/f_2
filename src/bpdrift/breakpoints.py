"""Lookup of versioned clinical MIC breakpoints from the AMR R package `clinical_breakpoints` table."""
from __future__ import annotations
import re, functools
import pandas as pd

AMR_DIR = "data/raw/amr_pkg"

def _norm_drug(s: str) -> str:
    s = str(s).lower().strip()
    s = s.replace("/", "-").replace(" + ", "-").replace("+", "-")
    s = re.sub(r"\s*-\s*", "-", s)
    s = re.sub(r"\s+", " ", s)
    return s

@functools.lru_cache(maxsize=1)
def tables(amr_dir: str = AMR_DIR):
    cb = pd.read_csv(f"{amr_dir}/clinical_breakpoints.txt", sep="\t")
    mo = pd.read_csv(f"{amr_dir}/microorganisms.txt", sep="\t", low_memory=False,
                     usecols=["mo", "fullname", "status", "kingdom", "phylum", "class", "order", "family", "genus", "species", "subspecies", "rank"])
    ab = pd.read_csv(f"{amr_dir}/antimicrobials.txt", sep="\t")
    return cb, mo, ab

@functools.lru_cache(maxsize=None)
def drug_code(name: str) -> str | None:
    """Map an NCBI antibiogram antibiotic name to an AMR package antimicrobial code."""
    _, _, ab = tables()
    n = _norm_drug(name)
    names = {_norm_drug(x): c for x, c in zip(ab["name"], ab["ab"])}
    if n in names:
        return names[n]
    # synonyms / reversed combination order
    parts = n.split("-")
    if len(parts) == 2 and f"{parts[1]}-{parts[0]}" in names:
        return names[f"{parts[1]}-{parts[0]}"]
    for x, c in zip(ab["synonyms"].fillna(""), ab["ab"]):
        if n in {_norm_drug(y) for y in str(x).split(",")}:
            return c
    return None

@functools.lru_cache(maxsize=None)
def lineage_codes(organism: str) -> tuple[str, ...]:
    """Candidate AMR mo codes for an organism name: species (and subspecies), genus, family, order levels."""
    _, mo, _ = tables()
    words = str(organism).replace("subsp.", "").split()
    if len(words) < 1:
        return tuple()
    genus = words[0]; species = words[1] if len(words) > 1 else None
    m = mo[(mo.genus == genus) & (mo["rank"].isin(["species", "subspecies", "genus"]))]
    codes = []
    if species:
        sp = m[(m.species == species) & (m["rank"] == "species")]
        codes += sp.mo.tolist()
        if len(words) > 2:
            ss = m[(m.species == species) & (m.subspecies.isin(words[2:])) & (m["rank"] == "subspecies")]
            codes = ss.mo.tolist() + codes
    g = m[m["rank"] == "genus"]
    codes += g.mo.tolist()
    if len(g):
        fam, order = g.iloc[0]["family"], g.iloc[0]["order"]
        famrow = mo[(mo["rank"] == "family") & (mo.fullname == fam)]
        ordrow = mo[(mo["rank"] == "order") & (mo.fullname == order)]
        codes += famrow.mo.tolist() + ordrow.mo.tolist()
    return tuple(dict.fromkeys(codes))

def lookup(organism: str, drug: str, guideline: str, site=None) -> dict | None:
    """Most specific systemic (non-UTI, no special site) human MIC breakpoint for organism × drug × guideline edition."""
    cb, _, _ = tables()
    code = drug_code(drug)
    if code is None:
        return None
    codes = lineage_codes(organism)
    if not codes:
        return None
    sub = cb[(cb.guideline == guideline) & (cb.ab == code) & (cb.method == "MIC") & (cb.type == "human") & (cb.mo.isin(codes))]
    if site is None:
        # A2 fix: systemic breakpoints are also stored with site 'Non-meningitis' / 'Intravenous' (EUCAST); keep those,
        # preferring rows without a site, then non-meningitis, then intravenous; never meningitis/UTI/oral/screen rows.
        pref = {None: 0, "Non-meningitis": 1, "Non-meningitis, Non-endocarditis": 1, "Non-endocarditis": 1, "Non-pneumonia": 1,
                "Intravenous": 2, "Intravenous, Non-meningitis": 2}
        site_key = sub.site.fillna("")
        pref[""] = pref.pop(None)
        sub = sub[site_key.isin(list(pref)) & (~sub.uti.astype(bool))].copy()
        sub["_pref"] = sub.site.fillna("").map(pref)
        sub = sub.sort_values(["_pref", "rank_index"])
    sub = sub.dropna(subset=["breakpoint_S", "breakpoint_R"])
    if sub.empty:
        return None
    r = sub.iloc[0] if "_pref" in sub else sub.sort_values("rank_index").iloc[0]
    return dict(guideline=guideline, ab=code, mo=r.mo, rank_index=r.rank_index, S=float(r.breakpoint_S), R=float(r.breakpoint_R), is_SDD=bool(r.is_SDD))
