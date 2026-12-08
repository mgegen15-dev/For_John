"""Outcome-free survey: can every file be read; cells, genes and counts per sample; is every panel gene in the feature list.
Prints whole-sample totals only. No value is split by cell type or by malignant status."""
import os, sys, time, json, resource
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import c25lib as L

raw_dir, out_json = sys.argv[1], sys.argv[2]
gp = L.load_gene_positions(os.path.join(raw_dir, "gene_positions_gencode_v32.tsv"))
rows = []
for s in L.SAMPLES:
    t0 = time.time()
    m, gid, sym, bc = L.read_sample(raw_dir, s)
    umi = np.asarray(m.sum(axis=1)).ravel()
    ngene = np.asarray((m > 0).sum(axis=1)).ravel()
    mt = np.array([str(x).upper().startswith("MT-") for x in sym])
    mito = np.asarray(m[:, mt].sum(axis=1)).ravel() / np.maximum(umi, 1)
    symset = {x: i for i, x in enumerate(sym)}
    missing = [g for g in L.PANEL + L.FLOOR_GENES if g not in symset]
    tot = np.asarray(m.sum(axis=0)).ravel()
    panel_tot = {g: int(tot[symset[g]]) for g in L.PANEL + L.FLOOR_GENES if g in symset}
    in_gencode = float(np.mean([g in gp.index for g in gid]))
    autos = set(f"chr{i}" for i in range(1, 23))
    expressed = tot / m.shape[0] >= 0.1
    n_cnv_genes = int(sum(1 for g, e in zip(gid, expressed) if e and g in gp.index and gp.at[g, "chrom"] in autos))
    qc = (umi >= 1000) & (ngene >= 500) & (mito <= 0.20)
    r = dict(cohort=s["cohort"], sample=s["sample"], patient=s["patient"], lesion=s["lesion"], chemo_before=s["chemo_before"],
             library=s["library"], cells=int(m.shape[0]), genes_in_feature_list=int(m.shape[1]), nonzero_entries=int(m.nnz),
             umi_median=float(np.median(umi)), umi_p10=float(np.percentile(umi, 10)), genes_median=float(np.median(ngene)),
             genes_min=int(ngene.min()), mito_median=float(np.median(mito)), mito_p95=float(np.percentile(mito, 95)),
             cells_passing_qc=int(qc.sum()), total_umi=int(umi.sum()), panel_missing=missing, panel_total_umi=panel_tot,
             share_feature_ids_in_gencode_v32=round(in_gencode, 4), autosomal_genes_mean_count_ge_0p1=n_cnv_genes,
             ensembl_ids=bool(str(gid[0]).startswith("ENSG")), read_seconds=round(time.time() - t0, 1),
             peak_rss_mb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 0))
    rows.append(r)
    print(json.dumps({k: v for k, v in r.items() if k != "panel_total_umi"}), flush=True)
    del m
json.dump(rows, open(out_json, "w"), indent=1)
