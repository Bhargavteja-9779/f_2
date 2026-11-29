#!/usr/bin/env python3
"""Cross-check JIF from the journals' own Frontiers homepages against the JCR mirror. Output: journal_selection/frontiers_if_check.csv"""
import csv, re, subprocess, datetime
rows=[]
for r in csv.DictReader(open("journal_selection/jcr_mirror_lookup.csv")):
    name=r["journal"]
    if name=="Frontiers in Ecology and the Environment": continue
    slug=re.sub(r"[^a-z0-9]+","-",name.lower().replace("frontiers in ","")).strip("-")
    url=f"https://www.frontiersin.org/journals/{slug}"
    t=subprocess.run(["curl","-sL","--max-time","30","-A","Mozilla/5.0",url],capture_output=True).stdout.decode("utf-8","replace")
    m=re.search(r'\|\s*\|*([0-9.]+)\|*\s*\|Impact Factor', re.sub(r"<[^>]+>","|",t))
    m2=re.search(r'title:"CiteScore",number:"([0-9.]+)"',t)
    rows.append(dict(journal=name,url=url,frontiers_if=(m.group(1) if m else ""),citescore=(m2.group(1) if m2 else ""),mirror_jif=r["jif"],
                     match=(m is not None and r["jif"]!="" and abs(float(m.group(1))-float(r["jif"]))<0.05),
                     accessed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")))
    print(rows[-1])
with open("journal_selection/frontiers_if_check.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
