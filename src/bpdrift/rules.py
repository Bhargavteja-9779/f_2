"""Class-level rule baseline: predict non-susceptible if any AMRFinderPlus determinant whose catalogue subclass covers the drug
is present (genes from ReferenceGeneCatalog.txt, point mutations from AMRProt-mutation.tsv, DB 2026-10-29.1).
This mirrors the common 'gene present -> resistant' practice; it is intentionally simple and documented as such."""
from __future__ import annotations
import functools
import numpy as np, pandas as pd
from .models import PredBundle
from .dataset import genotype_tokens

DRUG_KEYS = {
 "ampicillin": {"BETA-LACTAM", "CEPHALOSPORIN", "CARBAPENEM", "AMPICILLIN"},
 "amoxicillin-clavulanic acid": {"CEPHALOSPORIN", "CARBAPENEM"},
 "ampicillin-sulbactam": {"CEPHALOSPORIN", "CARBAPENEM"},
 "piperacillin-tazobactam": {"CEPHALOSPORIN", "CARBAPENEM"},
 **{d: {"CEPHALOSPORIN", "CARBAPENEM", "CEFEPIME"} for d in ["ceftriaxone", "ceftazidime", "cefotaxime", "cefepime", "cefpodoxime", "cefazolin", "cefoxitin", "ceftiofur"]},
 "aztreonam": {"CEPHALOSPORIN", "AZTREONAM"},
 **{d: {"CARBAPENEM"} for d in ["meropenem", "imipenem", "ertapenem"]},
 **{d: {"QUINOLONE", "FLUOROQUINOLONE"} for d in ["ciprofloxacin", "levofloxacin", "nalidixic acid"]},
 "gentamicin": {"GENTAMICIN", "AMINOGLYCOSIDE"}, "amikacin": {"AMIKACIN", "AMINOGLYCOSIDE"}, "tobramycin": {"TOBRAMYCIN", "AMINOGLYCOSIDE"},
 "tetracycline": {"TETRACYCLINE"}, "doxycycline": {"TETRACYCLINE"},
 "trimethoprim-sulfamethoxazole": {"TRIMETHOPRIM"},
 "chloramphenicol": {"CHLORAMPHENICOL", "PHENICOL"},
 "erythromycin": {"ERYTHROMYCIN", "MACROLIDE", "AZITHROMYCIN"}, "azithromycin": {"AZITHROMYCIN", "MACROLIDE"},
 "clindamycin": {"CLINDAMYCIN", "LINCOSAMIDE"},
 # amendment A2: drugs of the fresh confirmation tasks that had no key (rule could never fire)
 "kanamycin": {"KANAMYCIN", "AMINOGLYCOSIDE"}, "oxacillin": {"METHICILLIN"}, "linezolid": {"LINEZOLID", "OXAZOLIDINONE"},
}

# amendment A2: chromosomal/intrinsic determinants that AMRFinderPlus reports in (nearly) every isolate of a species and that do
# not by themselves confer clinical resistance to the drug class they are catalogued under (reviewers R01/R04/R06).
INTRINSIC_FAMILIES = {"blaEC", "blaADC", "blaPDC", "oqxA", "oqxB", "oqxR"}
INTRINSIC_PRODUCT_PATTERNS = ("OXA-51 family", "OXA-50 family")

@functools.lru_cache(maxsize=1)
def subclass_lookup():
    c = pd.read_csv("data/raw/ReferenceGeneCatalog.txt", sep="\t", low_memory=False)
    c = c[c.type == "AMR"]
    d = {}
    for col in ["allele", "gene_family"]:
        for k, v in zip(c[col], c.subclass):
            if isinstance(k, str) and k and k not in d: d[k] = str(v)
    for k, fam, prod in zip(c.allele, c.gene_family, c.product_name.fillna("")):
        if isinstance(k, str) and (fam in INTRINSIC_FAMILIES or any(x in prod for x in INTRINSIC_PRODUCT_PATTERNS)): d[k] = "INTRINSIC"
    for fam in INTRINSIC_FAMILIES: d[fam] = "INTRINSIC"
    m = pd.read_csv("data/raw/AMRProt-mutation.tsv", sep="\t")
    for k, v in zip(m.standard_mutation_symbol, m.subclass): d.setdefault(str(k), str(v))
    for k, v in zip(m.reported_mutation_symbol, m.subclass): d.setdefault(str(k), str(v))
    return d

def token_subclass(tok: str):
    base = tok.split("=")[0]
    sc = subclass_lookup().get(base)
    if sc is None and base.startswith("blaEC"): return "INTRINSIC"
    return sc

class ClassRule:
    name = "amrfinder_rule"
    def __init__(self, seed=0, drug=None): self.p = dict(seed=seed); self.drug = drug
    def fit(self, X, rows): return self
    def predict_rows(self, rows):
        keys = DRUG_KEYS.get(self.drug, set())
        out = []
        for g in rows.AMR_genotypes:
            hit = 0.0
            for t in genotype_tokens(g):
                sc = token_subclass(t)
                if sc and keys & set(sc.split("/")): hit = 1.0; break
            out.append(hit)
        return PredBundle(step=np.full(len(rows), np.nan), p_ns_fixed=np.array(out))
