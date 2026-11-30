#!/usr/bin/env python3
"""Fetch metadata+abstract for DOIs via OpenAlex (fallback Crossref). Usage: fetch_meta.py doi1 doi2 ... -> appends to literature/meta_cache.json"""
import json, subprocess, sys, os
P="literature/meta_cache.json"; cache=json.load(open(P)) if os.path.exists(P) else {}
for doi in sys.argv[1:]:
    if doi in cache: continue
    t=subprocess.run(["curl","-s","--max-time","40",f"https://api.openalex.org/works/https://doi.org/{doi}"],capture_output=True).stdout
    try:
        w=json.loads(t); inv=w.get("abstract_inverted_index") or {}; pos=sorted((p,x) for x,ps in inv.items() for p in ps)
        cache[doi]=dict(doi=doi,title=w.get("title"),year=w.get("publication_year"),venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name",""),
            authors=[a["author"]["display_name"] for a in w.get("authorships",[])][:8],cited=w.get("cited_by_count"),abstract=" ".join(x for _,x in pos),found="openalex")
    except Exception:
        c=subprocess.run(["curl","-s","--max-time","40",f"https://api.crossref.org/works/{doi}"],capture_output=True).stdout
        try:
            m=json.loads(c)["message"]; cache[doi]=dict(doi=doi,title=(m.get("title") or [""])[0],year=(m.get("issued",{}).get("date-parts",[[None]])[0][0]),
               venue=(m.get("container-title") or [""])[0],authors=[f"{a.get('given','')} {a.get('family','')}" for a in m.get("author",[])][:8],abstract=m.get("abstract",""),found="crossref")
        except Exception: cache[doi]=dict(doi=doi,found="NOT FOUND")
    print(doi, cache[doi].get("found"), cache[doi].get("year"), (cache[doi].get("title") or "")[:90])
json.dump(cache,open(P,"w"),indent=0)
