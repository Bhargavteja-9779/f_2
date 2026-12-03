"""R33 control 2: composition of the 'independent' locked-test subset (alias rule t2 of r25 + no shared BioProject/PDS cluster),
alias-leak share of the nominally submitter-disjoint locked test, and effective number of test laboratories per task.
Uses only frozen data + split files (no predictions, no model evaluation)."""
import pandas as pd, numpy as np, sys
sys.path.insert(0, "REVIEW/r25_controls")
d = pd.read_parquet("data/frozen/mic_long_v2.parquet")
s = pd.read_csv("data/splits/isolate_splits.csv")
def t1(g):
    if g in ('FDA-CVM','FDA-CFSAN','FDA (unspecified centre)','us food and drug administration'): return 'FDA'
    if g in ('jcvi','j craig venter institute'): return 'JCVI'
    if 'louisiana' in g: return 'LSU/LADDL'
    if 'melbourne' in g: return 'UMelb'
    if 'larissa' in g: return 'Larissa'
    if 'sastra' in g: return 'SASTRA'
    if 'gamaleya' in g: return 'Gamaleya'
    if 'south dakota' in g or 'sdsu' in g: return 'SDSU'
    if 'ohio department of agriculture' in g: return 'OhioDA'
    return g
def t2(g):
    if 'vetlirn' in g: return 'VetLIRN'
    if 'narms' in g or g=='national antimicrobial resistance monitoring system': return 'NARMS'
    return t1(g)
iso = d.drop_duplicates("biosample")[["biosample","species","submitter","bioproject","PDS_acc"]].merge(s[["biosample","split"]], on="biosample")
iso["alias"] = iso.submitter.map(t2)
tr = iso[iso.split=="train"]
tr_alias = tr.groupby("species").alias.apply(set)
tr_bp = tr.groupby("species").bioproject.apply(lambda x: set(x.dropna()))
tr_bp_all = set(tr.bioproject.dropna()); tr_snp = set(tr.PDS_acc.dropna())
for sl in ["locked_test","external_temporal"]:
    lt = iso[iso.split==sl].copy()
    lt["alias_leak"] = [a in tr_alias.get(sp,set()) for a,sp in zip(lt.alias, lt.species)]
    lt["bp_leak"] = lt.bioproject.isin(tr_bp_all)
    lt["snp_leak"] = lt.PDS_acc.isin(tr_snp)
    lt["indep"] = ~(lt.alias_leak|lt.bp_leak|lt.snp_leak)
    print(f"\n=== {sl}: n={len(lt)} alias_leak={lt.alias_leak.mean():.3f} bp={lt.bp_leak.mean():.3f} snp={lt.snp_leak.mean():.3f} independent={lt.indep.sum()} ({lt.indep.mean():.3f})")
    for sp,g in lt.groupby("species"):
        ind = g[g.indep]
        vc = ind.submitter.value_counts()
        print(f"  {sp:25s} n={len(g):5d} alias_leak={g.alias_leak.mean():.2f} indep={len(ind):5d} indep_submitters={len(vc)} top={vc.index[0] if len(vc) else '-'} ({(vc.iloc[0]/len(ind)) if len(vc) else 0:.2f})")
    if sl=="locked_test": LT=lt
LT.to_csv("REVIEW/r33_controls/c2_locked_flags.csv", index=False)
