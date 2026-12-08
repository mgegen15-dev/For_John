"""Counts only: sample annotations and outcome counts for cycle 23 (no copy-number or RNA value is read).
Args: GSE33153 series matrix, E-MTAB-3034 SDRF, GSE21257 matrix, GSE33382 matrix, output csv."""
import gzip, sys, collections, csv, re

def header(p):
    rows = {}
    with gzip.open(p, "rt", errors="replace") as fh:
        for line in fh:
            if line.startswith("!series_matrix_table_begin"):
                break
            if line.startswith("!Sample_"):
                k, *v = line.rstrip("\n").split("\t")
                rows.setdefault(k, []).append([x.strip('"') for x in v])
    return rows

def chars(rows):
    out = None
    for v in rows.get("!Sample_characteristics_ch1", []):
        if out is None:
            out = [dict() for _ in v]
        for d, x in zip(out, v):
            if ": " in x:
                k, val = x.split(": ", 1); d[k] = val
    return out

L = header(sys.argv[1])
titles = L["!Sample_title"][0]; gsm = L["!Sample_geo_accession"][0]; ch = chars(L)
lid = [re.search(r"(L\d+)", t).group(1) for t in titles]
huv = [c.get("huvos grade", "") for c in ch]
def lei(h):
    return "poor" if h in ("1", "2", "1 or 2") else "good" if h in ("3", "4", "3 or 4") else "unknown"
lresp = [lei(h) for h in huv]
print("GSE33153 n", len(titles), "distinct L-IDs", len(set(lid)))
print(" Huvos field:", collections.Counter(huv))
print(" binary:", collections.Counter(lresp))
print(" gender:", collections.Counter(c.get("gender") for c in ch))
print(" matching expression:", collections.Counter(c.get("matching expression data") for c in ch))
print(" characteristic keys:", sorted({k for c in ch for k in c}))

S = list(csv.reader(open(sys.argv[2]), delimiter="\t"))
h = S[0]; body = S[1:]
ci = h.index("Characteristics[clinical information]"); fi = h.index("Array Data File"); si = h.index("Source Name")
def mun(v):
    v = v.lower()
    return "good" if "good responder" in v else "poor" if "poor responder" in v else "unknown"
mresp = [mun(r[ci]) for r in body]
print("E-MTAB-3034 n", len(body), "distinct sources", len({r[si] for r in body}), "files", len({r[fi] for r in body}))
print(" clinical information:", collections.Counter(r[ci] for r in body))
print(" binary:", collections.Counter(mresp))
print(" clinical history:", collections.Counter(r[h.index("Characteristics[clinical history]")] for r in body))
print(" array design:", collections.Counter(r[h.index("Array Design REF")] for r in body))

def lids(p):
    R = header(p)
    t = R["!Sample_title"][0]
    return {m.group(1) for x in t for m in [re.search(r"(L\d+)", x)] if m}, len(t)
g21, n21 = lids(sys.argv[3]); g82, n82 = lids(sys.argv[4])
s33 = set(lid)
print(f"GSE21257: {n21} samples, {len(g21)} L-IDs; overlap with GSE33153: {len(s33 & g21)}")
print(f"GSE33382: {n82} samples, {len(g82)} L-IDs; overlap with GSE33153: {len(s33 & g82)}")
ov21 = s33 & g21
print(" overlapping GSE21257 L-IDs, binary response counts in GSE33153:", collections.Counter(r for l, r in zip(lid, lresp) if l in ov21))
print(" GSE33153 L-IDs not in GSE33382:", sorted(s33 - g82))
with open(sys.argv[5], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cohort", "array", "patient_id", "in_GSE21257", "in_GSE33382", "response"])
    for a, b, r in zip(gsm, lid, lresp):
        w.writerow(["Leiden", a, b, int(b in g21), int(b in g82), r])
    for r, rr in zip(body, mresp):
        w.writerow(["Munich", r[fi], r[si], 0, 0, rr])
