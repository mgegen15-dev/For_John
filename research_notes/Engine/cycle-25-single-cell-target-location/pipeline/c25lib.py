"""Engine cycle 25, shared code: reading the 10x count matrices and the sample table.

Written for the outcome-free feasibility run (planning). Uses numpy, scipy and pandas only.
Downloaded files are untrusted: run with `python3 -I`, and keep this file outside the download folder.
"""
import gzip
import io
import os
import re
import tarfile

import numpy as np
import pandas as pd
from scipy import sparse

# The fixed gene panel of the pre-registration (never used for cell typing or copy-number inference).
PANEL = ["LRRC15", "CD276", "GPNMB", "PTK7", "KDR", "PDGFRA", "PDGFRB", "KIT", "VEGFA", "MET", "CXCR4",
         "IL1A", "IL1B", "IL6", "CXCL8", "DKK1", "PTK2"]
PRIMARY = ["LRRC15", "CD276"]
FLOOR_GENES = ["PTPRC", "PECAM1", "COL1A1"]
# Control genes of the pre-registration. They are read by the analysis script only, after stage 1.
NEGATIVE_CONTROL = ["C1orf43", "CHMP2A", "EMC7", "GPI", "PSMB2", "PSMB4", "RAB7A", "REEP5", "SNRPD3", "VCP", "VPS29"]   # C5
POSITIVE_CONTROL = ["MKI67", "TOP2A"]            # C7: their reads are summed and treated as one gene
# Chemotherapy groups (secondary analysis 8), fixed in the pre-registration. "chemo_before" is one of these four.
CHEMO_GROUPS = ["yes", "no", "in the record, timing not stated", "not stated"]

# sample table: cohort, sample id, patient id, lesion, chemotherapy before sampling (group and source), library type,
# archive, member prefix. The chemotherapy fields are labels for the report; stage 1 does not read them.
SAMPLES = []
_L152 = {"BC2": "primary", "BC3": "primary", "BC5": "primary", "BC6": "primary", "BC16": "primary",
         "BC21": "primary", "BC22": "primary", "BC10": "lung metastasis", "BC17": "lung metastasis",
         "BC11": "recurrence", "BC20": "recurrence"}
for s, les in _L152.items():
    SAMPLES.append(dict(cohort="GSE152048", sample=s, patient="GSE152048_" + s, lesion=les, chemo_before="yes",
                        chemo_source="paper (PMID 33303760): all patients had chemotherapy before surgery",
                        library="cells, 3' v2/v3", archive=f"GSE152048_{s}.matrix.tar.gz", prefix=f"{s}/"))
for i, gsm in enumerate(["GSM4952363", "GSM4952364", "GSM4952365", "GSM5155198", "GSM5155199", "GSM5155200"], 1):
    SAMPLES.append(dict(cohort="GSE162454", sample=f"OS_{i}", patient=f"GSE162454_OS_{i}", lesion="primary",
                        chemo_before="no", chemo_source="paper (PMID 34367994): sampled before any chemotherapy",
                        library="cells, 3' v3", archive="GSE162454_RAW.tar", prefix=f"{gsm}_OS_{i}_"))
for gsm, lib in [("GSM9030790", "INT_CL19004"), ("GSM9030791", "INT_CL19005"), ("GSM9030792", "INT_CL21001"),
                 ("GSM9030793", "NC_OS.C.21.BC.OCT"), ("GSM9030794", "NC_OS.C.32.BX"), ("GSM9030795", "NC_OS.C.33.BX")]:
    SAMPLES.append(dict(cohort="GSE299023", sample=lib, patient="GSE299023_" + lib, lesion="primary", chemo_before="no",
                        chemo_source="GEO series record: treatment-naive biopsies",
                        library="cells, 3'", archive="GSE299023_RAW.tar", prefix=f"{gsm}_{lib}_"))
# GSE318840: every sample record has a GEO field "treatment": "Surgery" (the two untreated primaries) or
# "Chemotherapy, surgery" (the other six). The field gives no dates. For the two treated primaries the series record
# says "post-chemotherapy"; for the recurrences and the lung metastases it does not say whether the chemotherapy came
# before this sample.
_TIMING = "in the record, timing not stated"
for gsm, tag, les, chemo in [("GSM9504297", "Naive1", "primary", "no"), ("GSM9504298", "Naive2", "primary", "no"),
                             ("GSM9504299", "Treated1", "primary", "yes"), ("GSM9504300", "Treated2", "primary", "yes"),
                             ("GSM9504301", "Recurrent1", "recurrence", _TIMING),
                             ("GSM9504302", "Recurrent2", "recurrence", _TIMING),
                             ("GSM9504303", "Metastasis1", "lung metastasis", _TIMING),
                             ("GSM9504304", "Metastasis2", "lung metastasis", _TIMING)]:
    SAMPLES.append(dict(cohort="GSE318840", sample=tag, patient="GSE318840_" + tag, lesion=les, chemo_before=chemo,
                        chemo_source='GEO sample field "treatment": ' + ("Surgery" if chemo == "no" else "Chemotherapy, surgery"),
                        library="cells, fixed RNA (probe-based)", archive="GSE318840_RAW.tar",
                        prefix=f"{gsm}_Fixed_RNA_Osteosarcoma_{tag}_"))
# GSE270231: two patients have two samples each, from different lung lobes (GEO sample titles). GEO describes the
# first four libraries as "3' single cell RNAseq" and the last three as "single nuclei RNAseq"; the files of the last
# five also list chromatin peaks.
_PEAKS = "GEO: 3' single-cell RNA; file also lists chromatin peaks (cells or nuclei not established)"
_NUC = "GEO: single nuclei; file also lists chromatin peaks"
for gsm, tag, pat, lib in [("GSM8337654", "S0058", "NCHS-009", "cells, 3'"), ("GSM8337655", "S0059", "NCHS-009", "cells, 3'"),
                           ("GSM8337656", "S0217", "NCHS-015", _PEAKS), ("GSM8337657", "S0218", "NCHS-015", _PEAKS),
                           ("GSM8337658", "SC069", "SC069", _NUC), ("GSM8337659", "SC072", "SC072", _NUC),
                           ("GSM8337660", "SC073", "SC073", _NUC)]:
    SAMPLES.append(dict(cohort="GSE270231", sample=tag, patient="GSE270231_" + pat, lesion="lung metastasis",
                        chemo_before="not stated", chemo_source="not in the GEO record", library=lib,
                        archive="GSE270231_RAW.tar", prefix=f"{gsm}_{tag}_10x_matrices.tar.gz"))
assert all(x["chemo_before"] in CHEMO_GROUPS for x in SAMPLES)


def _members(raw_dir, s):
    """Return {'matrix': bytes, 'features': bytes, 'barcodes': bytes} for one sample, read from its archive."""
    path = os.path.join(raw_dir, s["archive"])
    out = {}
    if s["cohort"] == "GSE270231":                      # a tar of per-sample tar.gz files
        with tarfile.open(path) as outer:
            inner = outer.extractfile(s["prefix"]).read()
        with tarfile.open(fileobj=io.BytesIO(inner), mode="r:gz") as tf:
            for m in tf.getmembers():
                b = os.path.basename(m.name)
                if b.startswith("._") or not m.isfile():
                    continue
                for key in ("matrix", "features", "barcodes", "genes"):
                    if b.startswith(key):
                        out["features" if key == "genes" else key] = tf.extractfile(m).read()
        return out
    mode = "r:gz" if path.endswith(".gz") else "r"
    with tarfile.open(path, mode) as tf:
        for m in tf.getmembers():
            if not m.isfile() or not m.name.startswith(s["prefix"]):
                continue
            b = m.name[len(s["prefix"]):]
            if b.startswith("._") or "/" in b:
                continue
            for key in ("matrix", "features", "barcodes", "genes"):
                if b.startswith(key):
                    out["features" if key == "genes" else key] = tf.extractfile(m).read()
    return out


def _maybe_gunzip(b):
    return gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b


def read_sample(raw_dir, s):
    """Counts as a cells x genes CSR matrix (int32), with gene ids, gene symbols and barcodes."""
    mem = _members(raw_dir, s)
    feat = pd.read_csv(io.BytesIO(_maybe_gunzip(mem["features"])), sep="\t", header=None, dtype=str)
    gene_id = feat[0].str.replace(r"\.\d+$", "", regex=True).values
    symbol = (feat[1] if feat.shape[1] > 1 else feat[0]).values
    barcodes = pd.read_csv(io.BytesIO(_maybe_gunzip(mem["barcodes"])), sep="\t", header=None, dtype=str)[0].values
    raw = _maybe_gunzip(mem["matrix"])
    del mem
    # MatrixMarket coordinate file: comment lines start with %, then "n_genes n_cells n_entries"
    pos = 0
    while raw[pos:pos + 1] == b"%":
        pos = raw.index(b"\n", pos) + 1
    end = raw.index(b"\n", pos)
    n_genes, n_cells, n_entries = map(int, raw[pos:end].split())
    df = pd.read_csv(io.BytesIO(raw[end + 1:]), sep=r"\s+", header=None, names=["g", "c", "v"],
                     dtype={"g": np.int32, "c": np.int32, "v": np.float32}, engine="c")
    del raw
    assert len(df) == n_entries, (len(df), n_entries)
    m = sparse.csr_matrix((df["v"].values.astype(np.int32), (df["c"].values - 1, df["g"].values - 1)),
                          shape=(n_cells, n_genes), dtype=np.int32)
    del df
    assert len(gene_id) == n_genes and len(barcodes) == n_cells, (len(gene_id), n_genes, len(barcodes), n_cells)
    if feat.shape[1] > 2:                               # multiome files also list chromatin peaks: keep RNA rows only
        keep = (feat[2] == "Gene Expression").values
        if not keep.all():
            m = m[:, np.flatnonzero(keep)]
            gene_id, symbol = gene_id[keep], symbol[keep]
    return m, gene_id, symbol, barcodes


def symbol_rows(symbol, gene_id, gp):
    """{gene symbol: row of this gene list}. Genes are matched by symbol. Where a symbol occurs in more than one row,
    the first row whose Ensembl ID carries that symbol in GENCODE v32 is used (gp: load_gene_positions); if no row
    does, the first row. Example: RGS5 occurs twice in the 33,538-row and 33,694-row lists; ENSG00000143248 (the
    protein-coding gene) is used, not ENSG00000232995 (an overlapping non-coding gene)."""
    rows = {}
    for i, s in enumerate(symbol):
        rows.setdefault(str(s), []).append(i)
    out = {}
    for s, ix in rows.items():
        if len(ix) > 1:
            ok = [i for i in ix if gene_id[i] in gp.index and gp.at[gene_id[i], "gene_name"] == s]
            out[s] = ok[0] if ok else ix[0]
        else:
            out[s] = ix[0]
    return out


def load_gene_positions(path):
    """gene_positions_gencode_v32.tsv -> DataFrame indexed by Ensembl gene id (first record kept if repeated)."""
    gp = pd.read_csv(path, sep="\t", dtype={"chrom": str})
    gp = gp.drop_duplicates("gene_id").set_index("gene_id")
    return gp
