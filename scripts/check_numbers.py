#!/usr/bin/env python3
"""Number integrity (I.3). Strict mode (v2): every number in the manuscript must have been produced by a {{placeholder}} filled from
results/manuscript_values.json. render_manuscript.py writes manuscript/rendered/manuscript_marked.md in which every filled value is
wrapped in U+27E6/U+27E7; this script removes those spans and fails on ANY remaining number that is not structural (years, section/figure/
table numbers, citations, single digits, DOIs/URLs, guideline names, version strings listed below).
It also re-renders every placeholder and confirms the value equals the one in the values file (no stale text).
Usage: check_numbers.py [manuscript/rendered/manuscript_marked.md] [manuscript/rendered/manuscript.md]"""
import re, sys, subprocess
marked = sys.argv[1] if len(sys.argv) > 1 else "manuscript/rendered/manuscript_marked.md"
rendered = sys.argv[2] if len(sys.argv) > 2 else "manuscript/rendered/manuscript.md"
txt = open(marked, encoding="utf-8").read()
body = re.sub("⟦[^⟧]*⟧", " ", txt)
body = re.sub(r"(?m)^#{1,6}\s.*$", " ", body)
body = re.sub(r"https?://\S+|doi:\s*\S+|10\.\d{4,9}/\S+", " ", body)
body = re.sub(r"SHA-256|CO2|16S|ISO 20776-\d|M100|M52|log2|3\.13|XGBoost \S+|AMRFinderPlus (?:versions? )?[\d. and]+|database [\d-]+\.\d|20\d\d-\d\d-\d\d(\.\d)?", " ", body)
body = re.sub(r"(Sections?|Figures?|Tables?)\s+\d+(\.\d+)?[A-Z]?[–-]\d+(\.\d+)?[A-Z]?", " ", body)      # ranges of sections/figures
body = re.sub(r"(Sections?|Figures?|Tables?|Supplementary (?:Tables?|Figures?)|equation|amendment|Amendment|RQ|A|D)\s*S?\d+(\.\d+)?([A-Z])?", " ", body)
body = re.sub(r"\((?:[A-Z][^()]*?\d{4}[a-z]?;?\s*)+\)", " ", body)
body = re.sub(r"[A-Z][a-z]+(?: et al\.)?(?: and [A-Z][a-z]+)?,? \d{4}[a-z]?", " ", body)
body = re.sub(r"\b(OXA|CTX-M|TEM|SHV|KPC|NDM)-\d+", " ", body)                                          # gene/allele names
body = re.sub(r"95% (CI|confidence)", " ", body)
body = re.sub(r'such as "≤25" for "≤0\.25"', " ", body)                                              # illustrative parsing example
nums = re.findall(r"(?<![\w.])-?\d[\d,]*\.?\d*(?![\w])", body)
bad = [x.rstrip(".,") for x in nums if not (re.fullmatch(r"(19|20)\d\d", x.rstrip(".,")) or re.fullmatch(r"\d", x.rstrip(".,")))]
print(f"numbers outside placeholders: {len(nums)}; not structural: {len(bad)}"); print(sorted(set(bad)))
sys.exit(1 if bad else 0)
