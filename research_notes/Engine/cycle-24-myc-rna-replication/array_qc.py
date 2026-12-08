"""Outcome-blind per-array check of a GEO series matrix: log2 quartiles and 2%-trimmed raw mean of each array.
Reads no characteristics. Usage: python3 -I array_qc.py <series matrix>"""
import gzip, sys
import numpy as np
rows, tab = [], False
for line in gzip.open(sys.argv[1], "rt"):
    if line.startswith("!series_matrix_table_begin"): tab = True; continue
    if line.startswith("!series_matrix_table_end"): break
    if tab and not line.startswith('"ID_REF"'): rows.append([float(x) for x in line.rstrip().split("\t")[1:]])
raw = np.array(rows); A = np.log2(np.clip(raw, 1, None))
q = np.percentile(A, [25, 50, 75], axis=0); k = int(.02 * len(raw))
print("per-array log2 quartiles (25/50/75) across", len(raw), "probes; 2%-trimmed raw mean (MAS5 target 100):")
for i in range(A.shape[1]):
    print(i + 1, " ".join(f"{v:.2f}" for v in q[:, i]), f"trimmed-mean raw {np.mean(np.sort(raw[:, i])[k:-k]):.1f}")
