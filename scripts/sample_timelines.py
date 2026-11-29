#!/usr/bin/env python3
"""D.3: sample Original Research articles from Frontiers journals and record received/accepted dates.
DOIs come from Crossref (ISSN filter, published in window); dates, article type and specialty section
come from the article page's embedded data (frontiersin.org). Random sample with fixed seed.
Usage: python scripts/sample_timelines.py "<journal>" <issn> [n_target=45] [from=2025-12-01] [until=2026-11-29] [suffix] [max_fetch=400]"""
import sys, json, re, random, subprocess, csv, os, datetime, concurrent.futures as cf, urllib.parse
UA="Mozilla/5.0 (research timeline sampler)"
def curl(url, t=40):
    return subprocess.run(["curl","-sL","--max-time",str(t),"-A",UA,url],capture_output=True).stdout.decode("utf-8","replace")
def crossref_dois(issn, frm, until, maxn=1000):
    dois=[]; cursor="*"
    while len(dois)<maxn:
        u=(f"https://api.crossref.org/journals/{issn}/works?filter=from-pub-date:{frm},until-pub-date:{until},type:journal-article"
           f"&select=DOI&rows=1000&cursor={urllib.parse.quote(cursor)}&mailto=")
        u=u.replace("&mailto=","")
        d=json.loads(curl(u,90))["message"]; items=d["items"]
        if not items: break
        dois+= [i["DOI"] for i in items]; cursor=d["next-cursor"]
        if len(items)<1000: break
    return dois
def parse(doi):
    t=curl("https://doi.org/"+doi)
    m=re.search(r'<script type="application/json"[^>]*id="__NUXT_DATA__"[^>]*>(.*?)</script>',t,re.S)
    if not m: return None
    try: d=json.loads(m.group(1))
    except Exception: return None
    rec=None; meta=None
    for v in d:
        if isinstance(v,dict) and "receivedDate" in v and "acceptedDate" in v and "articleType" in v: rec=v
        if isinstance(v,dict) and "impactMetrics" in v and "acceptanceDate" in v: meta=v
    if rec is None: return None
    g=lambda k: (d[rec[k]] if isinstance(rec.get(k),int) and not isinstance(rec.get(k),bool) else rec.get(k))
    out=dict(doi=doi, article_type=g("articleType"), section=(g("sectionAtAcceptance") if "sectionAtAcceptance" in rec else ""), received=g("receivedDate"),
             accepted=g("acceptedDate"), published=g("publicationDate"), title=(d[rec["title"]] if isinstance(rec.get("title"),int) else "") )
    if isinstance(out["title"],list): out["title"]=""
    # impact metrics (views/downloads/citations) if present
    try:
        im=d[meta["impactMetrics"]]
        for k in ("views","downloads","citations"):
            if k in im: out[k]=d[im[k]] if isinstance(im[k],int) and not isinstance(im[k],bool) and im[k]<len(d) and not isinstance(d[im[k]],(dict,list)) else im[k]
    except Exception: pass
    return out
def main():
    name, issn = sys.argv[1], sys.argv[2]
    n_target=int(sys.argv[3]) if len(sys.argv)>3 else 45
    frm=sys.argv[4] if len(sys.argv)>4 else "2025-12-01"; until=sys.argv[5] if len(sys.argv)>5 else "2026-11-29"
    suffix=sys.argv[6] if len(sys.argv)>6 else ""; max_fetch=int(sys.argv[7]) if len(sys.argv)>7 else 400
    dois=sorted(set(crossref_dois(issn,frm,until,5000)))
    rng=random.Random(20261129); rng.shuffle(dois)
    slug=re.sub(r'[^a-z0-9]+','_',name.lower()).strip('_')
    path=f"journal_selection/timeline_samples/{slug}{suffix}.csv"
    rows=[]; ors=0; i=0
    with cf.ThreadPoolExecutor(8) as ex:
        while ors<n_target and i<len(dois) and i<max_fetch:
            batch=dois[i:i+16]; i+=16
            for r in ex.map(parse,batch):
                if r is None: continue
                r["journal"]=name; r["pool_size"]=len(dois); rows.append(r)
                if r["article_type"]=="Original Research" and r["received"] and r["accepted"]: ors+=1
    for r in rows:
        try:
            r["days_sub_to_acc"]=(datetime.date.fromisoformat(r["accepted"])-datetime.date.fromisoformat(r["received"])).days
            r["days_acc_to_pub"]=(datetime.date.fromisoformat(r["published"])-datetime.date.fromisoformat(r["accepted"])).days
        except Exception: r["days_sub_to_acc"]=r["days_acc_to_pub"]=""
    keys=["journal","doi","article_type","section","received","accepted","published","days_sub_to_acc","days_acc_to_pub","views","downloads","citations","pool_size","title"]
    with open(path,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=keys,extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(name, "pool",len(dois),"fetched",len(rows),"OR",ors, path)
if __name__=="__main__": main()
