"""Engine cycle 25, stage 1: cell classes, copy-number calls (methods A and B) and compartments for one library.

Usage: python -I c25_stage1.py <raw dir> <sample> <out dir>
Reads no panel gene and no floor gene. Writes <out dir>/calls_<sample>.npz (per cell) and calls_<sample>.json (counts, gates).
Random steps: seed 25 for the k-means clusters and the reference split, 26 for method A's split halves, 126 for method B's.
"""
import json, os, resource, sys, time, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import c25lib as L, c25cells as C, c25calls as K

MIN_QC_CELLS, MIN_BASELINE = 500, 200
STROMAL_MIN_NON, STROMAL_MAX_MAL = 0.70, 0.10
GATE_MIN_BOTH, GATE_AGREE, GATE_HELDOUT_MAL = 100, 0.85, 0.10
GAIN_ARMS, LOSS_ARMS = ["1q", "6p", "8q"], ["6q", "10q", "13q"]
PURITY_MIN_CELLS, PURITY_MAX_B = 50, 0.25     # control C3b


def run(raw, name, out):
    t0 = time.time()
    s = [x for x in L.SAMPLES if x["sample"] == name][0]
    gp = L.load_gene_positions(os.path.join(raw, "gene_positions_gencode_v32.tsv"))
    m, gid, sym, bc = L.read_sample(raw, s)
    keep = np.flatnonzero(C.qc_mask(m, sym))
    res = dict(sample=name, patient=s["patient"], cohort=s["cohort"], cells_in_file=int(m.shape[0]), cells_qc=int(len(keep)), gates={}, passes=False)
    if len(keep) < MIN_QC_CELLS:
        res["fail"] = "fewer than %d cells pass quality control" % MIN_QC_CELLS
        return res, None
    m = m[keep]
    lab, k = C.expression_clusters(m, sym)
    mt = C.marker_tables(m, sym, lab, k, gid, gp)
    lin_c = C.assign_lineage(mt, lab, k)
    lin = lin_c[lab].astype(str)
    role, groups = K.split_roles(lin)
    res["class_counts"] = {a: int(b) for a, b in zip(*np.unique(lin, return_counts=True))}
    res["baseline_groups"] = {a: int(len(b)) for a, b in groups.items()}
    res["reference_classes"] = int(len(groups))
    n_base = int((role == "baseline").sum())
    res["gates"]["baseline_cells"] = n_base
    q = role == "query"
    if n_base < MIN_BASELINE or q.sum() < 50:
        res["fail"] = "fewer than %d baseline reference cells, or fewer than 50 query cells" % MIN_BASELINE
        return res, None
    cols, chrom, start = C.cnv_gene_set(m, gid, sym, gp)
    res["cnv_genes"] = int(len(cols))
    P = C.cnv_profiles(m, cols, chrom, groups)
    A = K.method_a(P, role)
    B = K.method_b(m, cols, gp.loc[gid[cols], ["chrom", "start", "end"]], role, lin, groups)
    isref = np.isin(role, ["baseline", "calib", "test"])
    call_b = B["call"]
    call_a = A["call"]
    final = np.where((call_a == "malignant") & (call_b == "malignant"), "malignant",
                     np.where((call_a == "non-malignant") & (call_b == "non-malignant"), "non-malignant", "ambiguous"))
    # gates
    both = q & (call_a != "ambiguous") & (call_b != "ambiguous")
    agree = float((call_a[both] == call_b[both]).mean()) if both.sum() else float("nan")
    test = role == "test"
    test_mal = float((final[test] == "malignant").mean()) if test.sum() else float("nan")
    held = np.isin(role, ["calib", "test"])
    res["gates"]["heldout_called_malignant"] = round(float((final[held] == "malignant").mean()), 4)
    res["gates"].update(both_called=int(both.sum()), agreement=round(agree, 4), test_cells=int(test.sum()), test_called_malignant=round(test_mal, 4),
                        test_called_malignant_A=round(float((call_a[test] == "malignant").mean()), 4))
    res["passes"] = bool(both.sum() >= GATE_MIN_BOTH and agree >= GATE_AGREE and res["gates"]["heldout_called_malignant"] <= GATE_HELDOUT_MAL)
    # compartments
    comp = np.array(["excluded"] * len(role), dtype=object)
    for kd in K.REF_KINDS:
        comp[(lin == kd)] = kd
    comp[isref & (final == "malignant")] = "ambiguous"
    comp[lin == "epithelial"] = "epithelial"
    comp[q] = "ambiguous"
    comp[q & (final == "malignant")] = "malignant"
    ctab = []
    for c in range(k):
        ix = (lab == c) & q
        if not ix.sum():
            continue
        f_non, f_mal = float((final[ix] == "non-malignant").mean()), float((final[ix] == "malignant").mean())
        stromal = f_non >= STROMAL_MIN_NON and f_mal <= STROMAL_MAX_MAL
        nm = ix & (final == "non-malignant")
        if stromal and lin_c[c] == "mesenchymal":
            comp[nm] = "fibroblast"
        elif stromal and lin_c[c] == "mural":
            comp[nm] = "mural"
        elif stromal and lin_c[c] == "muscle":
            comp[nm] = "muscle"
        else:
            comp[nm] = "unassigned"
        ctab.append(dict(cluster=c, cls=str(lin_c[c]), n=int(ix.sum()), median_R=round(float(np.median(A["R"][ix])), 3), non=round(f_non, 3), mal=round(f_mal, 3), stromal=bool(stromal),
                         muscle_cpm=round(float(mt["muscle"]["cpm"][c]), 1), mesenchymal_cpm=round(float(mt["mesenchymal"]["cpm"][c]), 1), mural_cpm=round(float(mt["mural"]["cpm"][c]), 1)))
    comp = comp.astype(str)
    res["query_calls"] = {x: {y: int((q & (call_a == x) & (call_b == y)).sum()) for y in ("malignant", "non-malignant", "ambiguous")} for x in ("malignant", "non-malignant", "ambiguous")}
    res["compartments"] = {a: int(b) for a, b in zip(*np.unique(comp, return_counts=True))}
    res["thresholds"] = dict(a_centre=round(A["centre"], 4), a_spread=round(A["spread"], 4), a_non=round(A["t_non"], 4), a_mal=round(A["t_mal"], 4), a_n_refine=A["n_refine"],
                             b_centre=round(B["centre"], 4), b_spread=round(B["spread"], 4), b_non=round(B["t_non"], 4), b_mal=round(B["t_mal"], 4), b_n_refine=B["n_refine"], b_windows=int(B["shape"][1]))
    res["median_R"] = {c: round(float(np.median(A["R"][comp == c])), 3) for c in ("malignant", "fibroblast", "mural", "muscle") if (comp == c).sum()}
    res["median_R"]["test"] = round(float(np.median(A["R"][test])), 3)
    # arm-level composite of the mean profile (copy-number property only)
    arms = C.arm_table(chrom, start, [x * 1e6 for x in C.CENTROMERE_MB])
    def comp_g(ix):
        if ix.sum() < 20:
            return None
        t = P[ix].mean(axis=0)
        am = {a: float(t[arms == a].mean()) for a in GAIN_ARMS + LOSS_ARMS if (arms == a).sum() >= 20}
        g = [am[a] for a in GAIN_ARMS if a in am]; l = [am[a] for a in LOSS_ARMS if a in am]
        return round(float(np.mean(g) - np.mean(l)), 4) if g and l else None
    res["arm_composite"] = {c: comp_g(comp == c) for c in ("malignant", "fibroblast", "mural")}
    res["arm_composite"]["test"] = comp_g(test)
    # control C3b: does a non-malignant compartment carry the malignant cells' copy-number profile?
    # b = sum(F * T) / sum(T * T) over the copy-number genes; T, F = mean method-A profiles of the malignant cells and of
    # the compartment. Near 1: the compartment carries the tumour's changes. Near 0: it does not.
    mal = comp == "malignant"
    res["purity_b"] = {}
    if mal.sum() >= PURITY_MIN_CELLS:
        T = P[mal].mean(axis=0).astype(np.float64)
        tt = float((T * T).sum())
        for cname, ix in (("fibroblast", comp == "fibroblast"), ("mural", comp == "mural"), ("muscle", comp == "muscle"),
                          ("unassigned", comp == "unassigned"), ("ambiguous_query", q & (comp == "ambiguous"))):
            if ix.sum() >= PURITY_MIN_CELLS and tt > 0:
                res["purity_b"][cname] = round(float((P[ix].mean(axis=0).astype(np.float64) * T).sum() / tt), 4)
    res["purity_ok"] = bool(res["purity_b"].get("fibroblast", 0.0) <= PURITY_MAX_B)
    res["expr_clusters"] = ctab
    res["seconds"] = round(time.time() - t0, 1)
    res["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    arrays = dict(barcode=bc[keep].astype(str), expr_cluster=lab, cls=lin.astype(str), role=role.astype(str), R=A["R"].astype(np.float32), call_a=call_a.astype(str), R_b=B["R"].astype(np.float32), call_b=call_b.astype(str), final=final.astype(str), compartment=comp.astype(str))
    return res, arrays


if __name__ == "__main__":
    raw, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    res, arrays = run(raw, name, out)
    json.dump(res, open(os.path.join(out, f"calls_{name}.json"), "w"), indent=1)
    if arrays is not None:
        np.savez_compressed(os.path.join(out, f"calls_{name}.npz"), **arrays)
    print(json.dumps({k: v for k, v in res.items() if k not in ("expr_clusters",)}))
