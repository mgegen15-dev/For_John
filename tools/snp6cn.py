"""Minimal total-copy-number processing for Affymetrix SNP 6.0 arrays (numpy only; used by engine cycle 23).

It follows the steps of standard total-copy-number processing (as in CRMA), using only files reachable from this
environment: the CDF (ArrayExpress A-AFFY-142, indexed by snp6_cel.parse_cdf) and marker positions from GEO GPL6801
(netaffx build 32, hg19 = GRCh37). Steps, as in the cycle 23 plan ("Processing"):

  probe intensities (SNP and CN markers) -> log2 -> quantile-normalised to one fixed target distribution
  -> marker signal theta (SNP: median of allele-A probes + median of allele-B probes, linear scale; CN: the one probe)
  -> log2 ratio against a reference (cycle 23: the per-marker median theta of the cohort's tumours)
  -> re-centred on the array's median over autosomal markers.

There is no allele-specific model, purity or ploidy estimate: values are relative to the tumour's typical copy number.
"""
import gzip

import numpy as np

import snp6_cel

CHROM = {str(k): k for k in range(1, 23)}
CHROM.update({"X": 23, "Y": 24, "MT": 25, "M": 25})


def read_positions(path):
    """{marker id: (chromosome string, position)} from the reduced GPL6801 table (ID, chr, pos, start, stop).
    Where "Physical Position" is empty, the midpoint of RANGE_START-RANGE_STOP is used."""
    pos = {}
    with gzip.open(path, "rt") as fh:
        next(fh)
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) < 5 or not (f[0].startswith("SNP_A-") or f[0].startswith("CN_")):
                continue
            i, c, p, s, e = f[:5]
            try:
                p = int(p) if p.isdigit() else (int(s) + int(e)) // 2
            except ValueError:
                continue
            if c in ("", "null", "---"):
                continue
            pos[i] = (c, p)
    return pos


class Design:
    """Markers (SNP_A-* and CN_* units with a position) and the probe-to-marker map.

    Markers are kept in CDF unit order; `order` gives genome order (chromosome, then position)."""

    def __init__(self, index_npz, positions_tsv_gz):
        d = np.load(index_npz)
        names, unit, block, cell = d["names"], d["unit"], d["block"], d["cell"]
        is_marker = np.char.startswith(names, "SNP_A-") | np.char.startswith(names, "CN_")
        pos = read_positions(positions_tsv_gz)
        keep = np.array([m and (n in pos) for m, n in zip(is_marker, names)])
        self.marker_units = np.nonzero(keep)[0]
        self.names = names[self.marker_units]
        self.chr = np.array([CHROM.get(pos[n][0], 0) for n in self.names], np.int8)
        self.pos = np.array([pos[n][1] for n in self.names], np.int64)
        self.is_snp = np.char.startswith(self.names, "SNP_")
        self.n = len(self.marker_units)
        self.order = np.lexsort((self.pos, self.chr))
        self.auto = (self.chr >= 1) & (self.chr <= 22)
        remap = -np.ones(len(names), np.int64)
        remap[self.marker_units] = np.arange(self.n)
        pm = remap[unit]
        sel = pm >= 0
        p_cell, p_marker, p_block = cell[sel], pm[sel], block[sel]
        o = np.lexsort((p_block, p_marker))              # probes grouped by (marker, allele block)
        self.p_cell, p_marker, p_block = p_cell[o], p_marker[o], p_block[o]
        key = p_marker * 2 + p_block
        self.g_start = np.r_[0, np.nonzero(np.diff(key))[0] + 1]
        self.g_marker = p_marker[self.g_start]
        self.g_len = np.diff(np.r_[self.g_start, len(key)])

    def probe_log2(self, path):
        """log2 intensities of the marker probes of one CEL file (floor 1 before the log)."""
        x, _, _ = snp6_cel.read_cel(path)
        return np.log2(np.maximum(x[self.p_cell], 1.0)).astype(np.float32)

    def theta(self, lq):
        """Marker signal on the linear scale: per allele block, the median of its probes; then summed over blocks."""
        lin = np.exp2(lq.astype(np.float64))
        med = np.empty(len(self.g_start))
        for L in np.unique(self.g_len):
            gi = np.nonzero(self.g_len == L)[0]
            idx = self.g_start[gi][:, None] + np.arange(L)[None, :]
            med[gi] = np.median(lin[idx], axis=1)
        th = np.zeros(self.n)
        np.add.at(th, self.g_marker, med)
        return th

    def window(self, chrom, start, end, flank=100_000):
        """Boolean mask of markers within [start - flank, end + flank] on a chromosome (GRCh37)."""
        return (self.chr == chrom) & (self.pos >= start - flank) & (self.pos <= end + flank)


def quantile_normalise(l, target_sorted):
    """Give the array's probe values the fixed target distribution (ties broken by position, stable)."""
    r = np.argsort(l, kind="stable")
    out = np.empty_like(l)
    out[r] = target_sorted
    return out


def recentre(m, auto):
    return m - np.median(m[auto])


def dlrs(m, D):
    """Derivative log-ratio spread: IQR of differences between neighbouring autosomal markers (genome order,
    within each chromosome), divided by 1.349 and by sqrt(2)."""
    o = D.order[D.auto[D.order]]
    d = np.diff(m[o].astype(np.float64))
    same = np.diff(D.chr[o]) == 0
    q75, q25 = np.percentile(d[same], [75, 25])
    return float((q75 - q25) / 1.349 / np.sqrt(2))


def bin_medians(m, D, min_markers=50):
    """Medians of autosomal 1-Mb bins with at least `min_markers` markers."""
    sel = D.auto
    b = D.chr[sel].astype(np.int64) * 1000 + D.pos[sel] // 1_000_000
    o = np.argsort(b, kind="stable")
    b, v = b[o], m[sel][o]
    st = np.r_[0, np.nonzero(np.diff(b))[0] + 1]
    ln = np.diff(np.r_[st, len(b)])
    keep = ln >= min_markers
    return np.array([np.median(v[s:s + n]) for s, n in zip(st[keep], ln[keep])])


def profile_sd(m, D):
    """Tumour-signal measure of the plan: SD (population) of the autosomal 1-Mb bin medians."""
    return float(np.std(bin_medians(m, D)))
