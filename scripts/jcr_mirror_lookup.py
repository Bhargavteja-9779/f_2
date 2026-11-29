#!/usr/bin/env python3
"""Look up JIF / best-category percentile for Frontiers journals on the wos-journal.info JCR mirror.
Output: journal_selection/jcr_mirror_lookup.csv (with access timestamp). Percentile rank >=75% => Q1."""
import re, html, csv, time, sys, urllib.parse, datetime, subprocess
J = ["Frontiers in Artificial Intelligence","Frontiers in Robotics and AI","Frontiers in Big Data","Frontiers in Computer Science",
"Frontiers in Digital Health","Frontiers in Neuroscience","Frontiers in Computational Neuroscience","Frontiers in Neurorobotics",
"Frontiers in Human Neuroscience","Frontiers in Plant Science","Frontiers in Microbiology","Frontiers in Immunology",
"Frontiers in Pharmacology","Frontiers in Oncology","Frontiers in Genetics","Frontiers in Bioengineering and Biotechnology",
"Frontiers in Physiology","Frontiers in Medicine","Frontiers in Public Health","Frontiers in Cardiovascular Medicine",
"Frontiers in Endocrinology","Frontiers in Psychiatry","Frontiers in Marine Science","Frontiers in Environmental Science",
"Frontiers in Earth Science","Frontiers in Energy Research","Frontiers in Ecology and Evolution","Frontiers in Sustainable Food Systems",
"Frontiers in Materials","Frontiers in Veterinary Science","Frontiers in Nutrition","Frontiers in Cellular and Infection Microbiology",
"Frontiers in Aging Neuroscience","Frontiers in Neurology","Frontiers in Psychology","Frontiers in Molecular Biosciences",
"Frontiers in Forests and Global Change","Frontiers in Chemistry","Frontiers in Remote Sensing","Frontiers in Physics",
"Frontiers in Cell and Developmental Biology","Frontiers in Microbiomes","Frontiers in Water","Frontiers in Climate",
"Frontiers in Agronomy","Frontiers in Bioinformatics","Frontiers in Radiology","Frontiers in Built Environment",
"Frontiers in Applied Mathematics and Statistics","Frontiers in Conservation Science","Frontiers in Ecology and the Environment"]
UA = "Mozilla/5.0"
def get(url):
    return subprocess.run(["curl","-sL","--max-time","25","-A",UA,url],capture_output=True).stdout.decode("utf-8","replace")
def text(h):
    h=re.sub(r'<(script|style).*?</\1>','',h,flags=re.S); h=re.sub(r'<[^>]+>',' ',h); return html.unescape(re.sub(r'\s+',' ',h))
rows=[]
for name in J:
    s = get("https://wos-journal.info/?jsearch="+urllib.parse.quote_plus(name))
    # find entries: title then journalid
    blocks = re.split(r"#(\d+)\s*</", s)
    ids = re.findall(r"href='\./journalid/(\d+)'", s)
    found=None
    for jid in ids:
        d = text(get(f"https://wos-journal.info/journalid/{jid}"))
        m = re.search(r"WoS Journal Info » (.*?) Abbreviation", d)
        title = m.group(1).strip() if m else ""
        if title.lower()==name.lower():
            g=lambda p: (re.search(p,d).group(1).strip() if re.search(p,d) else "")
            found=dict(journal=name, wji_id=jid, issn=g(r"eISSN: ([0-9X-]+)"), categories=g(r"Category: (.*?) WoS Core"),
                       index=g(r"WoS Core Citation Indexes: (.*?) Journal Impact"), jif=g(r"Journal Impact Factor \(JIF\): ([0-9.]+)"),
                       jif5=g(r"5-year Impact Factor: ([0-9.]+)"), best_category=g(r"Best ranking: (.*?) ║"),
                       best_pct=g(r"Percentage rank: ([0-9.]+)%"), status=g(r"Status in WoS core: (\w+)"),
                       url=f"https://wos-journal.info/journalid/{jid}")
            break
        time.sleep(0.5)
    if not found: found=dict(journal=name, wji_id="", issn="", categories="", index="", jif="", jif5="", best_category="", best_pct="", status="NOT FOUND", url="")
    p=found["best_pct"]; found["quartile_best"]=("" if not p else ("Q1" if float(p)>=75 else "Q2" if float(p)>=50 else "Q3" if float(p)>=25 else "Q4"))
    found["accessed_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    rows.append(found); print(found["journal"], found["jif"], found["best_category"], found["best_pct"], found["quartile_best"], found["status"], flush=True)
with open("journal_selection/jcr_mirror_lookup.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
