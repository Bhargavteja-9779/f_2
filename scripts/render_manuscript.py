#!/usr/bin/env python3
"""Render manuscript/source/manuscript.md: replace {{dotted.key|fmt}} with values from results/manuscript_values.json.
fmt: python format spec (e.g. .3f, ,, .1%) ; key path uses '.' except inside known compound keys separated by '::'.
Writes manuscript/rendered/manuscript.md and manuscript/rendered/used_values.json (for check_numbers.py)."""
import json, re, sys
V = json.load(open("results/manuscript_values.json")); src = open("manuscript/source/manuscript.md", encoding="utf-8").read(); used = {}
def get(path):
    cur = V
    import re as _re
    for part in _re.split(r"::|\.", path):
        cur = cur[int(part)] if isinstance(cur, list) else cur[part]
    return cur
def rep(m):
    key, fmt = (m.group(1).split("|") + [""])[:2]
    v = get(key.strip())
    if fmt == "pct1": s = f"{100 * v:.1f}%"
    elif fmt == "pct2": s = f"{100 * v:.2f}%"
    elif fmt == "pct0": s = f"{100 * v:.0f}%"
    elif fmt == "p": s = ("< 0.001" if v < 0.001 else f"{v:.3f}") if v < 0.1 else f"{v:.2f}"
    elif fmt == "pe": s = ("< 0.001" if v < 0.001 else f"= {v:.3f}") if v < 0.1 else f"= {v:.2f}"
    elif fmt == "sci": s = f"{v:.1e}"
    elif fmt: s = format(v, fmt)
    else: s = str(v)
    s = s.replace("-", "−") if s.startswith("-") else s
    used[m.group(0)] = s; return s
out = re.sub(r"\{\{([^}]+)\}\}", rep, src)
marked = re.sub(r"\{\{([^}]+)\}\}", lambda m: "\u27e6" + rep(m) + "\u27e7", src)   # for check_numbers.py: values from results are bracketed
open("manuscript/rendered/manuscript_marked.md", "w", encoding="utf-8").write(marked)
open("manuscript/rendered/manuscript.md", "w", encoding="utf-8").write(out); json.dump(used, open("manuscript/rendered/used_values.json", "w"), indent=0, ensure_ascii=False)
left = re.findall(r"\{\{[^}]+\}\}", out); print(f"rendered {len(used)} placeholders; unresolved {len(left)}")

# abstract for the DOCX builder (manuscript/build/abstract.txt) = rendered '## Abstract' section
ab = re.search(r"## Abstract\n(.*?)\n\*\*Keywords", out, re.S); open("manuscript/build/abstract.txt", "w", encoding="utf-8").write(ab.group(1).strip() + "\n")
print("abstract words:", len(ab.group(1).split()))

# Supplementary Methods and Results (manuscript/source/supplementary.md): same placeholder rendering, own outputs for check_numbers.py and the DOCX builder
used = {}
ssrc = open("manuscript/source/supplementary.md", encoding="utf-8").read()
sout = re.sub(r"\{\{([^}]+)\}\}", rep, ssrc)
open("manuscript/rendered/supplementary_marked.md", "w", encoding="utf-8").write(re.sub(r"\{\{([^}]+)\}\}", lambda m: "⟦" + rep(m) + "⟧", ssrc))
open("manuscript/rendered/supplementary.md", "w", encoding="utf-8").write(sout)
print(f"supplementary: rendered {len(used)} placeholders; unresolved {len(re.findall(r'{{[^}]+}}', sout))}")
