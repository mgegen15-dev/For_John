#!/usr/bin/env python3
"""Engine cycle 24: download the data for the MYC RNA versus chemotherapy-response replication in GSE87437.

Pre-registration: research_notes/Engine/cycle-24-myc-rna-replication/PREREGISTRATION.md (commit 8944af5)

Downloads, into data/engine/cycle24/raw/ (relative to the repository root) unless --out is given:

  1. GSE87437_series_matrix.txt.gz
     https://ftp.ncbi.nlm.nih.gov/geo/series/GSE87nnn/GSE87437/matrix/GSE87437_series_matrix.txt.gz
     21 high-grade extremity osteosarcomas (Rizzoli Institute samples; PMID 27898692), biopsies at diagnosis,
     Affymetrix HG-U133 Plus 2.0 (GPL570), MAS5.0 signal (target 100), not log-transformed.
     Response is in !Sample_characteristics_ch1: "response to preoperative chemotherapy: GOOD|POOR" and
     "tumor necrosis after preoperative chemotherapy (huvos grade): Huvos grade  N".

  2. GPL570.annot.gz
     https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL570/annot/GPL570.annot.gz
     Probe -> "Gene symbol" (the annotation cycle 15 used, there read from data/engine/cycle01/raw/).

  3. GSE21257_series_matrix.txt.gz and 4. GPL10295.platform.txt
     https://ftp.ncbi.nlm.nih.gov/geo/series/GSE21nnn/GSE21257/matrix/GSE21257_series_matrix.txt.gz
     https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10295&targ=self&form=text&view=data
     Needed only to reproduce the outcome-blind overlap check (identity_check.py, beside the plan), which found three
     GSE87437 tumours that are the same patients as GSE21257's IOR-001, IOR-008 and IOR-015. The analysis itself
     excludes the three by ID and does not need these two files.

Not downloaded (not needed): GSE87437_RAW.tar (CEL files, about 88 MB) and GSE87437_family.soft.gz.

Usage:
  python3 tools/engine_cycle24_fetch.py            # -> data/engine/cycle24/raw/
  python3 tools/engine_cycle24_fetch.py --out DIR  # -> DIR
Prints file name, size and sha256 for each file and compares them with the values recorded when the plan was written.
GEO can regenerate the GPL files (annotation, platform text view); a different sha256 for those is reported, not fatal.
A different sha256 for either series matrix is a warning and must be recorded under Deviations.
"""
import argparse
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_RAW = os.path.join(ROOT, "data", "engine", "cycle24", "raw")

FILES = [
    ("GSE87437_series_matrix.txt.gz",
     "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE87nnn/GSE87437/matrix/GSE87437_series_matrix.txt.gz"),
    ("GPL570.annot.gz",
     "https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL570/annot/GPL570.annot.gz"),
    ("GSE21257_series_matrix.txt.gz",
     "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE21nnn/GSE21257/matrix/GSE21257_series_matrix.txt.gz"),
    ("GPL10295.platform.txt",
     "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10295&targ=self&form=text&view=data"),
]
# Recorded on 2026-12-08 when the plan was written (the plan's "Data" section gives the series matrix sha256).
EXPECTED = {
    "GSE87437_series_matrix.txt.gz": "0c3648559160c0d347739f4de5f4ce8ac31f6a3d111330c07dacd34b65abbc63",
    "GPL570.annot.gz": "d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394",
    "GSE21257_series_matrix.txt.gz": "4ec968afb5ccbeb34ba56787723647d96a0375e82935b1ea696496a6213e8e18",
    "GPL10295.platform.txt": "df08e7d090414a302d8408171d3015df6ae89babb10e8638e469f553b4ef0c8b",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=DEFAULT_RAW)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ok = True
    for name, url in FILES:
        dest = os.path.join(a.out, name)
        subprocess.run(["curl", "-sS", "-f", "-L", "--retry", "3", "-o", dest, url], check=True)
        digest = sha256(dest)
        same = digest == EXPECTED[name]
        print(f"{name}\t{os.path.getsize(dest)} bytes\tsha256 {digest}\t{'matches recorded' if same else 'DIFFERS from recorded ' + EXPECTED[name]}")
        if not same and name.startswith("GSE"):
            ok = False
    if not ok:
        print("WARNING: a series matrix differs from the copy the plan was written against; record this under Deviations.", file=sys.stderr)


if __name__ == "__main__":
    main()
