#!/usr/bin/env python3
"""Engine cycle 25: download the single-cell data for "which cells make the RNA for the project's drug targets?"

Pre-registration: research_notes/Engine/cycle-25-target-compartments/PREREGISTRATION.md

Downloads, into data/engine/cycle25/raw/ (relative to the repository root) unless --out is given, exactly the
files listed in the manifest beside this script (fetch_manifest.json; in the repository it becomes
tools/engine_cycle25_manifest.json):

  Count matrices (raw UMI counts per gene and cell; about 2.5 GB in all)
    GSE152048   11 files  GSE152048_BC<n>.matrix.tar.gz   11 lesions, 11 patients (7 primary, 2 recurrent, 2 lung)
    GSE162454   GSE162454_RAW.tar                          6 primary tumours, before chemotherapy
    GSE299023   GSE299023_RAW.tar                          6 primary biopsies, before chemotherapy
    GSE318840   GSE318840_RAW.tar                          8 patients (2 untreated, 2 treated, 2 recurrent, 2 lung)
    GSE270231   GSE270231_RAW.tar                          lung metastases, 5 patients (4 cell and 3 nucleus libraries)
  from https://ftp.ncbi.nlm.nih.gov/geo/series/GSE<nnn>nnn/GSE<id>/suppl/

  Gene positions (needed by the copy-number inference)
    gencode.v32.annotation.gtf.gz
    https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_32/gencode.v32.annotation.gtf.gz
    (GENCODE v32 = Ensembl 98, the annotation of the 10x "GRCh38-2020-A" reference.) After the download this script
    writes gene_positions_gencode_v32.tsv (one row per gene: Ensembl ID without version, symbol, chromosome,
    start, end, strand, gene type), which is what the analysis reads.
    Fallback if ftp.ebi.ac.uk cannot be reached (to be recorded under Deviations):
    GCF_000001405.40_GRCh38.p14_feature_table.txt.gz from ftp.ncbi.nlm.nih.gov (matched by gene symbol); pass
    --with-ncbi-fallback to download it as well.

  Small annotation records (GEO regenerates these on request, so a changed sha256 is reported, not fatal)
    <GSE>.series.txt, <GSE>.samples.txt   GEO text records (sample titles, tissue, treatment fields)
    <GSE>.filelist.txt                     GEO's list of the files inside each RAW.tar
    GEO sometimes answers a request for a text record with an empty page and a normal status. Every record is
    therefore checked after the download: a series record must hold a line that begins "^SERIES", a sample record
    a line that begins "^SAMPLE", and a file list a line that begins "Archive" or "File". A record that fails is
    requested again after a pause (up to 5 tries, 20 seconds apart); if it still fails, the script stops with
    exit code 2. --verify applies the same check to records already present.

Not downloaded: FASTQ/SRA reads; GSE237070 (its only supplementary file is a microscope image, no counts);
GSE198896 (sorted immune cells only); GSE234187 (one sample, site unclear, mouse assembly named in its record).

Usage:
  python3 tools/engine_cycle25_fetch.py                 # -> data/engine/cycle25/raw/
  python3 tools/engine_cycle25_fetch.py --out DIR       # -> DIR (use a disk with 3 GB free; not a RAM disk)
  python3 tools/engine_cycle25_fetch.py --only GSE162454,gencode   # a subset, by substring of the file name
  python3 tools/engine_cycle25_fetch.py --verify        # check files already present, download nothing

For every file it prints name, size and sha256 and compares them with the manifest. A count-matrix file whose
sha256 differs from the manifest stops the script with exit code 2 (record it under Deviations before going on).
Partial downloads are written as <name>.part and removed on failure.
"""
import argparse
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_RAW = os.path.join(ROOT, "data", "engine", "cycle25", "raw")
MANIFEST_NAMES = ("engine_cycle25_manifest.json", "fetch_manifest.json")

GEO = "https://ftp.ncbi.nlm.nih.gov/geo/series"
ACC = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
SERIES = {"GSE152048": "GSE152nnn", "GSE162454": "GSE162nnn", "GSE299023": "GSE299nnn",
          "GSE318840": "GSE318nnn", "GSE270231": "GSE270nnn"}
BC = ["BC2", "BC3", "BC5", "BC6", "BC10", "BC11", "BC16", "BC17", "BC20", "BC21", "BC22"]

# (file name, url, kind). kind: "counts" (sha256 must match), "annotation" (must match), "record" (may change)
FILES = []
for b in BC:
    FILES.append((f"GSE152048_{b}.matrix.tar.gz", f"{GEO}/GSE152nnn/GSE152048/suppl/GSE152048_{b}.matrix.tar.gz", "counts"))
for g in ("GSE162454", "GSE299023", "GSE318840", "GSE270231"):
    FILES.append((f"{g}_RAW.tar", f"{GEO}/{SERIES[g]}/{g}/suppl/{g}_RAW.tar", "counts"))
    FILES.append((f"{g}.filelist.txt", f"{GEO}/{SERIES[g]}/{g}/suppl/filelist.txt", "record"))
FILES.append(("gencode.v32.annotation.gtf.gz",
              "https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_32/gencode.v32.annotation.gtf.gz",
              "annotation"))
for g in SERIES:
    FILES.append((f"{g}.series.txt", f"{ACC}?acc={g}&targ=self&form=text&view=brief", "record"))
    FILES.append((f"{g}.samples.txt", f"{ACC}?acc={g}&targ=gsm&form=text&view=brief", "record"))
NCBI_FALLBACK = ("GCF_000001405.40_GRCh38.p14_feature_table.txt.gz",
                 "https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/001/405/GCF_000001405.40_GRCh38.p14/"
                 "GCF_000001405.40_GRCh38.p14_feature_table.txt.gz", "annotation")
DERIVED = "gene_positions_gencode_v32.tsv"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_manifest():
    for name in MANIFEST_NAMES:
        p = os.path.join(HERE, name)
        if os.path.exists(p):
            with open(p) as fh:
                return json.load(fh), p
    return None, None


def download(url, dest):
    part = dest + ".part"
    try:
        subprocess.run(["curl", "-sS", "-f", "-L", "--retry", "4", "--retry-delay", "5", "-o", part, url], check=True)
        os.replace(part, dest)
    except BaseException:
        if os.path.exists(part):
            os.remove(part)
        raise


RECORD_TRIES, RECORD_PAUSE = 5, 20


def record_ok(path):
    """True if a GEO record holds what it should: a series record a line beginning "^SERIES", a sample record a
    line beginning "^SAMPLE", a file list a line beginning "Archive" or "File". An empty or error page fails."""
    name = os.path.basename(path)
    if name.endswith(".series.txt"):
        want = ("^SERIES",)
    elif name.endswith(".samples.txt"):
        want = ("^SAMPLE",)
    elif name.endswith(".filelist.txt"):
        want = ("Archive\t", "File\t")
    else:
        return True
    try:
        with open(path, "r", errors="replace") as fh:
            return any(line.startswith(want) for line in fh)
    except OSError:
        return False


def download_record(url, dest):
    """Download a GEO record; request it again after a pause if the answer is empty or is not the record."""
    for attempt in range(1, RECORD_TRIES + 1):
        download(url, dest)
        if record_ok(dest):
            return attempt
        os.remove(dest)
        if attempt < RECORD_TRIES:
            time.sleep(RECORD_PAUSE)
    return 0


def write_gene_positions(gtf_gz, out_tsv):
    """One row per GENCODE gene record on chr1-22, X, Y. Deterministic: rows in file order."""
    keep = {f"chr{i}" for i in range(1, 23)} | {"chrX", "chrY"}
    n = 0
    with gzip.open(gtf_gz, "rt") as fh, open(out_tsv, "w") as out:
        out.write("gene_id\tgene_name\tchrom\tstart\tend\tstrand\tgene_type\n")
        for line in fh:
            if line.startswith("#"):
                continue
            p = line.rstrip("\n").split("\t")
            if p[2] != "gene" or p[0] not in keep:
                continue
            attr = {}
            for item in p[8].split(";"):
                item = item.strip()
                if " " in item:
                    k, v = item.split(" ", 1)
                    attr.setdefault(k, v.strip('"'))
            gid = attr["gene_id"]
            if gid.endswith("_PAR_Y"):
                continue
            out.write("\t".join([gid.split(".")[0], attr.get("gene_name", ""), p[0], p[3], p[4], p[6],
                                 attr.get("gene_type", "")]) + "\n")
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=DEFAULT_RAW)
    ap.add_argument("--only", default="", help="comma-separated substrings of file names to fetch")
    ap.add_argument("--verify", action="store_true", help="check files already present; download nothing")
    ap.add_argument("--with-ncbi-fallback", action="store_true")
    ap.add_argument("--write-manifest", default="", help="planning use only: write observed sizes and hashes here")
    a = ap.parse_args()
    manifest, mpath = load_manifest()
    if manifest is None and not a.write_manifest:
        sys.exit("No manifest found beside this script (engine_cycle25_manifest.json). Refusing to download unchecked files.")
    expected = (manifest or {}).get("files", {})
    os.makedirs(a.out, exist_ok=True)
    files = list(FILES) + ([NCBI_FALLBACK] if a.with_ncbi_fallback else [])
    only = [s for s in a.only.split(",") if s]
    if only:
        files = [f for f in files if any(s in f[0] for s in only)]
    observed, bad, changed, empty = {}, [], [], []
    for name, url, kind in files:
        dest = os.path.join(a.out, name)
        exp = expected.get(name)
        have = os.path.exists(dest)
        if have and exp and os.path.getsize(dest) == exp["bytes"] and sha256(dest) == exp["sha256"]:
            status = "present, matches manifest"
        elif a.verify:
            status = "MISSING" if not have else "present, DIFFERS from manifest"
            if kind != "record" or not have:
                bad.append(name)
        elif kind == "record":
            tries = download_record(url, dest)
            if not tries:
                empty.append(name)
                print(f"{name}\t-\t-\tEMPTY OR NOT A GEO RECORD after {RECORD_TRIES} tries")
                continue
            status = "downloaded" if tries == 1 else f"downloaded (try {tries})"
        else:
            download(url, dest)
            status = "downloaded"
        if kind == "record" and os.path.exists(dest) and not record_ok(dest):
            empty.append(name)
            status += "; EMPTY OR NOT A GEO RECORD"
        if os.path.exists(dest):
            size, digest = os.path.getsize(dest), sha256(dest)
            observed[name] = {"url": url, "kind": kind, "bytes": size, "sha256": digest}
            if exp and (size != exp["bytes"] or digest != exp["sha256"]):
                if kind == "record":
                    if name not in empty:
                        changed.append(name)
                        status += "; differs from manifest (GEO regenerates this record; not fatal)"
                else:
                    bad.append(name)
                    status += f"; DIFFERS from manifest ({exp['bytes']} bytes, sha256 {exp['sha256']})"
            elif exp and status.startswith("downloaded"):
                status += ", matches manifest"
            print(f"{name}\t{size} bytes\tsha256 {digest}\t{status}")
        else:
            print(f"{name}\t-\t-\t{status}")
    gtf = os.path.join(a.out, "gencode.v32.annotation.gtf.gz")
    if os.path.exists(gtf) and (not only or any(s in "gencode.v32.annotation.gtf.gz" or s in DERIVED for s in only)):
        tsv = os.path.join(a.out, DERIVED)
        n = write_gene_positions(gtf, tsv)
        size, digest = os.path.getsize(tsv), sha256(tsv)
        observed[DERIVED] = {"url": "derived from gencode.v32.annotation.gtf.gz by this script", "kind": "annotation",
                             "bytes": size, "sha256": digest, "genes": n}
        exp = expected.get(DERIVED)
        ok = (not exp) or (exp["bytes"] == size and exp["sha256"] == digest)
        if not ok:
            bad.append(DERIVED)
        print(f"{DERIVED}\t{size} bytes\tsha256 {digest}\t{n} genes; {'matches manifest' if exp and ok else ('DIFFERS from manifest' if exp else 'no manifest entry')}")
    if a.write_manifest:
        with open(a.write_manifest, "w") as fh:
            json.dump({"note": "Sizes and sha256 recorded when the plan was written (2026-12-08).", "files": observed}, fh, indent=1, sort_keys=True)
            fh.write("\n")
        print("manifest written:", a.write_manifest)
    if changed:
        print("Records regenerated by GEO since the plan (compare by eye, note under Deviations if a field changed): " + ", ".join(changed), file=sys.stderr)
    if empty:
        print("STOP: GEO records that are empty or are not the record asked for: " + ", ".join(empty) +
              ". Run the script again later; lesion type and treatment are read from these records.", file=sys.stderr)
    if bad:
        print("STOP: missing or changed data files: " + ", ".join(bad) + ". Record under Deviations before any analysis.", file=sys.stderr)
    if bad or empty:
        sys.exit(2)


if __name__ == "__main__":
    main()
