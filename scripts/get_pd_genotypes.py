#!/usr/bin/env python3
"""Stream NCBI Pathogen Detection metadata + SNP-cluster tables for the taxgroups of interest and keep only
isolates whose BioSample carries an antibiogram. Output (small, committed): data/derived/pd_genotypes.csv.gz,
data/derived/pd_versions.json. PD versions are recorded because 'latest_snps' changes daily."""
import csv, gzip, io, json, os, re, subprocess, sys
import pandas as pd
csv.field_size_limit(10**9)
GROUPS=["Escherichia_coli_Shigella","Salmonella","Klebsiella","Acinetobacter","Pseudomonas_aeruginosa","Campylobacter","Staphylococcus_aureus","Enterobacter_hormaechei"]
BASE="https://ftp.ncbi.nlm.nih.gov/pathogen/Results"
KEEPCOLS=["biosample_acc","target_acc","asm_acc","scientific_name","collection_date","geo_loc_name","host","isolation_source","bioproject_acc",
          "computed_types","AMR_genotypes","AMR_genotypes_core","AST_phenotypes","amrfinder_version","refgene_db_version","amrfinder_analysis_type","number_amr_genes"]
def ls(url):
    t=subprocess.run(["curl","-s","--max-time","60",url],capture_output=True).stdout.decode()
    return re.findall(r'href="([^"]+)"',t)
def stream(url):
    p=subprocess.Popen(["curl","-s","--max-time","3600",url],stdout=subprocess.PIPE)
    return io.TextIOWrapper(p.stdout,encoding="utf-8",errors="replace"),p
def main():
    os.makedirs("data/derived",exist_ok=True)
    bs=set(pd.read_parquet("data/interim/biosamples.parquet").biosample)
    rows=[]; versions={}
    for g in GROUPS:
        md=[f for f in ls(f"{BASE}/{g}/latest_snps/Metadata/") if f.endswith(".metadata.tsv")][0]
        cl=[f for f in ls(f"{BASE}/{g}/latest_snps/Clusters/") if f.endswith(".reference_target.cluster_list.tsv")][0]
        versions[g]={"metadata":md,"clusters":cl}
        clusters={}
        fh,p=stream(f"{BASE}/{g}/latest_snps/Clusters/{cl}")
        r=csv.DictReader(fh,delimiter="\t")
        for x in r: clusters[x.get("target_acc")]=x.get("PDS_acc")
        p.wait()
        fh,p=stream(f"{BASE}/{g}/latest_snps/Metadata/{md}")
        r=csv.reader(fh,delimiter="\t"); h=next(r); h[0]=h[0].lstrip("#")
        idx={c:i for i,c in enumerate(h)}; n=0
        for x in r:
            if len(x)!=len(h): continue
            if x[idx["biosample_acc"]] in bs:
                d={c:x[idx[c]] for c in KEEPCOLS if c in idx}; d["taxgroup"]=g; d["PDS_acc"]=clusters.get(d.get("target_acc"))
                rows.append(d); n+=1
        p.wait(); print(g,md,"kept",n,flush=True)
    df=pd.DataFrame(rows).replace("NULL",pd.NA)
    df.to_csv("data/derived/pd_genotypes.csv.gz",index=False,compression="gzip")
    json.dump(versions,open("data/derived/pd_versions.json","w"),indent=1)
    print("total",len(df),"unique biosamples",df.biosample_acc.nunique())
if __name__=="__main__": main()
