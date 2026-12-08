"""Read Affymetrix Genome-Wide Human SNP 6.0 files with numpy only (used by engine cycle 23).

Two readers, written from the Affymetrix Fusion SDK file-format descriptions, because the standard SNP6 tools
(aroma.affymetrix, Bioconductor pd.genomewidesnp.6, rawcopy, PennCNV) could not be installed in this environment:

- `read_cel(path)`: CEL intensities, XDA binary version 4 (GEO GSE33153, GSE22984) or Command Console "Calvin"
  generic format (ArrayExpress E-MTAB-3034), gzipped or not. Returns a float32 array in cell-index order
  (y * ncol + x), with ncol and nrow. Text CEL files are not handled.
- `parse_cdf(path, out)`: the binary (XDA version 1) GenomeWideSNP_6 CDF (ArrayExpress A-AFFY-142), gzipped or not,
  into a compact npz index: unit names, unit types, and for every probe its cell index, unit and block (allele).

Checks made when the cycle was planned (research_notes/Engine/cycle-23-9p21-response/, notes): every CDF cell is in
bounds and distinct (6,706,495 probes in 1,856,069 units); probe log2 intensities of a Leiden (XDA) and a Munich
(Calvin) array correlate 0.71, so the cell order is the same in both formats.
"""
import gzip
import struct
import sys

import numpy as np


def _read(path):
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rb") as f:
        return f.read()


# ---------------------------------------------------------------- CEL, XDA version 4
def read_xda(b):
    magic, version, ncol, nrow, ncells = struct.unpack_from("<iiiii", b, 0)
    assert magic == 64 and version == 4, (magic, version)
    p = 20
    for _ in range(3):                      # header text, algorithm name, algorithm parameters
        n = struct.unpack_from("<i", b, p)[0]
        p += 4 + n
    p += 16                                 # cell margin, number of outliers, masked cells, sub-grids
    dt = np.dtype([("i", "<f4"), ("sd", "<f4"), ("np", "<i2")])
    arr = np.frombuffer(b, dtype=dt, count=ncells, offset=p)
    return arr["i"].astype(np.float32), ncol, nrow


# ---------------------------------------------------------------- CEL, Command Console (Calvin)
def _wstr(b, p):
    n = struct.unpack_from(">i", b, p)[0]
    p += 4
    return b[p:p + 2 * n].decode("utf-16-be").rstrip("\x00"), p + 2 * n


def _str(b, p):
    n = struct.unpack_from(">i", b, p)[0]
    p += 4
    return b[p:p + n], p + n


def _header(b, p, params):
    _, p = _str(b, p)
    _, p = _str(b, p)
    _, p = _wstr(b, p)
    _, p = _wstr(b, p)
    npar = struct.unpack_from(">i", b, p)[0]
    p += 4
    for _ in range(npar):
        name, p = _wstr(b, p)
        val, p = _str(b, p)
        typ, p = _wstr(b, p)
        params.setdefault(name, (val, typ))
    npa = struct.unpack_from(">i", b, p)[0]
    p += 4
    for _ in range(npa):                    # parent headers
        p = _header(b, p, {})
    return p


def read_calvin(b):
    assert b[0] == 59 and b[1] == 1, (b[0], b[1])
    ngroups, gpos = struct.unpack_from(">iI", b, 2)
    params = {}
    _header(b, 10, params)
    ncol = struct.unpack(">i", params["affymetrix-cel-cols"][0][:4])[0]
    nrow = struct.unpack(">i", params["affymetrix-cel-rows"][0][:4])[0]
    p = gpos
    for _ in range(ngroups):
        nextg, dpos, nds = struct.unpack_from(">IIi", b, p)
        q = dpos
        for _ in range(nds):
            first, nextd = struct.unpack_from(">II", b, q)
            r = q + 8
            name, r = _wstr(b, r)
            npar = struct.unpack_from(">i", b, r)[0]
            r += 4
            for _ in range(npar):
                _, r = _wstr(b, r)
                _, r = _str(b, r)
                _, r = _wstr(b, r)
            ncols = struct.unpack_from(">I", b, r)[0]
            r += 4
            cols = []
            for _ in range(ncols):
                cname, r = _wstr(b, r)
                cols.append((cname, b[r], struct.unpack_from(">i", b, r + 1)[0]))
                r += 5
            nrows = struct.unpack_from(">I", b, r)[0]
            if name == "Intensity":
                assert ncols == 1 and cols[0][2] == 4 and nrows == ncol * nrow, cols
                return np.frombuffer(b, dtype=">f4", count=nrows, offset=first).astype(np.float32), ncol, nrow
            q = nextd
        p = nextg
    raise ValueError("no Intensity data set")


def read_cel(path):
    b = _read(path)
    if b[0] == 64:
        return read_xda(b)
    if b[0] == 59:
        return read_calvin(b)
    raise ValueError("unsupported CEL format (text CEL not handled)")


# ---------------------------------------------------------------- CDF, XDA version 1
def parse_cdf(path, out):
    b = memoryview(_read(path))
    magic, version, ncol, nrow, nunits, nqc, reflen = struct.unpack_from("<iiHHiii", b, 0)
    assert magic == 67, magic
    off = 24 + reflen
    names = np.frombuffer(b[off:off + 64 * nunits], dtype="S64").astype("U64")
    off += 64 * nunits + 4 * nqc            # skip QC-unit offsets
    upos = np.frombuffer(b[off:off + 4 * nunits], dtype="<i4")
    cell_dt = np.dtype([("atom", "<i4"), ("x", "<u2"), ("y", "<u2"), ("idx", "<i4"), ("pb", "S1"), ("tb", "S1")])
    utype = np.zeros(nunits, np.int16)
    cells, units, blocks = [], [], []
    for u in range(nunits):
        p = int(upos[u])
        ut, _direction, _natoms, nblocks, _ncells, _unum, _cpa = struct.unpack_from("<HBiiiiB", b, p)
        utype[u] = ut
        p += 20
        for k in range(nblocks):
            _bat, bnc, _bcpa, _bdir, _bfirst, _ = struct.unpack_from("<iiBBii", b, p)
            p += 18 + 64
            arr = np.frombuffer(b[p:p + 14 * bnc], dtype=cell_dt)
            p += 14 * bnc
            cells.append(arr["y"].astype(np.int32) * ncol + arr["x"].astype(np.int32))
            units.append(np.full(bnc, u, np.int32))
            blocks.append(np.full(bnc, k, np.int8))
    cell, unit, block = np.concatenate(cells), np.concatenate(units), np.concatenate(blocks)
    assert cell.min() >= 0 and cell.max() < ncol * nrow and len(np.unique(cell)) == len(cell)
    np.savez(out, names=names, utype=utype, cell=cell, unit=unit, block=block, ncol=ncol, nrow=nrow)
    return {"units": int(nunits), "probes": int(len(cell)), "ncol": int(ncol), "nrow": int(nrow)}


if __name__ == "__main__":
    print(parse_cdf(sys.argv[1], sys.argv[2]))
