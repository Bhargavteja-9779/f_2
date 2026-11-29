#!/usr/bin/env python3
"""Download all NCBI BioSample records carrying an antibiogram table and parse them to a long table.
Output: data/raw/biosample_xml/batch_*.xml (raw, gitignored) and data/interim/antibiograms_long.parquet
Source: NCBI BioSample via E-utilities (public domain, US Government work)."""
import json, os, subprocess, time, urllib.parse, re, sys, glob
import xml.etree.ElementTree as ET
import pandas as pd
OUT="data/raw/biosample_xml"; os.makedirs(OUT,exist_ok=True); os.makedirs("data/interim",exist_ok=True)
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def curl(u,data=None):
    cmd=["curl","-s","--max-time","180","-A","antibiogram-audit/1.0"]
    if data: cmd+=["--data",data]
    for k in range(5):
        r=subprocess.run(cmd+[u],capture_output=True).stdout
        if r and not r.startswith(b'{"error'): return r
        time.sleep(2*(k+1))
    return r
def ids():
    p="data/raw/biosample_ids.json"
    if os.path.exists(p): return json.load(open(p))
    term="antibiogram[filter]"
    d=json.loads(curl(E+"esearch.fcgi?db=biosample&retmode=json&usehistory=y&retmax=0&term="+urllib.parse.quote(term)))["esearchresult"]
    n=int(d["count"]); out=[]
    for start in range(0,n,10000):
        r=json.loads(curl(E+f"esearch.fcgi?db=biosample&retmode=json&retmax=10000&retstart={start}&term="+urllib.parse.quote(term)))
        out+=r["esearchresult"]["idlist"]; time.sleep(0.4)
    json.dump(out,open(p,"w")); return out
def fetch(idl,B=200):
    for i in range(0,len(idl),B):
        f=f"{OUT}/batch_{i//B:05d}.xml"
        if os.path.exists(f) and os.path.getsize(f)>1000: continue
        x=curl(E+"efetch.fcgi",data="db=biosample&id="+",".join(idl[i:i+B]))
        open(f,"wb").write(x); time.sleep(0.4)
        if (i//B)%20==0: print("fetched",i+B,"/",len(idl),flush=True)
def parse():
    rows=[]; samples=[]
    for f in sorted(glob.glob(f"{OUT}/batch_*.xml")):
        try: root=ET.parse(f).getroot()
        except ET.ParseError as e: print("parse error",f,e); continue
        for bs in root.findall("BioSample"):
            acc=bs.get("accession"); org=bs.find("Description/Organism")
            taxid=org.get("taxonomy_id") if org is not None else None; oname=org.get("taxonomy_name") if org is not None else None
            attrs={a.get("harmonized_name") or a.get("attribute_name"):a.text for a in bs.findall("Attributes/Attribute")}
            samples.append(dict(biosample=acc,taxid=taxid,organism=oname,submission_date=bs.get("submission_date"),
                 collection_date=attrs.get("collection_date"),geo_loc_name=attrs.get("geo_loc_name"),host=attrs.get("host"),
                 isolation_source=attrs.get("isolation_source"),owner=(bs.findtext("Owner/Name") or ""),
                 bioproject=";".join(l.get("label") or l.text or "" for l in bs.findall("Links/Link") if l.get("target")=="bioproject")))
            for tb in bs.iter("Table"):
                if not (tb.get("class") or "").startswith("Antibiogram"): continue
                hdr=[c.text for c in tb.findall("Header/Cell")]
                for row in tb.findall("Body/Row"):
                    vals=[c.text for c in row.findall("Cell")]
                    d=dict(zip(hdr,vals)); d["biosample"]=acc; d["table_class"]=tb.get("class"); rows.append(d)
    ab=pd.DataFrame(rows); sm=pd.DataFrame(samples)
    ab.columns=[re.sub(r"[^a-z0-9]+","_",c.lower()).strip("_") for c in ab.columns]
    ab.to_parquet("data/interim/antibiograms_long.parquet"); sm.to_parquet("data/interim/biosamples.parquet")
    print("rows",len(ab),"samples",len(sm)); print(ab.columns.tolist())
if __name__=="__main__":
    idl=ids(); print("ids",len(idl)); fetch(idl); parse()
