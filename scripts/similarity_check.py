#!/usr/bin/env python3
"""Text originality check (I.2c): flag manuscript sentences sharing a long word n-gram (default 8) with abstracts of cited works
(literature/pool.json, literature/meta_cache.json). Usage: similarity_check.py <manuscript.md> [n]"""
import json, re, sys
n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
src = []
for f in ["literature/pool.json", "literature/meta_cache.json"]:
    try:
        d = json.load(open(f)); d = d.values() if isinstance(d, dict) else d
        src += [(w.get("doi"), (w.get("title") or "") + ". " + (w.get("abstract") or "")) for w in d]
    except FileNotFoundError: pass
tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())
grams = {}
for doi, t in src:
    w = tok(t)
    for i in range(len(w) - n + 1): grams.setdefault(" ".join(w[i:i + n]), doi)
man = open(sys.argv[1], encoding="utf-8").read()
hits = []
for s in re.split(r"(?<=[.!?])\s+", man):
    w = tok(s)
    for i in range(len(w) - n + 1):
        g = " ".join(w[i:i + n])
        if g in grams: hits.append((s.strip()[:160], grams[g], g)); break
print(f"sources: {len(src)} abstracts; n-gram length {n}; flagged sentences: {len(hits)}")
for h in hits: print(" -", h[1], "|", h[2], "|", h[0])
sys.exit(1 if hits else 0)
