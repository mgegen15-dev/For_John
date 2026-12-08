"""Engine cycle 25: cell quality control, lineage classes from marker genes, and copy-number inference (method A).

numpy / scipy / pandas only. No panel gene (c25lib.PANEL) and no floor gene (PTPRC, PECAM1, COL1A1) is used anywhere in this file except to be excluded.
"""
import numpy as np
from scipy import sparse
from scipy.cluster.vq import kmeans2

from c25lib import PANEL, FLOOR_GENES, symbol_rows

SEED = 25
QC_MIN_UMI, QC_MIN_GENES, QC_MAX_MITO = 1000, 500, 0.20

MARKERS = {
    "lymphoid": ["CD3D", "CD3E", "CD2", "CD7", "NKG7", "CD79A", "MS4A1", "MZB1"],
    "myeloid": ["LYZ", "CD14", "CD68", "CSF1R", "C1QA", "C1QB", "FCGR3A", "AIF1", "S100A8", "S100A9", "TPSAB1", "CPA3"],
    "pan_immune": ["LAPTM5", "CORO1A", "CD52", "CD37", "CD53", "LCP1", "TYROBP", "FCER1G"],
    "endothelial": ["VWF", "CDH5", "CLDN5", "EMCN", "PLVAP", "ESAM"],
    "epithelial": ["EPCAM", "KRT8", "KRT18", "KRT19", "SFTPC", "SFTPB", "SFTPA1", "AGER", "SCGB1A1", "NAPSA"],
    "erythroid": ["HBB", "HBA1", "HBA2"],
    "mural": ["RGS5", "MYH11", "MCAM", "NOTCH3", "KCNJ8", "HIGD1B", "NDUFA4L2"],
    "mesenchymal": ["COL1A2", "COL3A1", "COL5A1", "COL5A2", "COL6A1", "COL6A2", "SPARC", "LUM", "DCN"],
    "osteoclast": ["ACP5", "CTSK", "MMP9", "ATP6V0D2"],
    "muscle": ["ACTA1", "MYL1", "MYLPF", "TNNT1", "TNNT3", "DES", "CKM", "MYF5", "MYF6", "MYOD1", "MYOG", "PAX7", "TTN", "MB"],
}
MURAL_MIN_CPM, MUSCLE_MIN_CPM, MESENCHYMAL_MIN_CPM = 1500.0, 2000.0, 2000.0
ALL_MARKERS = sorted({g for v in MARKERS.values() for g in v})
HELD_OUT = set(PANEL) | set(FLOOR_GENES)   # never used for cell typing or copy-number inference
assert not set(ALL_MARKERS) & HELD_OUT, "a marker gene is in the panel or is a floor gene"
AUTOSOMES = [f"chr{i}" for i in range(1, 23)]
MHC = ("chr6", 28_510_120, 33_480_577)


def qc_mask(m, symbol):
    umi = np.asarray(m.sum(axis=1)).ravel()
    ngene = np.asarray((m > 0).sum(axis=1)).ravel()
    mt = np.array([str(x).upper().startswith("MT-") for x in symbol])
    mito = np.asarray(m[:, np.flatnonzero(mt)].sum(axis=1)).ravel() / np.maximum(umi, 1)
    return (umi >= QC_MIN_UMI) & (ngene >= QC_MIN_GENES) & (mito <= QC_MAX_MITO)


def lognorm(m):
    """log1p of counts per 10,000, sparse."""
    tot = np.asarray(m.sum(axis=1)).ravel().astype(np.float64)
    x = sparse.diags(1e4 / tot) @ m.astype(np.float64)
    x.data = np.log1p(x.data)
    return x.tocsr()


def expression_clusters(m, symbol, n_hvg=2000, n_pc=30):
    """Over-clustering in expression space: top-variance genes, PCA, k-means. Panel genes are left out."""
    n = m.shape[0]
    x = lognorm(m)
    sym = np.array([str(s) for s in symbol])
    det = np.asarray((m > 0).sum(axis=0)).ravel()
    bad = np.array([s.upper().startswith(("MT-", "RPS", "RPL")) or s in HELD_OUT for s in sym])
    pool = np.flatnonzero((det >= 0.01 * n) & ~bad)
    mean = np.asarray(x[:, pool].mean(axis=0)).ravel()
    sq = np.asarray(x[:, pool].multiply(x[:, pool]).mean(axis=0)).ravel()
    var = sq - mean ** 2
    hv = pool[np.argsort(-var, kind="stable")[:n_hvg]]
    d = x[:, hv].toarray().astype(np.float32)
    d -= d.mean(axis=0)
    cov = (d.T @ d) / (n - 1)
    w, v = np.linalg.eigh(cov.astype(np.float64))
    v = v[:, np.argsort(-w)[:n_pc]]
    v *= np.sign(v[np.argmax(np.abs(v), axis=0), np.arange(v.shape[1])])
    pcs = d @ v.astype(np.float32)
    k = 40 if n >= 4000 else 20
    _, lab = kmeans2(pcs.astype(np.float64), k, iter=100, minit="++", seed=SEED)
    return lab, k


def marker_tables(m, symbol, lab, k, gene_id, gp):
    """Per cluster: cells, and per marker set the share of cells with >=2 of the set's genes detected and the summed CPM.
    Genes are matched by symbol; a symbol that occurs in more than one row is resolved by c25lib.symbol_rows (the row
    whose Ensembl ID carries the symbol in GENCODE v32). A marker gene that is not in the gene list is skipped."""
    sym = symbol_rows(symbol, gene_id, gp)
    tot = np.asarray(m.sum(axis=1)).ravel()
    out = {}
    for name, genes in MARKERS.items():
        idx = [sym[g] for g in genes if g in sym]
        sub = m[:, idx].tocsc()
        ndet = np.asarray((sub > 0).sum(axis=1)).ravel()
        cnt = np.asarray(sub.sum(axis=1)).ravel()
        out[name] = dict(ge1=np.array([(ndet[lab == c] >= 1).mean() if (lab == c).any() else 0 for c in range(k)]),
                         ge2=np.array([(ndet[lab == c] >= 2).mean() if (lab == c).any() else 0 for c in range(k)]),
                         cpm=np.array([cnt[lab == c].sum() / max(tot[lab == c].sum(), 1) * 1e6 for c in range(k)]),
                         ndet=ndet)
    return out


def cnv_gene_set(m, gene_id, symbol, gp):
    """Autosomal genes with a GENCODE v32 position and a mean count of at least 0.1 per cell, in genome order.
    Left out: the panel genes, the lineage marker genes, the MHC region, immunoglobulin and T-cell-receptor segments."""
    mean = np.asarray(m.mean(axis=0)).ravel()
    rows = []
    drop = HELD_OUT | set(ALL_MARKERS)
    for j, (g, s) in enumerate(zip(gene_id, symbol)):
        if mean[j] < 0.1 or g not in gp.index or s in drop:
            continue
        r = gp.loc[g]
        if r["chrom"] not in AUTOSOMES:
            continue
        if r["gene_type"].startswith(("IG_", "TR_")):
            continue
        if r["chrom"] == MHC[0] and r["end"] >= MHC[1] and r["start"] <= MHC[2]:
            continue
        rows.append((AUTOSOMES.index(r["chrom"]), int(r["start"]), j))
    rows.sort()
    chrom = np.array([r[0] for r in rows])
    start = np.array([r[1] for r in rows])
    cols = np.array([r[2] for r in rows])
    return cols, chrom, start


def _smooth(r, chrom, window=101):
    """Moving average over `window` neighbouring genes within each chromosome; windows are truncated at chromosome ends."""
    out = np.empty_like(r)
    h = window // 2
    for c in np.unique(chrom):
        ix = np.flatnonzero(chrom == c)
        seg = r[:, ix].astype(np.float64)
        cs = np.concatenate([np.zeros((seg.shape[0], 1)), np.cumsum(seg, axis=1)], axis=1)
        n = len(ix)
        lo = np.clip(np.arange(n) - h, 0, n)
        hi = np.clip(np.arange(n) + h + 1, 0, n)
        out[:, ix] = ((cs[:, hi] - cs[:, lo]) / (hi - lo)).astype(r.dtype)
    return out


def cnv_profiles(m, cols, chrom, ref_groups, window=101, clip=3.0, chunk=4000):
    """Method A profiles. ref_groups: {name: index array of baseline reference cells}. Returns cells x genes float32."""
    tot = np.asarray(m.sum(axis=1)).ravel().astype(np.float64)
    sub = m[:, cols].tocsr()
    n, g = sub.shape

    def block(ix):
        x = sub[ix].toarray().astype(np.float64)
        x = np.log2(1.0 + 1e4 * x / tot[ix, None])
        return x

    # step c: gene-wise reference mean = unweighted mean of the reference groups' means
    gm = []
    for name, ix in ref_groups.items():
        acc = np.zeros(g)
        for i in range(0, len(ix), chunk):
            acc += block(ix[i:i + chunk]).sum(axis=0)
        gm.append(acc / len(ix))
    mu = np.mean(gm, axis=0)
    prof = np.empty((n, g), dtype=np.float32)
    for i in range(0, n, chunk):
        ix = np.arange(i, min(i + chunk, n))
        r = np.clip(block(ix) - mu, -clip, clip)
        s = _smooth(r, chrom, window)
        s -= np.median(s, axis=1, keepdims=True)
        prof[ix] = s.astype(np.float32)
    # step g: bounds from the reference groups' mean smoothed profiles
    b = np.vstack([prof[ix].mean(axis=0) for ix in ref_groups.values()])
    lo, hi = b.min(axis=0), b.max(axis=0)
    prof = np.where(prof > hi, prof - hi, np.where(prof < lo, prof - lo, 0.0)).astype(np.float32)
    return prof


def arm_table(gp_rows_chrom, start, centromeres):
    """Chromosome arm label per gene (p or q) from fixed GRCh38 centromere midpoints."""
    return np.array([f"{c + 1}{'p' if s < centromeres[c] else 'q'}" for c, s in zip(gp_rows_chrom, start)])


# GRCh38 centromere midpoints (Mb), chromosomes 1-22; general reference values, used only to label arms.
CENTROMERE_MB = [123.4, 93.9, 90.9, 50.0, 48.8, 59.8, 60.1, 45.2, 43.0, 39.8, 53.4, 35.5, 17.7, 17.2, 19.0, 36.8, 25.1,
                 18.5, 26.2, 28.1, 12.0, 15.0]


def assign_lineage(mt, lab, k):
    """Cluster-level lineage from summed marker CPM (see the plan, "Cell classes"). Returns one label per cluster."""
    cpm = {name: mt[name]["cpm"] for name in MARKERS}
    out = np.array(["other"] * k, dtype=object)
    n = np.array([(lab == c).sum() for c in range(k)])
    has = n > 0

    def level(name, floor):
        v = np.where(has, cpm[name], 0.0)
        top = v.max()
        if top < floor:
            return np.zeros(k, bool), np.zeros(k, bool)
        return v >= max(0.25 * top, floor), (v > 0.10 * top) & (v < max(0.25 * top, floor))

    imm, imm_mid = level("pan_immune", 1000.0)
    endo, endo_mid = level("endothelial", 1000.0)
    epi, epi_mid = level("epithelial", 2000.0)
    ery = np.where(has, cpm["erythroid"], 0.0) >= 100000.0
    for c in range(k):
        if not has[c]:
            out[c] = "empty"
            continue
        hits = [name for name, flag in (("immune", imm[c]), ("endothelial", endo[c]), ("epithelial", epi[c]), ("erythroid", ery[c])) if flag]
        if len(hits) > 1:
            out[c] = "mixed"
        elif len(hits) == 1:
            if hits[0] == "immune":
                if cpm["lymphoid"][c] > cpm["myeloid"][c]:
                    out[c] = "lymphoid"
                elif cpm["osteoclast"][c] > cpm["myeloid"][c]:
                    out[c] = "osteoclast"
                else:
                    out[c] = "myeloid"
            else:
                out[c] = hits[0]
        elif imm_mid[c] or endo_mid[c] or epi_mid[c]:
            out[c] = "mixed"
    # non-reference clusters: mural if the mural marker sum is high, else muscle if the skeletal-muscle sum is high,
    # else mesenchymal ("other" if none)
    nonref = np.array([o == "other" for o in out])
    if nonref.any():
        for c in np.flatnonzero(nonref):
            if cpm["mural"][c] >= MURAL_MIN_CPM and cpm["mural"][c] >= 0.25 * np.where(has, cpm["mural"], 0).max():
                out[c] = "mural"
            elif cpm["muscle"][c] >= MUSCLE_MIN_CPM:
                out[c] = "muscle"
            elif cpm["mesenchymal"][c] >= MESENCHYMAL_MIN_CPM:
                out[c] = "mesenchymal"
    return out
