"""Outcome-blind identity check: are any GSE87437 tumours the same patients as the Rizzoli (IOR-) samples of GSE21257?

Never reads a response, Huvos or survival field of either series. Excludes the plan's genes
(MYC, CCNE1, CDKN2A, MTAP) from every computation. Prints only sample-to-sample correlations
and sex-gene levels.
Usage: python3 -I identity_check.py <GSE87437 matrix> <GSE21257 matrix> <GPL570.annot.gz> <GPL10295.platform.txt>
"""
import gzip, re, sys
import numpy as np

EXCLUDE = {"MYC", "CCNE1", "CDKN2A", "MTAP"}
SEX = ["XIST", "RPS4Y1", "DDX3Y", "KDM5D", "EIF1AY", "UTY"]


def read(path, keep_fields):
    ids, info, expr, tab = [], None, {}, False
    with gzip.open(path, "rt", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            p = line.split("\t")
            if p[0] == "!Sample_geo_accession":
                ids = [v.strip('"') for v in p[1:]]
                info = [dict() for _ in ids]
            elif p[0] == "!Sample_title" and info is None:
                titles = [v.strip('"') for v in p[1:]]
            elif p[0] == "!Sample_characteristics_ch1":
                for i, v in enumerate(p[1:]):
                    v = v.strip('"')
                    if ":" in v:
                        k, val = v.split(":", 1)
                        if k.strip().lower() in keep_fields:
                            info[i][k.strip().lower()] = val.strip()
            elif p[0] == "!series_matrix_table_begin":
                tab = True
            elif p[0] == "!series_matrix_table_end":
                break
            elif tab and not p[0].startswith('"ID_REF"'):
                try:
                    expr[p[0].strip('"')] = np.array([float(x) if x not in ("", "null", "NA") else np.nan for x in p[1:]])
                except ValueError:
                    pass
    for i, t in enumerate(titles):
        info[i]["title"] = t
    return ids, info, expr


def pmap(path, col, gz):
    fh = gzip.open(path, "rt", errors="replace") if gz else open(path, errors="replace")
    out, hdr = {}, None
    for line in fh:
        p = line.rstrip("\n").split("\t")
        if hdr is None:
            if p[0] == "ID":
                hdr = p; ix = hdr.index(col)
            continue
        if len(p) > ix and p[ix].strip():
            syms = [s.strip() for s in re.split(r"///|,", p[ix])]
            if len(syms) == 1:                      # unique-gene probes only
                out.setdefault(syms[0], []).append(p[0])
    return out


def genes(expr, m):
    g = {}
    for sym, prs in m.items():
        best, bm = None, -np.inf
        for pr in prs:
            if pr in expr and np.all(np.isfinite(expr[pr])):
                mm = expr[pr].mean()
                if mm > bm:
                    best, bm = pr, mm
        if best is not None:
            v = expr[best]
            g[sym] = v
    mx = max(np.nanmax(v) for v in g.values())
    if mx > 100:
        g = {k: np.log2(np.clip(v, 1, None)) for k, v in g.items()}
    return g


a_ids, a_info, a_expr = read(sys.argv[1], {"sample id"})
b_ids, b_info, b_expr = read(sys.argv[2], {"gender"})
ga = genes(a_expr, pmap(sys.argv[3], "Gene symbol", True))
gb = genes(b_expr, pmap(sys.argv[4], "Symbol", False))
print("genes GSE87437", len(ga), "GSE21257", len(gb))

print("\nSex genes, GSE87437 (log2 MAS5):")
for i, inf in enumerate(a_info):
    print(inf["sample id"], " ".join(f"{s}={ga[s][i]:.1f}" for s in SEX if s in ga))
print("\nSex genes, GSE21257 IOR samples and recorded gender:")
for i, inf in enumerate(b_info):
    if inf["title"].startswith("IOR"):
        print(inf["title"], inf.get("gender"), " ".join(f"{s}={gb[s][i]:.1f}" for s in SEX if s in gb))

common = sorted((set(ga) & set(gb)) - EXCLUDE - set(SEX))
A = np.array([ga[g] for g in common]); B = np.array([gb[g] for g in common])
# expressed in both: above each cohort's median gene mean
ok = (A.mean(1) > np.median(A.mean(1))) & (B.mean(1) > np.median(B.mean(1)))
A, B = A[ok], B[ok]
za = (A - A.mean(1, keepdims=True)) / A.std(1, ddof=1, keepdims=True)
zb = (B - B.mean(1, keepdims=True)) / B.std(1, ddof=1, keepdims=True)
var = A.std(1) / A.std(1).mean() + B.std(1) / B.std(1).mean()
top = np.argsort(-var)[:2000]
za, zb = za[top], zb[top]
C = np.corrcoef(np.hstack([za, zb]).T)[: len(a_ids), len(a_ids):]
ior = [j for j, inf in enumerate(b_info) if inf["title"].startswith("IOR")]
non = [j for j in range(len(b_ids)) if j not in ior]
null = C[:, non].ravel()
print(f"\nGenes used: {len(top)} (common {len(common)}, expressed in both {ok.sum()})")
print(f"Null (GSE87437 x non-IOR GSE21257, {null.size} pairs): mean {null.mean():.3f}, sd {null.std():.3f}, 99th pct {np.percentile(null, 99):.3f}, max {null.max():.3f}")
for j in ior:
    col = C[:, j]
    o = np.argsort(-col)[:3]
    print(b_info[j]["title"], " | ".join(f'{a_info[i]["sample id"]} {col[i]:.3f}' for i in o))
print("\nBest IOR match for each GSE87437 sample (and its best non-IOR):")
for i, inf in enumerate(a_info):
    j = max(ior, key=lambda j: C[i, j]); k = max(non, key=lambda k: C[i, k])
    print(inf["sample id"], b_info[j]["title"], f"{C[i, j]:.3f}", "best non-IOR", f"{C[i, k]:.3f}")

# Hub-robust score: each pair's correlation standardised within its GSE87437 row (over all 53 GSE21257 samples)
# and within its GSE21257 column (over all 21 GSE87437 samples); the smaller of the two z-values is reported.
zr = (C - C.mean(1, keepdims=True)) / C.std(1, ddof=1, keepdims=True)
zc = (C - C.mean(0, keepdims=True)) / C.std(0, ddof=1, keepdims=True)
S = np.minimum(zr, zc)
print("\nTop 12 pairs by hub-robust score (min of row z and column z), all GSE21257 samples:")
flat = np.argsort(-S.ravel())[:12]
for f in flat:
    i, j = divmod(f, S.shape[1])
    print(f'{a_info[i]["sample id"]:10s} {b_info[j]["title"]:10s} r={C[i, j]:.3f} row_z={zr[i, j]:.2f} col_z={zc[i, j]:.2f}')
nonS = S[:, non].ravel()
print(f"Hub-robust score among non-IOR pairs: 99th pct {np.percentile(nonS, 99):.2f}, max {nonS.max():.2f}")
