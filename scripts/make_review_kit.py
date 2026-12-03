#!/usr/bin/env python3
"""Build REVIEW/kit/ for independent reviewers from the current rendered manuscript (text + captions + back matter), PDFs, figures and tables."""
import json, os, shutil, glob
K = "REVIEW/kit"; shutil.rmtree(K, ignore_errors=True); os.makedirs(f"{K}/figures")
m = json.load(open("manuscript/build/matter.json")); md = open("manuscript/rendered/manuscript.md", encoding="utf-8").read()
md += "\n\n## Back matter\n" + "\n\n".join(f"### {k}\n{v}" for k, v in m["back"].items())
md += "\n\n## References\n" + open("manuscript/references/references.md", encoding="utf-8").read()
md += "\n\n## Figure legends\n" + "\n\n".join(m["captions"].values())
md += "\n\n## Tables\nMain tables: Table1_data, Table2_methods, Table3_censoring, Table4_amendment_A3, Table5_comparators, Table6_portability, Table7_hierarchical (tables/*.md). Supplementary: TableS1–S8.\n"
open(f"{K}/manuscript.md", "w", encoding="utf-8").write(md)
for f in ["manuscript/Final_Manuscript.pdf", "manuscript/Supplementary_Material.pdf"]: shutil.copy(f, K)
for f in glob.glob("figures/*.png"): shutil.copy(f, f"{K}/figures/")
for f in glob.glob("tables/*.md"): shutil.copy(f, K)
open(f"{K}/README.md", "w").write("""# Review kit (independent reviewers), current manuscript
You are reviewing a manuscript submitted to Frontiers in Microbiology (section Antimicrobials, Resistance and Chemotherapy). Materials:
- manuscript.md (full text with numbers, back matter, references, figure legends), Final_Manuscript.pdf, Supplementary_Material.pdf (Tables S1–S8, Figure S1 legend, registered protocol with deviations and amendments)
- figures/*.png, tables Table1..7 and TableS1..S8 (.md)
- Code and data: repository root /home/user/f_2 (src/, run_all.py, scripts/, data/frozen, results/, experiments/PREREGISTRATION.md, Makefile, README.md). You MAY read code, PREREGISTRATION.md, results/*.json|csv and data/ to verify claims, and you may run analyses on committed results. Do NOT run release evaluations on the test sets.
- Do NOT read STATE/, benchmark/, literature/candidates.md, NEGATIVE_RESULTS.md, REVIEW/review_*, REVIEW/response_*, REVIEW/issues*.csv or REVIEW/author_claims*.csv. Judge the manuscript, not the authors' intentions.
- REVIEW/real_reviewer_patterns.md lists recurring criticisms from real public peer reviews of similar work; check the manuscript against all of them in addition to your own focus.
Note on back matter: author names, affiliations, corresponding author, CRediT roles and the AI model version are deliberately left as placeholders; the human authors will supply them at submission and will complete the verification checklist (the Generative AI statement's verification sentence is bracketed until then). Funding and conflict of interest are declared as none. Record this at most once, as a MINOR administrative item, and judge the science.\nDefault stance: this paper should be rejected unless it proves otherwise. Be harsh, specific, fair. Previous reviewers were too lenient. Find what they missed.
""")
print("kit written")
