#!/usr/bin/env python3
"""Build a candidate pool for the literature matrix from OpenAlex (title, year, venue, DOI, citations, abstract)."""
import json, subprocess, urllib.parse, sys, csv, time
Q=["machine learning antimicrobial resistance prediction whole genome sequencing","minimum inhibitory concentration prediction genome machine learning",
"genotype phenotype concordance antimicrobial resistance whole genome sequencing","AMRFinderPlus","ResFinder antimicrobial resistance genes detection",
"Comprehensive Antibiotic Resistance Database CARD","clinical breakpoints revision CLSI Enterobacterales","EUCAST breakpoints rationale",
"epidemiological cut-off values ECOFF wild type","population structure confounding antimicrobial resistance prediction","label noise machine learning classification",
"NARMS whole genome sequencing antimicrobial resistance Salmonella prediction","colistin breakpoint susceptible category removal","aminoglycoside breakpoints revision CLSI 2023",
"fluoroquinolone breakpoints Enterobacteriaceae revision 2019","piperacillin tazobactam breakpoint revision","antimicrobial susceptibility testing essential agreement categorical agreement error rates",
"k-mer antimicrobial resistance prediction gradient boosting","deep learning antimicrobial resistance genome prediction","NCBI Pathogen Detection genomic surveillance",
"BV-BRC PATRIC antimicrobial resistance phenotype data","ordinal regression minimum inhibitory concentration","interval censored MIC data analysis",
"Campylobacter ciprofloxacin resistance gyrA genotype phenotype","Klebsiella pneumoniae amikacin resistance genotype prediction","Acinetobacter baumannii genome resistance prediction machine learning",
"Pseudomonas aeruginosa resistance prediction genome machine learning","Staphylococcus aureus whole genome sequencing susceptibility prediction","conformal prediction calibration clinical machine learning",
"temporal validation dataset shift clinical prediction model","antibiogram data quality public repositories metadata"]
out={}
for q in Q:
    u=f"https://api.openalex.org/works?search={urllib.parse.quote(q)}&per-page=12&filter=from_publication_date:2008-01-01,type:article|review|preprint&sort=relevance_score:desc"
    d=json.loads(subprocess.run(["curl","-s","--max-time","60",u],capture_output=True).stdout or b"{}")
    for w in d.get("results",[]):
        doi=(w.get("doi") or "").replace("https://doi.org/","")
        if not doi or doi in out: continue
        inv=w.get("abstract_inverted_index") or {}
        pos=sorted((p,t) for t,ps in inv.items() for p in ps); ab=" ".join(t for _,t in pos)
        out[doi]=dict(doi=doi,title=w.get("title"),year=w.get("publication_year"),venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name",""),
                      cited=w.get("cited_by_count",0),type=w.get("type"),query=q,abstract=ab)
    time.sleep(0.2)
json.dump(list(out.values()),open("literature/pool.json","w"),indent=0)
print(len(out))
