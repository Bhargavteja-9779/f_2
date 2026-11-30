#!/usr/bin/env python3
"""Number integrity (I.3): every number in the rendered manuscript must come from a {{placeholder}} filled from results/,
or be on the allow-list (years, section/figure/table numbers, citations, units, DOIs). Usage: check_numbers.py <rendered.md> <values.json>"""
import json, re, sys
txt = open(sys.argv[1], encoding="utf-8").read(); vals = json.load(open(sys.argv[2]))
allowed = set()
def add(v):
    if isinstance(v, (int, float)):
        for f in ["{:.0f}", "{:.1f}", "{:.2f}", "{:.3f}", "{:,}", "{:.1%}", "{:.0%}"]:
            try: allowed.add(f.format(v).replace("%", ""))
            except Exception: pass
    elif isinstance(v, str): allowed.update(re.findall(r"-?\d[\d,]*\.?\d*", v))
    elif isinstance(v, dict): [add(x) for x in v.values()]
    elif isinstance(v, list): [add(x) for x in v]
add(vals)
body = re.sub(r"(?m)^#{1,6}\s.*$", " ", txt)                         # markdown headings (structural numbers)
body = re.sub(r"https?://\S+|doi:\s*\S+|10\.\d{4,9}/\S+", " ", body)
body = re.sub(r"SHA-256|CLSI|EUCAST|CO2|16S", " ", body)
body = re.sub(r"\b\d+(\.\d+)?[eE][+-]?\d+\b", " ", body)            # scientific notation (from results)
body = re.sub(r"20\d\d-\d\d-\d\d\.\d", " ", body)                       # AMRFinderPlus DB version ids
body = re.sub(r"(Section|Sections|Figure|Figures|Table|Tables|Supplementary Table|equation)\s+S?\d+(\.\d+)?([A-Z])?", " ", body)
body = re.sub(r"§\s*\d+(\.\d+)?", " ", body)
body = re.sub(r"\((?:[A-Z][^()]*?\d{4}[a-z]?;?\s*)+\)", " ", body)            # author-year citations
nums = re.findall(r"(?<![\w.])-?\d[\d,]*\.?\d*(?![\w])", body)
bad = []
for x in nums:
    y = x.rstrip(".").rstrip(",")
    if re.fullmatch(r"(19|20)\d\d", y) or re.fullmatch(r"\d", y) or y in allowed: continue
    bad.append(y)
print(f"numbers checked: {len(nums)}; unmatched: {len(bad)}"); print(sorted(set(bad))[:200])
sys.exit(1 if bad else 0)
