"""Outcome-blind probe availability: for each plan gene, the GPL570 probes (cycle 15's gpl570_map rule), whether each is
present in the GSE87437 matrix without missing values, and which probe cycle 1's rule (highest mean over all 21 arrays) picks.
Reads no characteristics at all. Prints no per-sample values.
Usage: python3 -I probe_check.py <GSE87437 matrix> <GPL570.annot.gz>"""
import gzip, re, sys
import numpy as np
GENES = ["MYC", "CCNE1", "CDKN2A", "MTAP"]
expr, tab = {}, False
with gzip.open(sys.argv[1], "rt", errors="replace") as fh:
    for line in fh:
        if line.startswith("!series_matrix_table_begin"): tab = True; continue
        if line.startswith("!series_matrix_table_end"): break
        if tab and not line.startswith('"ID_REF"'):
            p = line.rstrip("\n").split("\t")
            expr[p[0].strip('"')] = np.array([float(x) if x not in ("", "null", "NA") else np.nan for x in p[1:]])
allv = np.concatenate(list(expr.values()))
print("probes", len(expr), "arrays", len(next(iter(expr.values()))), "missing values", int(np.isnan(allv).sum()),
      "min", np.nanmin(allv), "max", np.nanmax(allv), "array-wide median of log2(max(v,1))", round(float(np.median(np.log2(np.clip(allv, 1, None)))), 2))
out = {g: [] for g in GENES}
with gzip.open(sys.argv[2], "rt", errors="replace") as fh:
    hdr = None
    for line in fh:
        p = line.rstrip("\n").split("\t")
        if hdr is None:
            if p[0] == "ID": hdr = p; ix = hdr.index("Gene symbol")
            continue
        if len(p) > ix:
            syms = [s.strip() for s in re.split(r"///|,", p[ix])]
            for g in GENES:
                if g in syms: out[g].append((p[0], p[ix]))
pm = {k: np.nanmean(v) for k, v in expr.items()}
ranks = {k: r for r, k in enumerate(sorted(pm, key=pm.get))}
for g in GENES:
    best = max((pr for pr, _ in out[g] if pr in expr), key=lambda pr: pm[pr])
    print(f"\n{g}: {len(out[g])} probes")
    for pr, s in out[g]:
        ok = pr in expr and not np.isnan(expr[pr]).any()
        pct = 100 * ranks[pr] / len(pm) if pr in expr else float('nan')
        print(f"  {pr:14s} symbols={s:20s} present_no_missing={ok} mean_log2={np.log2(max(pm[pr],1)):.2f} percentile_of_probe_means={pct:.0f}{'  <- chosen' if pr == best else ''}")
