#!/usr/bin/env python3
"""Recreate all data needed for the analysis (C.6) and verify SHA-256 checksums.
Default: download pinned reference tables (AMR package @ commit, AMRFinderPlus DB 2026-10-29.1) and verify the frozen
analysis dataset (data/frozen/mic_long_v1.parquet, committed in Git) and split files.
--rebuild: additionally re-download live NCBI BioSample antibiograms + Pathogen Detection genotypes and rebuild the
dataset (NCBI content changes daily, so a rebuild will NOT reproduce the frozen checksum; the frozen file is authoritative)."""
import hashlib, os, subprocess, sys
AMR_COMMIT = "bcd1d06444fb059aea149820634447d36f69c681"
AMRFP_DB = "https://ftp.ncbi.nlm.nih.gov/pathogen/Antimicrobial_resistance/AMRFinderPlus/database/4.2/2026-10-29.1"
FILES = {
 "data/raw/amr_pkg/clinical_breakpoints.txt": f"https://raw.githubusercontent.com/msberends/AMR/{AMR_COMMIT}/data-raw/datasets/clinical_breakpoints.txt",
 "data/raw/amr_pkg/microorganisms.txt": f"https://raw.githubusercontent.com/msberends/AMR/{AMR_COMMIT}/data-raw/datasets/microorganisms.txt",
 "data/raw/amr_pkg/antimicrobials.txt": f"https://raw.githubusercontent.com/msberends/AMR/{AMR_COMMIT}/data-raw/datasets/antimicrobials.txt",
 "data/raw/ReferenceGeneCatalog.txt": f"{AMRFP_DB}/ReferenceGeneCatalog.txt",
 "data/raw/AMRProt-mutation.tsv": f"{AMRFP_DB}/AMRProt-mutation.tsv",
}
def sha(p):
    h = hashlib.sha256(); h.update(open(p, "rb").read()); return h.hexdigest()
def main():
    sums = dict(reversed(l.split()) for l in open("data/SHA256SUMS") if l.strip())
    for p, u in FILES.items():
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p):
            print("download", u); subprocess.run(["curl", "-sL", "--max-time", "600", "-o", p, u], check=True)
    bad = []
    for p, h in sums.items():
        if not os.path.exists(p): bad.append((p, "missing")); continue
        if sha(p) != h: bad.append((p, "checksum mismatch"))
    if "--rebuild" in sys.argv:
        subprocess.run([sys.executable, "scripts/get_antibiograms.py"], check=True)
        subprocess.run([sys.executable, "scripts/get_pd_genotypes.py"], check=True)
    for p, why in bad: print(f"PROBLEM {p}: {why}  -> HUMAN BLOCKER if the source cannot be restored (upload this exact file)")
    print("get_data: OK" if not bad else f"get_data: {len(bad)} problems"); return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
