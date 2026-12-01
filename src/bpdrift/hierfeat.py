"""Catalogue-hierarchical features (novelty iteration 1, E.6.5 / PREREGISTRATION amendment A1).
Each AMRFinderPlus token contributes at four levels: exact allele/mutation, gene family (catalogue gene_family, or the
gene of a point mutation), subclass and class. Unseen alleles in new laboratories still activate family/subclass/class
features. Also returns the indices of drug-relevant features (subclass covers the drug) for monotone constraints."""
from __future__ import annotations
import functools
import numpy as np, pandas as pd
from .dataset import genotype_tokens
from .rules import DRUG_KEYS, token_subclass

@functools.lru_cache(maxsize=1)
def catalogue():
    c = pd.read_csv("data/raw/ReferenceGeneCatalog.txt", sep="\t", low_memory=False); c = c[c.type == "AMR"]
    m = pd.read_csv("data/raw/AMRProt-mutation.tsv", sep="\t")
    info = {}
    for col in ["allele", "gene_family"]:
        for a, fam, sc, cl in zip(c[col], c.gene_family, c.subclass, c["class"]):
            if isinstance(a, str) and a and a not in info: info[a] = (str(fam), str(sc), str(cl))
    for sym, sc, cl in zip(m.standard_mutation_symbol, m.subclass, m["class"]):
        info.setdefault(str(sym), (str(sym).split("_")[0] + "_mut", str(sc), str(cl)))
    return info

def token_levels(tok: str):
    base = tok.split("=")[0]; info = catalogue().get(base)
    if info is None:
        fam = base.split("_")[0] + ("_mut" if "=POINT" in tok else "")
        return [f"A:{tok}", f"F:{fam}"], None
    fam, sc, cl = info
    return [f"A:{tok}", f"F:{fam}"] + [f"S:{s}" for s in sc.split("/")] + [f"C:{c}" for c in cl.split("/")], sc

def hier_matrix(df: pd.DataFrame, drug: str, vocab=None, min_count=5):
    keys = DRUG_KEYS.get(drug, set())
    rows = []; relevant_levels = set()
    for s in df.AMR_genotypes:
        feats = {}; rel = 0
        for t in genotype_tokens(s):
            lv, sc = token_levels(t)
            for f in lv: feats[f] = feats.get(f, 0) + 1
            if sc and keys & set(sc.split("/")):
                relevant_levels.update(lv)
            rsc = token_subclass(t)           # A2: rule-hit column uses the same (intrinsic-excluding) logic as the rule baseline
            if rsc and keys & set(rsc.split("/")): rel = 1
        feats["R:rule_hit"] = rel; feats["N:n_tokens"] = len(genotype_tokens(s)); rows.append(feats)
    if vocab is None:
        cnt = pd.Series([k for r in rows for k in r]).value_counts()
        vocab = sorted([k for k, v in cnt.items() if v >= min_count or not k.startswith("A:")])
    idx = {k: i for i, k in enumerate(vocab)}; X = np.zeros((len(df), len(vocab)), np.float32)
    for i, r in enumerate(rows):
        for k, v in r.items():
            j = idx.get(k)
            if j is not None: X[i, j] = v
    return X, vocab

def monotone_vector(vocab, drug):
    """+1 for features that can only raise MIC (levels of drug-relevant determinants and the rule hit), 0 otherwise."""
    keys = DRUG_KEYS.get(drug, set()); out = []
    for k in vocab:
        if k == "R:rule_hit": out.append(1); continue
        if k.startswith("S:"): out.append(1 if k[2:] in keys else 0); continue
        if k.startswith("A:") or k.startswith("F:"):
            info = catalogue().get(k[2:].split("=")[0])
            if k.startswith("F:"):
                # family relevant if any catalogue entry of the family covers the drug
                out.append(1 if _family_relevant(k[2:], drug) else 0); continue
            out.append(1 if info and keys & set(info[1].split("/")) else 0); continue
        out.append(0)
    return out

@functools.lru_cache(maxsize=None)
def _family_relevant(fam, drug):
    keys = DRUG_KEYS.get(drug, set())
    return any(f == fam and keys & set(sc.split("/")) for f, sc, _ in catalogue().values())
