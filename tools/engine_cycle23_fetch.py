#!/usr/bin/env python3
"""Engine cycle 23: download the data the analysis needs into data/engine/cycle23/raw/ (not in git).

Usage (from the repository root):
  python3 tools/engine_cycle23_fetch.py small [--dest DIR]           # annotations, CDF, positions, authors' GEO values (about 90 MB)
  python3 tools/engine_cycle23_fetch.py cel NAME [...] --dest DIR    # download named CEL files (verified against the manifest)
  python3 tools/engine_cycle23_fetch.py hash-all --dest DIR          # download every CEL file once into DIR, verify, delete

The 79 CEL files (32 Leiden tumours, 44 Munich tumours, 3 Leiden normal controls) total about 4.2 GB, and the root disk
has had only about 650 MB free, so CEL commands require --dest, which should be on /dev/shm (RAM disk). The analysis
downloads one array at a time, processes it and deletes it (see the plan, "Processing").
Every file is checked against the size and SHA-256 recorded when the plan was written, in
engine_cycle23_manifest.json next to this script; the script stops if that file is missing.
Partial downloads (.part) are always removed.
"""
import gzip, hashlib, json, os, sys, tempfile, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, "data", "engine", "cycle23", "raw")
GEO = "https://ftp.ncbi.nlm.nih.gov/geo"
EBI = "https://ftp.ebi.ac.uk/biostudies/fire"
ACC = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"

LEIDEN = [f"GSM{n}" for n in range(820994, 821026)]                    # GSE33153, 32 tumour biopsies
NORMALS = ["GSM566679", "GSM566716", "GSM566745"]                     # GSE22984 controls (quantile target only)
MUNICH = ["OS_005", "OS_011", "OS_016", "OS_017", "OS_021", "OS_022", "OS_026", "OS_028", "OS_029", "OS_034",
          "OS_037", "OS_038", "OS_045", "OS_046", "OS_049", "OS_050", "OS_053", "OS_072", "OS_076", "OS_080",
          "OS_081", "OS_083", "OS_084", "OS_085", "OS_086", "OS_087", "OS_088", "OS_089", "OS_098", "OS_102",
          "OS_103", "OS_110", "OS_113", "OS_115", "OS_118", "OS_120", "OS_124", "OS_127", "OS_137", "OS_148",
          "OS_151", "OS_156", "OS_157", "OS_160"]                       # E-MTAB-3034, 44 tumour biopsies

def cel_url(name):
    if name.startswith("GSM"):
        return f"{GEO}/samples/{name[:6]}nnn/{name}/suppl/{name}.CEL.gz", f"{name}.CEL.gz"
    return f"{EBI}/E-MTAB-/034/E-MTAB-3034/Files/{name}.CEL", f"{name}.CEL"

SMALL = {
    "GSE33153_series_matrix.txt.gz": f"{GEO}/series/GSE33nnn/GSE33153/matrix/GSE33153_series_matrix.txt.gz",
    "E-MTAB-3034.sdrf.txt": f"{EBI}/E-MTAB-/034/E-MTAB-3034/Files/E-MTAB-3034.sdrf.txt",
    "E-MTAB-3034.idf.txt": f"{EBI}/E-MTAB-/034/E-MTAB-3034/Files/E-MTAB-3034.idf.txt",
    "A-AFFY-142.cdf.gz": f"{EBI}/A-AFFY-/142/A-AFFY-142/Files/A-AFFY-142.cdf.gz",   # GenomeWideSNP_6 binary CDF
}
# Marker positions: GEO GPL6801 table (netaffx build 32, hg19), reduced to ID, chromosome, position, start, stop.
GPL_URL = f"{ACC}?acc=GPL6801&targ=self&form=text&view=data"
GPL_FILE = "GPL6801_positions.tsv.gz"
# Authors' processed values (built-in check only): GSE33153 per-sample Log2Ratio, kept for markers in these windows (hg19).
CHECK_WINDOWS = {"MYC": (8, 128247680, 129255197), "9p21": (9, 21302635, 22495323), "CDK4": (12, 57641510, 58646093)}
CHECK_FILE = "GSE33153_authors_log2ratio_windows.tsv.gz"

MANIFEST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine_cycle23_manifest.json")
if not os.path.exists(MANIFEST_PATH):
    raise SystemExit(f"manifest missing: {MANIFEST_PATH}; refusing to download unverified files")
MANIFEST = json.load(open(MANIFEST_PATH))

def _get(url, out, tries=6):
    for k in range(tries):
        try:
            h = hashlib.sha256(); n = 0
            with urllib.request.urlopen(url, timeout=300) as r, open(out + ".part", "wb") as f:
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b); h.update(b); n += len(b)
            os.replace(out + ".part", out)
            return n, h.hexdigest()
        except Exception as e:  # noqa: BLE001
            print(f"  retry {k + 1} for {url}: {e}", file=sys.stderr)
        finally:
            if os.path.exists(out + ".part"):
                os.remove(out + ".part")
    raise SystemExit(f"could not download {url}")

def _check(fname, n, sha, path=None):
    m = MANIFEST.get(fname)
    if m is None or m["bytes"] != n or m["sha256"] != sha:
        if path and os.path.exists(path):
            os.remove(path)
        raise SystemExit(f"{fname}: not in the manifest, or size/SHA-256 differs from the plan's copy ({n}, {sha})")
    print(f"{fname}\t{n}\t{sha}")

def _sha_file(p):
    h = hashlib.sha256(); n = 0
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b); n += len(b)
    return n, h.hexdigest()

def fetch_small(dest):
    os.makedirs(dest, exist_ok=True)
    for fname, url in SMALL.items():
        p = os.path.join(dest, fname)
        _check(fname, *_get(url, p), path=p)
    # GPL6801 positions (stream, keep five columns)
    out = os.path.join(dest, GPL_FILE)
    with urllib.request.urlopen(GPL_URL, timeout=900) as r, gzip.GzipFile(out, "wb", mtime=0) as g:
        hdr = None
        for raw in r:
            line = raw.decode("utf-8", "replace")
            if hdr is None:
                if line.startswith("ID\t"):
                    hdr = line.rstrip("\n").split("\t")
                    ix = [hdr.index(c) for c in ("ID", "Chromosome", "Physical Position", "RANGE_START", "RANGE_STOP")]
                    g.write(b"ID\tchr\tpos\tstart\tstop\n")
                continue
            if line.startswith("!"):
                break
            f = line.rstrip("\n").split("\t")
            if len(f) > max(ix):
                g.write(("\t".join(f[j] for j in ix) + "\n").encode())
    _check(GPL_FILE, *_sha_file(out))
    # authors' GEO Log2Ratio in the check windows (needs the positions file)
    pos = {}
    with gzip.open(out, "rt") as f:
        next(f)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 5 or not (p[0].startswith("SNP_A-") or p[0].startswith("CN_")):
                continue
            try:
                c = {"X": 23, "Y": 24}.get(p[1]) or int(p[1]); x = int(p[2]) if p[2].isdigit() else (int(p[3]) + int(p[4])) // 2
            except ValueError:
                continue
            for w, (wc, s, e) in CHECK_WINDOWS.items():
                if c == wc and s <= x <= e:
                    pos[p[0]] = w
    out2 = os.path.join(dest, CHECK_FILE)
    with gzip.GzipFile(out2, "wb", mtime=0) as g:
        g.write(b"gsm\tID\twindow\tLog2Ratio\n")
        for gsm in LEIDEN:
            with urllib.request.urlopen(f"{ACC}?acc={gsm}&targ=self&form=text&view=data", timeout=900) as r:
                started = False
                for raw in r:
                    line = raw.decode("utf-8", "replace")
                    if line.startswith("ID_REF"):
                        started = True; continue
                    if not started:
                        continue
                    if line.startswith("!"):
                        break
                    f = line.rstrip("\n").split("\t")
                    if f[0] in pos:
                        g.write(f"{gsm}\t{f[0]}\t{pos[f[0]]}\t{f[2]}\n".encode())
    _check(CHECK_FILE, *_sha_file(out2))

def fetch_cel(names, dest):
    os.makedirs(dest, exist_ok=True)
    paths = []
    for name in names:
        url, fname = cel_url(name)
        p = os.path.join(dest, fname)
        _check(fname, *_get(url, p), path=p)
        paths.append(p)
    return paths

def hash_all(dest):
    with tempfile.TemporaryDirectory(dir=dest) as td:
        for name in NORMALS + LEIDEN + MUNICH:
            url, fname = cel_url(name)
            p = os.path.join(td, fname)
            _check(fname, *_get(url, p), path=p)
            os.remove(p)

if __name__ == "__main__":
    args = sys.argv[1:]
    dest = None
    if "--dest" in args:
        i = args.index("--dest"); dest = args[i + 1]; del args[i:i + 2]
    if args and args[0] in ("cel", "hash-all") and dest is None:
        raise SystemExit("CEL files need --dest (use a directory on /dev/shm; the root disk is nearly full)")
    if not args or args[0] == "small":
        fetch_small(dest or DEST)
    elif args[0] == "cel":
        fetch_cel(args[1:], dest)
    elif args[0] == "hash-all":
        os.makedirs(dest, exist_ok=True)
        hash_all(dest)
    else:
        raise SystemExit(__doc__)
