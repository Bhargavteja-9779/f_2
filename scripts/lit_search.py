#!/usr/bin/env python3
"""Literature search logger (E.1). Queries OpenAlex (default), PubMed or arXiv; appends query + top hits to literature/search_log.csv.
Usage: python scripts/lit_search.py [--src openalex|pubmed|arxiv] [--n 10] [--from 2019] "query" """
import argparse, csv, datetime, json, os, subprocess, urllib.parse, re, xml.etree.ElementTree as ET
LOG="literature/search_log.csv"
def curl(u): return subprocess.run(["curl","-sL","--max-time","60","-A","Mozilla/5.0 (literature-search)",u],capture_output=True).stdout.decode("utf-8","replace")
def openalex(q,n,frm,issn=None):
    flt=f"from_publication_date:{frm}-01-01"+(f",primary_location.source.issn:{issn}" if issn else "")
    u=f"https://api.openalex.org/works?search={urllib.parse.quote(q)}&per-page={n}&filter={flt}&sort=relevance_score:desc"
    d=json.loads(curl(u)); out=[]
    for w in d.get("results",[]):
        out.append(dict(title=w.get("title") or "", year=w.get("publication_year"), venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name",""),
                        doi=(w.get("doi") or "").replace("https://doi.org/",""), cited=w.get("cited_by_count",0)))
    return out, d.get("meta",{}).get("count")
def pubmed(q,n,frm):
    u="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=%d&term=%s"%(n,urllib.parse.quote(q+f" AND {frm}:3000[dp]"))
    d=json.loads(curl(u))["esearchresult"]; ids=d.get("idlist",[]); out=[]
    if ids:
        s=json.loads(curl("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="+",".join(ids)))["result"]
        for i in ids:
            r=s.get(i,{}); doi=next((a["value"] for a in r.get("articleids",[]) if a.get("idtype")=="doi"),"")
            out.append(dict(title=r.get("title",""),year=(r.get("pubdate","")[:4]),venue=r.get("fulljournalname",""),doi=doi,cited="",pmid=i))
    return out, d.get("count")
def arxiv(q,n,frm):
    t=curl("https://export.arxiv.org/api/query?max_results=%d&search_query=%s"%(n,urllib.parse.quote("all:"+q)))
    ns={"a":"http://www.w3.org/2005/Atom"}; out=[]
    try: root=ET.fromstring(t)
    except Exception: return [],None
    for e in root.findall("a:entry",ns):
        out.append(dict(title=re.sub(r"\s+"," ",e.find("a:title",ns).text or ""),year=(e.find("a:published",ns).text or "")[:4],venue="arXiv",
                        doi=(e.find("a:id",ns).text or "").replace("http://arxiv.org/abs/","arXiv:"),cited=""))
    return out,None
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("query"); ap.add_argument("--src",default="openalex"); ap.add_argument("--n",type=int,default=10); ap.add_argument("--from",dest="frm",default="2019"); ap.add_argument("--issn",default=None)
    a=ap.parse_args()
    hits,count=(openalex(a.query,a.n,a.frm,a.issn) if a.src=="openalex" else {"pubmed":pubmed,"arxiv":arxiv}[a.src](a.query,a.n,a.frm))
    src=a.src+(f"[issn={a.issn}]" if a.issn else "")
    new=not os.path.exists(LOG)
    with open(LOG,"a",newline="") as f:
        w=csv.writer(f)
        if new: w.writerow(["date_utc","source","query","total_hits","rank","title","year","venue","doi","cited_by"])
        now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        for i,h in enumerate(hits,1): w.writerow([now,src,a.query,count,i,h["title"],h["year"],h["venue"],h["doi"],h.get("cited","")])
        if not hits: w.writerow([now,src,a.query,count,0,"","","","",""])
    print(f"[{a.src}] {a.query} -> total {count}")
    for i,h in enumerate(hits,1): print(f" {i}. ({h['year']}, {h.get('cited','')}) {h['title'][:110]} | {h['venue'][:40]} | {h['doi']}")
