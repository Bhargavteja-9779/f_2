#!/usr/bin/env python3
"""Run D.3 timeline sampling for all scope-plausible Q1 candidates (re-runnable)."""
import csv, subprocess, sys
KEEP={"Frontiers in Artificial Intelligence","Frontiers in Big Data","Frontiers in Digital Health","Frontiers in Computational Neuroscience",
"Frontiers in Human Neuroscience","Frontiers in Plant Science","Frontiers in Bioinformatics","Frontiers in Radiology","Frontiers in Physiology",
"Frontiers in Medicine","Frontiers in Public Health","Frontiers in Marine Science","Frontiers in Forests and Global Change","Frontiers in Agronomy",
"Frontiers in Bioengineering and Biotechnology","Frontiers in Pharmacology","Frontiers in Immunology","Frontiers in Microbiology",
"Frontiers in Endocrinology","Frontiers in Aging Neuroscience","Frontiers in Veterinary Science","Frontiers in Nutrition","Frontiers in Psychology",
"Frontiers in Cellular and Infection Microbiology","Frontiers in Cell and Developmental Biology"}
n=sys.argv[1] if len(sys.argv)>1 else "80"
for r in csv.DictReader(open("journal_selection/jcr_mirror_lookup.csv")):
    if r["journal"] in KEEP:
        out=subprocess.run(["python3","scripts/sample_timelines.py",r["journal"],r["issn"],n],capture_output=True,text=True)
        print(out.stdout.strip() or out.stderr.strip()[-300:], flush=True)
