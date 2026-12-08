"""Engine cycle 25: malignant-cell calls from inferred copy number, methods A and B.

Method A needs numpy / scipy / pandas only. Method B needs infercnvpy 0.7.0 (with scanpy and anndata).
No panel gene (c25lib.PANEL) is read here: both methods work on the gene set from c25cells.cnv_gene_set.
"""
import numpy as np

import c25cells as C

REF_KINDS = ["lymphoid", "myeloid", "osteoclast", "endothelial"]
NOT_QUERY = ["mixed", "erythroid", "epithelial", "empty"]


def split_roles(lin, seed=C.SEED):
    """baseline (80%), calibration (10%) and test (10%) reference cells per reference class; the rest are query or excluded."""
    rng = np.random.default_rng(seed)
    role = np.array(["query"] * len(lin), dtype=object)
    for kd in REF_KINDS:
        ix = np.flatnonzero(lin == kd)
        perm = rng.permutation(ix)
        nb = int(round(0.8 * len(ix)))
        role[perm[:nb]] = "baseline"
        rest = perm[nb:]
        role[rest[: len(rest) // 2]] = "calib"
        role[rest[len(rest) // 2:]] = "test"
    role[np.isin(lin, NOT_QUERY)] = "excluded"
    groups = {kd: np.flatnonzero((lin == kd) & (role == "baseline")) for kd in REF_KINDS}
    groups = {a: b for a, b in groups.items() if len(b) >= 20}
    # reference classes too small to serve as a baseline group are excluded, not queried
    for kd in REF_KINDS:
        if kd not in groups:
            role[lin == kd] = "excluded"
    return role.astype(str), groups


def _corr(P, T):
    Pc = P.astype(np.float64) - P.mean(axis=1, keepdims=True)
    Tc = T - T.mean()
    den = np.sqrt((Pc ** 2).sum(axis=1)) * np.sqrt((Tc ** 2).sum())
    return (Pc @ Tc) / np.maximum(den, 1e-12)


def _split_half_r(P, members, rng):
    """Correlation of every cell with the mean profile of `members`; members are scored against the half they are not in."""
    perm = rng.permutation(members)
    a, b = perm[: len(perm) // 2], perm[len(perm) // 2:]
    T = P[members].mean(axis=0).astype(np.float64)
    R = _corr(P, T)
    R[a] = _corr(P[a], P[b].mean(axis=0).astype(np.float64))
    R[b] = _corr(P[b], P[a].mean(axis=0).astype(np.float64))
    return R, T


Z_NON, Z_MAL = 1.645, 3.0


def robust_thresholds(r_cal):
    """Centre m and robust spread s (1.4826 x median absolute deviation) of R in the calibration reference cells.
    Non-malignant: R <= m + 1.645 s. Malignant: R > m + 3 s. A contaminated upper tail does not move them."""
    m = float(np.median(r_cal))
    s = float(1.4826 * np.median(np.abs(r_cal - m)))
    return m, s, m + Z_NON * s, m + Z_MAL * s


def method_a(P, role, seed=C.SEED, refine=True):
    """P: cells x genes profiles (method A: from c25cells.cnv_profiles; method B: the package's matrix).
    R = correlation of a cell's profile with the consensus profile of the sample's likely malignant cells.
    Consensus, first pass: mean profile of the top 10% of query cells (at least 50) by mean squared profile.
    Second pass (if at least 50 query cells exceed the first-pass malignant threshold): mean profile of those cells.
    Cells that define a consensus are scored against the random half they are not in.
    Calls from robust_thresholds() of the calibration reference cells."""
    rng = np.random.default_rng(seed + 1)
    S = (P.astype(np.float64) ** 2).mean(axis=1)
    q = np.flatnonzero(role == "query")
    cal = role == "calib"
    top = q[np.argsort(-S[q], kind="stable")[: max(50, len(q) // 10)]]
    R0, T0 = _split_half_r(P, top, rng)
    m0, s0, non0, mal0_thr = robust_thresholds(R0[cal])
    R, T, n_ref = R0, T0, 0
    if refine:
        mal0 = q[R0[q] > mal0_thr]
        n_ref = len(mal0)
        if n_ref >= 50:
            R, T = _split_half_r(P, mal0, rng)
    m, s, t_non, t_mal = robust_thresholds(R[cal])
    call = np.array(["ambiguous"] * len(role), dtype=object)
    call[R > t_mal] = "malignant"
    call[R <= t_non] = "non-malignant"
    return dict(S=S, R=R, R0=R0, T=T, centre=m, spread=s, t_non=float(t_non), t_mal=float(t_mal),
                n_refine=int(n_ref), call=call.astype(str))


def method_b(m, cols, gp_rows, role, lin, groups, seed=C.SEED, n_jobs=4):
    """infercnvpy on the same genes. gp_rows: DataFrame (chrom, start, end) for `cols`, in order.
    The package computes the cells x windows copy-number matrix (its own normalisation, reference handling, windows and
    noise filter); the decision rule of method A is then applied to that matrix, with its own consensus and thresholds."""
    import anndata as ad
    import infercnvpy as cnv
    import pandas as pd
    from scipy import sparse
    tot = np.asarray(m.sum(axis=1)).ravel().astype(np.float64)
    x = (sparse.diags(1e4 / tot) @ m[:, cols].astype(np.float64)).tocsr()
    x.data = np.log1p(x.data)
    a = ad.AnnData(X=x.astype(np.float32))
    a.var["chromosome"] = gp_rows["chrom"].values
    a.var["start"] = gp_rows["start"].values.astype(int)
    a.var["end"] = gp_rows["end"].values.astype(int)
    a.obs["cnv_ref"] = pd.Categorical(np.where(role == "baseline", lin, "query"))
    cnv.tl.infercnv(a, reference_key="cnv_ref", reference_cat=list(groups), lfc_clip=3, window_size=100, step=10,
                    dynamic_threshold=1.5, noise_reference="reference", exclude_chromosomes=("chrX", "chrY"),
                    n_jobs=n_jobs)
    X = a.obsm["X_cnv"]
    PB = np.asarray(X.todense() if hasattr(X, "todense") else X, dtype=np.float32)
    out = method_a(PB, role, seed=seed + 100)
    out["shape"] = PB.shape
    return out
