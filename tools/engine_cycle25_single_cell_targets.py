#!/usr/bin/env python3
"""Engine cycle 25: in osteosarcoma tumours profiled one cell at a time, is the RNA for the project's drug targets
found mainly in the malignant cells or in the normal cells around them?

Pre-registered in research_notes/Engine/cycle-25-single-cell-target-location/PREREGISTRATION.md (commit 4167efc),
with the record of the plan's reviews before the commit in consultation.md and the cell-calling code (pipeline/) beside it. The code in
pipeline/ is used unchanged; this script only drives it and adds the statistics stage.

  python3 tools/engine_cycle25_single_cell_targets.py fetch      # the count matrices, GENCODE v32 and the GEO text
                                                                 # records (about 2.4 GB) into data/engine/cycle25/raw/
                                                                 # (not in git), checked against
                                                                 # tools/engine_cycle25_manifest.json
  python3 tools/engine_cycle25_single_cell_targets.py stage1     # cell classes and malignant-cell calls for all 38
                                                                 # libraries (pipeline/c25_stage1.py, two at a time),
                                                                 # then the pin (pipeline/c25_pin.py) and its check
  python3 tools/engine_cycle25_single_cell_targets.py controls   # assay controls C1 to C7 and the uninformative rule;
                                                                 # reads no panel gene; writes controls.json
  python3 tools/engine_cycle25_single_cell_targets.py panel      # the 17 panel genes: verdicts and secondary analyses;
                                                                 # refuses to run without controls.json
  python3 tools/engine_cycle25_single_cell_targets.py            # stage1, controls and panel in that order

Stage 1 needs infercnvpy 0.7.0 (method B). Run this script with a Python that has it, for example a virtual
environment made with `python3 -m venv --system-site-packages <dir>` and `<dir>/bin/pip install infercnvpy==0.7.0`;
run it with `-I`. It takes about 10 minutes for stage 1 and a few minutes for each later stage on 4 cores.

Statistics, as pre-registered: per patient, L = log2[(k_mal + 0.5)/N_mal] - log2[(k_fib + 0.5)/N_fib], counts summed
over the patient's libraries that pass control C1; within-patient variance = the larger of a 500-resample cell
bootstrap (within each compartment of each library; numpy default_rng seeded [25, i, j] as in pipeline/c25stats.py;
libraries in sample-table order, the malignant compartment drawn before the comparator) and the counting-noise
approximation; random-effects pooling (DerSimonian-Laird, Hartung-Knapp; pipeline/c25stats.py); ambient floor from
PTPRC/PECAM1 (malignant, fibroblast, mural and muscle cells), COL1A1 (immune cells) and PTPRC (endothelial cells).

Outputs (aggregate only; no table with one row per patient, sample or library):
  data/engine/cycle25/controls.json   controls C1 to C7 and the uninformative rule (written before any panel gene is read)
  data/engine/cycle25/results.csv     pooled estimates per gene, comparison and analysis
  data/engine/cycle25/summary.json    verdicts, controls and the numbers quoted in the report
  docs/figures/engine25_target_location.svg, docs/figures/engine25_compartments.svg
Per-patient and per-library values (cell counts, L values, the pin) go to data/engine/cycle25/raw/, which is not in git.
"""
import concurrent.futures as cf
import csv
import hashlib
import html
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PLAN_DIR = os.path.join(ROOT, "research_notes", "Engine", "cycle-25-single-cell-target-location")
PIPE = os.path.join(PLAN_DIR, "pipeline")
sys.path.insert(0, PIPE)

import numpy as np  # noqa: E402
from scipy import sparse, stats  # noqa: E402

import c25lib as L  # noqa: E402
import c25stats as S  # noqa: E402

OUT = os.path.join(ROOT, "data", "engine", "cycle25")
RAW = os.path.join(OUT, "raw")
CALLS = os.path.join(RAW, "calls")
FIG = os.path.join(ROOT, "docs", "figures")
CONTROLS_JSON = os.path.join(OUT, "controls.json")
PIN_SHA = "209e5219013b64ae2f52ec9aca2278e056f33de160fae8ffe45b371250653f3e"
PIPE_SHA = {   # SHA-256 of the committed pipeline files, from the plan ("Files for the run")
    "c25lib.py": "06a18053810780d1b970b70a789a0ac0fb0b9ba27ff44e39e41d357686424277",
    "c25cells.py": "10543cc4b4e0fff8130e718966395e53f490771b703b94d7acf45bbcab0ad9e8",
    "c25calls.py": "80da26e03444a44865d75c9d2b66fa0d4a7a0af4e714b06b538e0904b7375897",
    "c25_stage1.py": "d0ecdbecb305709184f6c14d8a6b8bbebdd186dccd65818d60e31bfb8a3a50e4",
    "c25_pin.py": "af9fc4fa9637d9911b5c72724de25d1b99602f92d886b01cbd51f530f6323c4a",
    "c25stats.py": "579ebd0512ea98c54cbb7fbb80da3ef0189ed1dec84e9475a774938fd840d196",
}
SAMPLE_ROW = {s["sample"]: i for i, s in enumerate(L.SAMPLES)}
PRIMARY_SET_LESIONS = ("primary", "recurrence")
NEVER_USED_COHORTS = ("GSE162454", "GSE299023", "GSE270231")
NEVER_USED_PATIENTS = ("GSE152048_BC11", "GSE152048_BC20", "GSE318840_Recurrent1", "GSE318840_Recurrent2")
IMMUNE = ("myeloid", "osteoclast", "lymphoid")
OTHERS = ("mural", "endothelial", "myeloid", "osteoclast", "lymphoid")
FLOOR_FOR = {"malignant": ("PTPRC", "PECAM1"), "fibroblast": ("PTPRC", "PECAM1"), "mural": ("PTPRC", "PECAM1"),
             "muscle": ("PTPRC", "PECAM1"), "fibroblast+mural": ("PTPRC", "PECAM1"),
             "fibroblast+muscle": ("PTPRC", "PECAM1"), "endothelial": ("PTPRC",),
             "myeloid": ("COL1A1",), "osteoclast": ("COL1A1",), "lymphoid": ("COL1A1",)}
COMP_SETS = {"fibroblast+mural": ("fibroblast", "mural"), "fibroblast+muscle": ("fibroblast", "muscle")}
C7_NAME = "MKI67+TOP2A"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def check_pipeline():
    bad = {f: sha256_file(os.path.join(PIPE, f)) for f in PIPE_SHA if sha256_file(os.path.join(PIPE, f)) != PIPE_SHA[f]}
    if bad:
        sys.exit("pipeline files differ from the plan: %s" % bad)


# ================================================================ stage 1
def run_stage1(jobs=2):
    check_pipeline()
    os.makedirs(CALLS, exist_ok=True)
    t0 = time.time()

    def one(name):
        r = subprocess.run([sys.executable, "-I", os.path.join(PIPE, "c25_stage1.py"), RAW, name, CALLS],
                           capture_output=True, text=True, cwd=ROOT)
        if r.returncode != 0:
            raise RuntimeError(f"stage 1 failed for {name}: {r.stderr[-2000:]}")
        return name
    with cf.ThreadPoolExecutor(jobs) as ex:
        for name in ex.map(one, [s["sample"] for s in L.SAMPLES]):
            print("stage 1 done:", name, round(time.time() - t0), "s", flush=True)
    r = subprocess.run([sys.executable, "-I", os.path.join(PIPE, "c25_pin.py"), CALLS, RAW], capture_output=True,
                       text=True, cwd=ROOT, check=True)
    print(r.stdout.strip())
    got = sha256_file(os.path.join(RAW, "stage1_pin.json"))
    res = dict(pin_sha256=got, expected=PIN_SHA, reproduced=got == PIN_SHA, seconds=round(time.time() - t0))
    json.dump(res, open(os.path.join(RAW, "pin_check.json"), "w"), indent=1)
    print("pin reproduced:", res["reproduced"], flush=True)
    return res


# ================================================================ reading the libraries (after stage 1)
_GP = None


def gene_positions():
    global _GP
    if _GP is None:
        _GP = L.load_gene_positions(os.path.join(RAW, "gene_positions_gencode_v32.tsv"))
    return _GP


def stage1_json(name):
    with open(os.path.join(CALLS, f"calls_{name}.json")) as fh:
        return json.load(fh)


def recompute_compartments(z, final):
    """Step 9 of the plan (pipeline/c25_stage1.py, unchanged rules) with another final call. Used for the
    sensitivity analyses with method A or method B alone, and, with the stored final call, as a check that it gives
    back the stored compartments exactly."""
    import c25_stage1 as ST
    import c25calls as K
    lin, role, lab = z["cls"].astype(str), z["role"].astype(str), z["expr_cluster"]
    final = np.asarray(final).astype(str)
    q = role == "query"
    isref = np.isin(role, ["baseline", "calib", "test"])
    comp = np.array(["excluded"] * len(role), dtype=object)
    for kd in K.REF_KINDS:
        comp[lin == kd] = kd
    comp[isref & (final == "malignant")] = "ambiguous"
    comp[lin == "epithelial"] = "epithelial"
    comp[q] = "ambiguous"
    comp[q & (final == "malignant")] = "malignant"
    for c in np.unique(lab[q]):
        ix = (lab == c) & q
        f_non, f_mal = float((final[ix] == "non-malignant").mean()), float((final[ix] == "malignant").mean())
        stromal = f_non >= ST.STROMAL_MIN_NON and f_mal <= ST.STROMAL_MAX_MAL
        cls = lin[ix][0]
        nm = ix & (final == "non-malignant")
        if stromal and cls == "mesenchymal":
            comp[nm] = "fibroblast"
        elif stromal and cls == "mural":
            comp[nm] = "mural"
        elif stromal and cls == "muscle":
            comp[nm] = "muscle"
        else:
            comp[nm] = "unassigned"
    return comp.astype(str)


def extract(args):
    """Read one library that passes C1: per-cell totals and per-cell counts of `genes` for the cells passing quality
    control, the compartments (stored; method A alone; method B alone), each gene's share of all reads in the whole
    file (all barcodes), and optionally the summed counts of every gene (one row per symbol) in some compartments,
    with the symbols in `drop` left out."""
    import c25cells as C
    name, genes, sum_comps, drop = args
    s = L.SAMPLES[SAMPLE_ROW[name]]
    m, gid, sym, bc = L.read_sample(RAW, s)
    rows = L.symbol_rows(sym, gid, gene_positions())
    for g in genes:
        assert g in rows, (name, g)
    cols = [rows[g] for g in genes]
    file_total = int(m.sum(dtype=np.int64))
    file_gene = np.asarray(m[:, cols].sum(axis=0, dtype=np.int64)).ravel()
    keep = np.flatnonzero(C.qc_mask(m, sym))
    m = m[keep]
    with np.load(os.path.join(CALLS, f"calls_{name}.npz"), allow_pickle=False) as z:
        z = {k: z[k] for k in z.files}
    assert len(z["barcode"]) == len(keep) and (z["barcode"] == bc[keep].astype(str)).all(), name
    comps = {"main": z["compartment"].astype(str)}
    assert (recompute_compartments(z, z["final"]) == comps["main"]).all(), name
    comps["A"] = recompute_compartments(z, z["call_a"])
    comps["B"] = recompute_compartments(z, z["call_b"])
    rec = dict(name=name, i=SAMPLE_ROW[name], genes=list(genes), j={g: int(rows[g]) for g in genes},
               tot=np.asarray(m.sum(axis=1, dtype=np.int64)).ravel(),
               G=m[:, cols].toarray().astype(np.int64), comps=comps,
               file_share={g: float(file_gene[x]) / file_total for x, g in enumerate(genes)})
    if sum_comps:
        sel = sorted(r for g, r in rows.items() if g not in drop)
        mc = m[:, sel].tocsr()
        rec["all_symbols"] = np.array([str(sym[r]) for r in sel])
        rec["all_sums"] = {c: np.asarray(mc[comps["main"] == c].sum(axis=0, dtype=np.int64)).ravel() for c in sum_comps}
    return rec


def read_libraries(names, genes, sum_comps=(), drop=(), workers=3):
    out = {}
    with cf.ProcessPoolExecutor(workers) as ex:
        for rec in ex.map(extract, [(n, genes, sum_comps, drop) for n in names]):
            out[rec["name"]] = rec
            print("read", rec["name"], flush=True)
    return out


# ================================================================ per-compartment quantities
def gvec(rec, g):
    if g == C7_NAME:
        return rec["G"][:, rec["genes"].index("MKI67")] + rec["G"][:, rec["genes"].index("TOP2A")]
    return rec["G"][:, rec["genes"].index(g)]


def gshare(rec, g):
    if g == C7_NAME:
        return rec["file_share"]["MKI67"] + rec["file_share"]["TOP2A"]
    return rec["file_share"][g]


def grow(rec, g):
    return rec["j"]["MKI67"] if g == C7_NAME else rec["j"][g]


def cmask(rec, comp, variant="main"):
    names = IMMUNE if comp == "immune" else COMP_SETS.get(comp, (comp,))
    return np.isin(rec["comps"][variant], names)


def rho(rec, mask, comp):
    n = int(rec["tot"][mask].sum())
    if n == 0:
        return 1.0
    floors = FLOOR_FOR[comp]
    return S.contamination_share([int(gvec(rec, f)[mask].sum()) for f in floors], n, [gshare(rec, f) for f in floors])


def comp_stats(libs, g, comp, variant="main"):
    """k, N, cells and the ambient-expected count lambda (computed per library and summed) of gene g in a compartment."""
    k = n = cells = 0
    lam = 0.0
    for rec in libs:
        mk = cmask(rec, comp, variant)
        kk, nn = int(gvec(rec, g)[mk].sum()), int(rec["tot"][mk].sum())
        k, n, cells = k + kk, n + nn, cells + int(mk.sum())
        if nn:
            lam += S.ambient_expected(rho(rec, mk, comp), nn, gshare(rec, g))
    return dict(k=k, N=n, cells=cells, lam=lam, above=S.above_floor(k, lam) if n else False)


def boot_var(libs, g, a, b, rng, variant="main"):
    """Variance of L over 500 bootstrap resamples of cells, drawn with replacement within each compartment of each
    library (libraries in sample-table order; compartment a drawn before compartment b in each library)."""
    B = S.BOOTSTRAPS
    ka, na, kb, nb = (np.zeros(B) for _ in range(4))
    for rec in libs:
        gv, tot = gvec(rec, g), rec["tot"]
        for comp, (kk, nn) in ((a, (ka, na)), (b, (kb, nb))):
            idx = np.flatnonzero(cmask(rec, comp, variant))
            if not len(idx):
                continue
            draw = rng.integers(0, len(idx), size=(B, len(idx)))
            kk += gv[idx][draw].sum(axis=1)
            nn += tot[idx][draw].sum(axis=1)
    lb = np.log2((ka + 0.5) / na) - np.log2((kb + 0.5) / nb)
    return float(np.var(lb, ddof=1))


def pair(p, libs, g, a, b, variant="main", extra=()):
    sa, sb = comp_stats(libs, g, a, variant), comp_stats(libs, g, b, variant)
    l_ = float(S.log2_ratio(sa["k"], sa["N"], sb["k"], sb["N"]))
    rng = S.rng_for(libs[0]["i"], grow(libs[0], g), *extra)
    v = max(boot_var(libs, g, a, b, rng, variant), float(S.poisson_var(sa["k"], sb["k"])))
    return dict(patient=p["patient"], L=l_, var=v, ka=sa["k"], Na=sa["N"], kb=sb["k"], Nb=sb["N"], ca=sa["cells"],
                cb=sb["cells"], lam_a=sa["lam"], lam_b=sb["lam"], above_a=sa["above"], above_b=sb["above"])


# ================================================================ patients
def method_group(s):
    if s["cohort"] == "GSE318840":
        return "whole cells, probe-based"
    if s["cohort"] == "GSE270231" and s["sample"] not in ("S0058", "S0059"):
        return "files also list chromatin peaks"
    return "whole cells, 3' RNA"


def build_patients():
    """One entry per patient, from the stage-1 results: passing libraries, lesion, groups, cells per compartment
    (pooled over passing libraries), C3b slopes and reference classes."""
    pats = {}
    for s in L.SAMPLES:
        r = stage1_json(s["sample"])
        p = pats.setdefault(s["patient"], dict(patient=s["patient"], cohort=s["cohort"], lesion=s["lesion"],
                                               chemo=s["chemo_before"], method=method_group(s), libraries=[],
                                               first_row=SAMPLE_ROW[s["sample"]], cells={}, b_fib=[], ref_classes=[]))
        if not r["passes"]:
            continue
        p["libraries"].append(s["sample"])
        for c, n in r["compartments"].items():
            p["cells"][c] = p["cells"].get(c, 0) + n
        if "fibroblast" in r.get("purity_b", {}):
            p["b_fib"].append(r["purity_b"]["fibroblast"])
        p["ref_classes"].append(r["reference_classes"])
    for p in pats.values():
        p["primary_set"] = p["lesion"] in PRIMARY_SET_LESIONS
        p["never_used"] = p["cohort"] in NEVER_USED_COHORTS or p["patient"] in NEVER_USED_PATIENTS
        p["mal50"] = bool(p["libraries"]) and p["cells"].get("malignant", 0) >= S.MIN_CELLS
        p["c3b_ok"] = all(b <= S.C3B_MAX_B for b in p["b_fib"])
        if p["libraries"]:
            assert SAMPLE_ROW[p["libraries"][0]] == p["first_row"], p["patient"]   # i of the seeds: first library
    return pats


def cells_in(p, comp, variant_cells=None):
    cells = variant_cells if variant_cells is not None else p["cells"]
    return sum(cells.get(c, 0) for c in (IMMUNE if comp == "immune" else COMP_SETS.get(comp, (comp,))))


def cpm(k, n):
    return 1e6 * k / n if n else float("nan")


def c4_patient(p, libs):
    """Control C4 ratios for one patient with at least 50 malignant cells (counts pooled over passing libraries)."""
    def tot(comp, g):
        return sum(int(gvec(r, g)[cmask(r, comp)].sum()) for r in libs), sum(int(r["tot"][cmask(r, comp)].sum()) for r in libs)
    out = {}
    imm_k, imm_n = tot("immune", "PTPRC")
    end_k, end_n = tot("endothelial", "PECAM1")
    imm_ok = cells_in(p, "immune") >= S.C4_MIN_IMMUNE and imm_k >= 1
    end_ok = cells_in(p, "endothelial") >= S.C4_MIN_ENDOTHELIAL and end_k >= 1
    for comp in ("malignant", "fibroblast", "mural"):
        if cells_in(p, comp) < S.MIN_CELLS:
            continue
        k1, n1 = tot(comp, "PTPRC")
        k2, n2 = tot(comp, "PECAM1")
        out[comp] = dict(PTPRC=cpm(k1, n1) / cpm(imm_k, imm_n) if imm_ok else None,
                         PECAM1=cpm(k2, n2) / cpm(end_k, end_n) if end_ok else None)
    if "malignant" in out and imm_ok:
        kc_m, n_m = tot("malignant", "COL1A1")
        kc_i, n_i = tot("immune", "COL1A1")
        out["col1a1_immune_over_malignant"] = cpm(kc_i, n_i) / cpm(kc_m, n_m) if kc_m else None
    excl = lambda comp: any(v is not None and v > S.C4_EXCLUDE for v in out.get(comp, {}).values())
    out["exclude_all"], out["exclude_fibroblast"], out["exclude_mural"] = excl("malignant"), excl("fibroblast"), excl("mural")
    return out


def eligible(p, b, variant_cells=None):
    """Does patient p enter the comparison of malignant cells with compartment b?"""
    cells = variant_cells if variant_cells is not None else p["cells"]
    if not p["libraries"] or p.get("exclude_all") or cells_in(p, "malignant", cells) < S.MIN_CELLS:
        return False
    need = S.MIN_CELLS_ENDOTHELIAL if b == "endothelial" else S.MIN_CELLS
    if cells_in(p, b, cells) < need:
        return False
    parts = COMP_SETS.get(b, (b,))
    if "fibroblast" in parts and (not p["c3b_ok"] or p.get("exclude_fibroblast")):
        return False
    if "mural" in parts and p.get("exclude_mural"):
        return False
    return True


# ================================================================ pooled comparisons
def summarise(rows, alpha):
    """Pooled estimate, floor shares and class over the measurable patients in rows."""
    k = len(rows)
    res = dict(k=k, patients=[r["patient"] for r in rows])
    if k >= 2:
        res.update(S.pooled([r["L"] for r in rows], [r["var"] for r in rows], alpha=alpha))
    else:
        res.update(mean=None, lo=None, hi=None, tau=None)
    if k:
        a = np.array([r["above_a"] for r in rows]); b = np.array([r["above_b"] for r in rows])
        res.update(floor_a=float(a.mean()), floor_b=float(b.mean()), floor_both=float((a & b).mean()),
                   floor_neither=float((~a & ~b).mean()), L_min=float(min(r["L"] for r in rows)),
                   L_max=float(max(r["L"] for r in rows)))
    return res


def classify(res, c6_pass):
    if res["k"] < S.MIN_PATIENTS or res["mean"] is None:
        return "undetermined"
    return S.verdict_class(res, res["floor_a"], res["floor_b"], res["floor_both"], c6_pass)


def compare(pats, libs_of, g, b, alpha, select=None, variant="main", min_reads=S.MIN_READS, transform=None):
    rows = []
    extra = () if b == "fibroblast" else (100 + S.OTHER_COMPARISONS[b],)
    for p in pats.values():
        if select is not None and not select(p):
            continue
        vc = p["cells_" + variant] if variant != "main" else None
        if not eligible(p, b, vc):
            continue
        r = pair(p, libs_of(p), g, "malignant", b, variant, extra)
        if r["ka"] + r["kb"] < min_reads:
            continue
        if transform:
            r = transform(p, r)
        rows.append(r)
    return summarise(rows, alpha), rows


# ================================================================ controls (no panel gene is read)
def rng_round(x, d=4):
    return None if x is None or (isinstance(x, float) and not np.isfinite(x)) else round(float(x), d)


def span(vals, d=3):
    vals = [v for v in vals if v is not None]
    return dict(n=len(vals), median=rng_round(np.median(vals), d), min=rng_round(min(vals), d), max=rng_round(max(vals), d)) if vals else dict(n=0)


def run_controls():
    check_pipeline()
    pin = json.load(open(os.path.join(RAW, "pin_check.json")))
    lib = {s["sample"]: stage1_json(s["sample"]) for s in L.SAMPLES}
    passing = [s for s in L.SAMPLES if lib[s["sample"]]["passes"]]
    ctrl = dict(pin=pin, order_note="Written before any panel gene was read by cell type.")
    # C1
    reasons = {}
    for s in L.SAMPLES:
        r = lib[s["sample"]]
        if not r["passes"]:
            why = r.get("fail") or ("held-out share above 10%" if r["gates"]["heldout_called_malignant"] > 0.10 else "firm calls or agreement")
            reasons[why] = reasons.get(why, 0) + 1
    agree = [lib[s["sample"]]["gates"]["agreement"] for s in passing]
    held = [lib[s["sample"]]["gates"]["heldout_called_malignant"] for s in passing]
    ctrl["C1"] = dict(libraries=len(L.SAMPLES), passing=len(passing), not_passing_by_reason=reasons,
                      agreement_passing=span(agree, 4), heldout_called_malignant_passing=span(held, 4))
    # C2
    c2 = float(np.median(held))
    ctrl["C2"] = dict(median_heldout_called_malignant=round(c2, 5), limit=S.C2_MEDIAN_BELOW, passes=bool(c2 < S.C2_MEDIAN_BELOW))
    # C3
    g = [lib[s["sample"]]["arm_composite"].get("malignant") for s in passing if lib[s["sample"]]["compartments"].get("malignant", 0) >= S.MIN_CELLS]
    g = [x for x in g if x is not None]
    gpos = sum(x > 0 for x in g)
    gf = [lib[s["sample"]]["arm_composite"].get("fibroblast") for s in passing]
    ctrl["C3"] = dict(libraries=len(g), G_positive=gpos, G=span(g, 3), passes=bool(gpos >= S.C3_SHARE * len(g)),
                      G_fibroblast=span([x for x in gf if x is not None], 3))
    # C3b
    bp = [lib[s["sample"]]["purity_b"]["fibroblast"] for s in passing if s["lesion"] in PRIMARY_SET_LESIONS and "fibroblast" in lib[s["sample"]].get("purity_b", {})]
    bl = [lib[s["sample"]]["purity_b"]["fibroblast"] for s in passing if s["lesion"] not in PRIMARY_SET_LESIONS and "fibroblast" in lib[s["sample"]].get("purity_b", {})]
    nb_ok = sum(b <= S.C3B_MAX_B for b in bp)
    ctrl["C3b"] = dict(libraries_primary_set=len(bp), b_at_most_0_25=nb_ok, b_primary_set=span(bp, 3), b_lung=span(bl, 3),
                       passes=bool(len(bp) > 0 and nb_ok >= S.C3B_SHARE * len(bp)))
    # read the libraries: floor genes, C5 genes, MKI67, TOP2A; summed counts of every gene except the panel genes
    pats = build_patients()
    genes = list(L.FLOOR_GENES) + list(L.NEGATIVE_CONTROL) + list(L.POSITIVE_CONTROL)
    libs = read_libraries([s["sample"] for s in passing], genes, sum_comps=("malignant", "fibroblast"), drop=set(L.PANEL))
    libs_of = lambda p: [libs[n] for n in p["libraries"]]
    # C4
    for p in pats.values():
        p["c4"] = c4_patient(p, libs_of(p)) if p["mal50"] else {}
        p["exclude_all"] = p["c4"].get("exclude_all", False)
        p["exclude_fibroblast"] = p["c4"].get("exclude_fibroblast", False)
        p["exclude_mural"] = p["c4"].get("exclude_mural", False)
    c4 = {}
    prim = [p for p in pats.values() if p["primary_set"] and p["mal50"]]
    lung = [p for p in pats.values() if not p["primary_set"] and p["mal50"]]
    for ratio in ("PTPRC", "PECAM1"):
        v = [p["c4"]["malignant"][ratio] for p in prim if p["c4"]["malignant"][ratio] is not None]
        c4[ratio] = dict(evaluable=len(v), holds=sum(x <= S.C4_HOLDS for x in v), above_0_25=sum(x > S.C4_EXCLUDE for x in v),
                         ratio=span(v, 4), passes=bool(len(v) > 0 and sum(x <= S.C4_HOLDS for x in v) >= S.C4_SHARE * len(v)),
                         lung=span([p["c4"]["malignant"][ratio] for p in lung if p["c4"]["malignant"][ratio] is not None], 4))
        for comp in ("fibroblast", "mural"):
            w = [p["c4"][comp][ratio] for p in pats.values() if comp in p["c4"] and p["c4"][comp][ratio] is not None]
            c4[f"{ratio}_{comp}"] = dict(evaluable=len(w), above_0_10=sum(x > S.C4_HOLDS for x in w), above_0_25=sum(x > S.C4_EXCLUDE for x in w), ratio=span(w, 4))
    c4["passes"] = bool(c4["PTPRC"]["passes"] and c4["PECAM1"]["passes"])
    c4["excluded_all_analyses"] = dict(primary_set=sum(p["exclude_all"] for p in prim), lung=sum(p["exclude_all"] for p in lung))
    c4["excluded_from_fibroblast_analyses"] = sum(p["exclude_fibroblast"] for p in pats.values())
    c4["excluded_from_mural_analyses"] = sum(p["exclude_mural"] for p in pats.values())
    c4["col1a1_immune_over_malignant"] = span([p["c4"].get("col1a1_immune_over_malignant") for p in prim + lung], 4)
    ctrl["C4"] = c4
    # patients passing quality control for the uninformative rule; patients with both compartments
    qc = [p for p in prim if not p["exclude_all"]]
    both = [p for p in pats.values() if p["primary_set"] and eligible(p, "fibroblast")]
    for p in pats.values():
        p["both"] = eligible(p, "fibroblast")
    # C6: dynamic range, every gene that is not a panel or floor gene
    c6rows = []
    for p in both:
        assert len(p["libraries"]) == 1   # every primary-set patient has one library
        r = libs[p["libraries"][0]]
        keep = ~np.isin(r["all_symbols"], list(L.FLOOR_GENES) + list(L.PANEL))
        km, kf = r["all_sums"]["malignant"][keep], r["all_sums"]["fibroblast"][keep]
        nm, nf = int(r["tot"][cmask(r, "malignant")].sum()), int(r["tot"][cmask(r, "fibroblast")].sum())
        sel = S.c6_gene_mask(km, kf, nm, nf)
        n, p1, p50, p99, ev, holds = S.c6_patient(S.log2_ratio(km[sel], nm, kf[sel], nf))
        c6rows.append(dict(patient=p["patient"], genes=n, p1=p1, p50=p50, p99=p99, evaluable=ev, holds=holds))
        p["c6"] = c6rows[-1]
    c6_pass = S.c6_passes([x["holds"] for x in c6rows], [x["evaluable"] for x in c6rows])
    ev = [x for x in c6rows if x["evaluable"]]
    ctrl["C6"] = dict(patients=len(c6rows), evaluable=len(ev), holds=sum(x["holds"] for x in ev), passes=c6_pass,
                      genes=span([x["genes"] for x in c6rows], 0), p1=span([x["p1"] for x in ev], 2),
                      p50=span([x["p50"] for x in ev], 2), p99=span([x["p99"] for x in ev], 2))
    # C5: negative control, the primary analysis on 11 housekeeping genes
    prim_sel = lambda p: p["primary_set"]
    c5 = {}
    for gname in L.NEGATIVE_CONTROL:
        res, rows = compare(pats, libs_of, gname, "fibroblast", S.ALPHA_PRIMARY, select=prim_sel)
        c5[gname] = dict(k=res["k"], mean=rng_round(res["mean"]), lo=rng_round(res["lo"]), hi=rng_round(res["hi"]))
        for r in rows:
            pats[r["patient"]].setdefault("c5_L", {})[gname] = r["L"]
    means = [c5[g]["mean"] if c5[g]["mean"] is not None else float("nan") for g in L.NEGATIVE_CONTROL]
    c5_pass = bool(np.all(np.isfinite(means)) and S.c5_passes(means))
    ctrl["C5"] = dict(genes=c5, within_1=int(np.sum(np.abs(np.nan_to_num(means, nan=9)) <= 1)),
                      median=rng_round(np.nanmedian(means)), passes=c5_pass)
    # C7: positive control, MKI67 + TOP2A summed
    res, rows = compare(pats, libs_of, C7_NAME, "fibroblast", S.ALPHA_PRIMARY, select=prim_sel)
    cls7 = classify(res, c6_pass)
    ctrl["C7"] = dict(k=res["k"], mean=rng_round(res["mean"]), lo=rng_round(res["lo"]), hi=rng_round(res["hi"]),
                      tau=rng_round(res.get("tau")), share_positive=rng_round(res.get("share_positive")),
                      floor_malignant=rng_round(res.get("floor_a")), floor_fibroblast=rng_round(res.get("floor_b")),
                      cls=cls7, passes=cls7 == "mainly tumour cells")
    # the uninformative rule
    reasons = [c for c in ("C2", "C3", "C3b", "C4") if not ctrl[c]["passes"]]
    if len(qc) < S.MIN_PATIENTS:
        reasons.append(f"only {len(qc)} primary-set patients pass quality control")
    ctrl["patients"] = dict(total=len(pats), with_passing_library=sum(bool(p["libraries"]) for p in pats.values()),
                            primary_set=sum(p["primary_set"] for p in pats.values()),
                            primary_set_passing_qc=len(qc), primary_set_with_both_compartments=len(both),
                            lung_with_both_compartments=sum(p["both"] for p in pats.values() if not p["primary_set"]),
                            both_by_cohort={c: sum(p["cohort"] == c for p in both) for c in sorted({p["cohort"] for p in both})},
                            both_by_lesion={c: sum(p["lesion"] == c for p in both) for c in sorted({p["lesion"] for p in both})},
                            both_by_chemo={c: sum(p["chemo"] == c for p in both) for c in sorted({p["chemo"] for p in both})},
                            both_never_used=sum(p["never_used"] for p in both),
                            qc_by_chemo={c: sum(p["chemo"] == c for p in qc) for c in sorted({p["chemo"] for p in qc})})
    ctrl["uninformative"] = dict(declared=bool(reasons), reasons=reasons)
    ctrl["caps"] = dict(C5_failed_caps_H1_H2=not c5_pass, C6_failed_no_both=not c6_pass, C7_failed_both_is_inconclusive=not ctrl["C7"]["passes"])
    with open(CONTROLS_JSON, "w") as fh:
        json.dump(ctrl, fh, indent=1)
        fh.write("\n")
    # per-patient values: raw folder only (not in git)
    keep_keys = ("patient", "cohort", "lesion", "chemo", "method", "libraries", "first_row", "cells", "b_fib", "ref_classes",
                 "primary_set", "never_used", "mal50", "c3b_ok", "c4", "exclude_all", "exclude_fibroblast", "exclude_mural",
                 "both", "c6", "c5_L")
    json.dump({k: {kk: p.get(kk) for kk in keep_keys} for k, p in pats.items()}, open(os.path.join(RAW, "patients_controls.json"), "w"), indent=1, default=float)
    print("controls written:", CONTROLS_JSON, "sha256", sha256_file(CONTROLS_JSON))
    print(json.dumps({k: ctrl[k].get("passes") for k in ("C2", "C3", "C3b", "C4", "C5", "C6", "C7")}), ctrl["uninformative"])
    return ctrl


# ================================================================ panel genes (after the controls file is written)
def pooled_many(Y, V, alpha=S.ALPHA_DESCRIPTIVE):
    """pipeline/c25stats.pooled for many genes at once (rows of Y and V; NaN = not measurable). Returns k and mean."""
    ok = np.isfinite(Y) & np.isfinite(V)
    Y0, W = np.where(ok, Y, 0.0), np.where(ok, 1.0 / np.where(ok, V, 1.0), 0.0)
    k = ok.sum(axis=1)
    sw = W.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        mu_f = (W * Y0).sum(axis=1) / sw
        q = (W * (Y0 - mu_f[:, None]) ** 2 * ok).sum(axis=1)
        c = sw - (W ** 2).sum(axis=1) / sw
        tau2 = np.where(c > 0, np.maximum(0.0, (q - (k - 1)) / c), 0.0)
        ws = np.where(ok, 1.0 / (np.where(ok, V, 1.0) + tau2[:, None]), 0.0)
        mu = (ws * Y0).sum(axis=1) / ws.sum(axis=1)
    return k, mu


def run_panel():
    check_pipeline()
    if not os.path.exists(CONTROLS_JSON):
        sys.exit("controls.json is missing: run the controls stage first (the plan orders the controls before any panel gene)")
    ctrl = json.load(open(CONTROLS_JSON))
    saved = json.load(open(os.path.join(RAW, "patients_controls.json")))
    pats = build_patients()
    for k, p in pats.items():
        for kk in ("c4", "exclude_all", "exclude_fibroblast", "exclude_mural", "both", "c5_L", "c6"):
            p[kk] = saved[k].get(kk)
    passing = [n for p in pats.values() for n in p["libraries"]]
    genes = list(L.FLOOR_GENES) + list(L.PANEL) + list(L.NEGATIVE_CONTROL) + list(L.POSITIVE_CONTROL)
    libs = read_libraries([s["sample"] for s in L.SAMPLES if s["sample"] in passing], genes, sum_comps=("malignant", "fibroblast"))
    libs_of = lambda p: [libs[n] for n in p["libraries"]]
    for p in pats.values():
        for v in ("A", "B"):
            cells = {}
            for r in libs_of(p):
                for c, n in zip(*np.unique(r["comps"][v], return_counts=True)):
                    cells[str(c)] = cells.get(str(c), 0) + int(n)
            p["cells_" + v] = cells
    uninf = ctrl["uninformative"]["declared"]
    c5_pass, c6_pass, c7_pass = ctrl["C5"]["passes"], ctrl["C6"]["passes"], ctrl["C7"]["passes"]
    prim_sel = lambda p: p["primary_set"]
    csv_rows, summ = [], dict(controls=ctrl)

    def add(analysis, gene, comparison, pset, res, level, cls=None):
        csv_rows.append(dict(analysis=analysis, gene=gene, comparison=comparison, patient_set=pset, measurable_patients=res["k"],
                             pooled_log2_ratio=rng_round(res.get("mean"), 3), lo=rng_round(res.get("lo"), 3), hi=rng_round(res.get("hi"), 3),
                             interval=level, fold=rng_round(2 ** res["mean"], 2) if res.get("mean") is not None else None,
                             fold_lo=rng_round(2 ** res["lo"], 2) if res.get("lo") is not None else None,
                             fold_hi=rng_round(2 ** res["hi"], 2) if res.get("hi") is not None else None,
                             between_patient_sd=rng_round(res.get("tau"), 3), share_positive=rng_round(res.get("share_positive"), 3),
                             L_min=rng_round(res.get("L_min"), 2), L_max=rng_round(res.get("L_max"), 2),
                             above_floor_malignant=rng_round(res.get("floor_a"), 3), above_floor_other=rng_round(res.get("floor_b"), 3),
                             above_floor_both=rng_round(res.get("floor_both"), 3), above_floor_neither=rng_round(res.get("floor_neither"), 3),
                             cls=cls or ""))

    def brief(res, cls=None):
        return dict(k=res["k"], mean=rng_round(res.get("mean"), 3), lo=rng_round(res.get("lo"), 3), hi=rng_round(res.get("hi"), 3),
                    fold=rng_round(2 ** res["mean"], 2) if res.get("mean") is not None else None,
                    fold_lo=rng_round(2 ** res["lo"], 2) if res.get("lo") is not None else None,
                    fold_hi=rng_round(2 ** res["hi"], 2) if res.get("hi") is not None else None,
                    tau=rng_round(res.get("tau"), 3), share_positive=rng_round(res.get("share_positive"), 3),
                    share_negative=rng_round(res.get("share_negative"), 3), L_min=rng_round(res.get("L_min"), 2), L_max=rng_round(res.get("L_max"), 2),
                    floor_malignant=rng_round(res.get("floor_a"), 3), floor_other=rng_round(res.get("floor_b"), 3),
                    floor_both=rng_round(res.get("floor_both"), 3), floor_neither=rng_round(res.get("floor_neither"), 3), cls=cls)

    # ---- primary analysis (H1, H2)
    prim_rows = {}
    summ["primary"] = {}
    for g in L.PRIMARY:
        res, rows = compare(pats, libs_of, g, "fibroblast", S.ALPHA_PRIMARY, select=prim_sel)
        cls = None if uninf else classify(res, c6_pass)
        verdict = S.hypothesis_verdict(cls, uninf, c5_pass, c7_pass)
        prim_rows[g] = rows
        meas = [pats[r["patient"]] for r in rows]
        summ["primary"][g] = dict(brief(res, cls), verdict=verdict,
                                  chemo_of_measurable={c: sum(p["chemo"] == c for p in meas) for c in sorted({p["chemo"] for p in meas})},
                                  cohorts_of_measurable={c: sum(p["cohort"] == c for p in meas) for c in sorted({p["cohort"] for p in meas})},
                                  never_used_measurable=sum(p["never_used"] for p in meas),
                                  reads_per_cell_malignant=span([r["ka"] / r["ca"] for r in rows], 3),
                                  reads_per_cell_fibroblast=span([r["kb"] / r["cb"] for r in rows], 3),
                                  all_reads_per_cell_ratio_mal_over_fib=span([(r["Na"] / r["ca"]) / (r["Nb"] / r["cb"]) for r in rows], 2))
        add("primary (H1/H2)", g, "malignant vs stromal fibroblasts", "primary set", res, "97.5%", cls)
        print("PRIMARY", g, summ["primary"][g], flush=True)

    # ---- secondary 1 and 2: all 17 genes against the fibroblast compartment and every other compartment
    summ["secondary_1"], summ["secondary_2"] = {}, {}
    for g in L.PANEL:
        res, rows = compare(pats, libs_of, g, "fibroblast", S.ALPHA_DESCRIPTIVE, select=prim_sel)
        if res["k"] < S.MIN_PATIENTS:
            cls = "not measurable"
        elif res["floor_neither"] >= S.DIRECTION_SHARE:
            cls = "not above background in malignant cells or fibroblasts"
        else:
            cls = classify(res, c6_pass)
        summ["secondary_1"][g] = brief(res, cls)
        add("secondary 1 (descriptive)", g, "malignant vs stromal fibroblasts", "primary set", res, "95%", cls)
        summ["secondary_2"][g] = {}
        for b in OTHERS:
            res2, _ = compare(pats, libs_of, g, b, S.ALPHA_DESCRIPTIVE, select=prim_sel)
            summ["secondary_2"][g][b] = brief(res2)
            add("secondary 2 (descriptive)", g, f"malignant vs {b}", "primary set", res2, "95%")
    # pre-set reading for lead 2 (KDR against endothelial cells)
    kd = summ["secondary_2"]["KDR"]["endothelial"]
    if kd["k"] >= 8 and kd["mean"] <= S.LEAD2_MEAN and kd["hi"] < S.LEAD2_HI and kd["floor_other"] >= 0.75 and kd["floor_malignant"] < S.LEAD2_FLOOR_LOW:
        lead2 = "VEGFR2 (KDR) RNA was found in blood-vessel cells and was not above background in malignant cells"
    elif kd["k"] >= 8 and kd["floor_malignant"] >= 0.75:
        lead2 = "KDR RNA was also found in malignant cells"
    else:
        lead2 = "these data do not settle the question"
    summ["lead2_reading"] = lead2

    # ---- secondary 3: which compartment has the highest CPM; secondary 4: share of reads by compartment
    comps3 = ("malignant", "fibroblast", "mural", "endothelial", "myeloid", "osteoclast", "lymphoid")
    qc_pats = [p for p in pats.values() if p["primary_set"] and p["mal50"] and not p["exclude_all"]]
    summ["secondary_3"], summ["secondary_4"] = {}, {}
    for g in L.PANEL:
        top, shares = {c: 0 for c in comps3}, {c: [] for c in comps3}
        n_pat = 0
        for p in qc_pats:
            ls = libs_of(p)
            allk = sum(int(gvec(r, g).sum()) for r in ls)
            vals = {}
            for c in comps3:
                if cells_in(p, c) < S.MIN_CELLS:
                    continue
                if c == "fibroblast" and (not p["c3b_ok"] or p["exclude_fibroblast"]):
                    continue
                if c == "mural" and p["exclude_mural"]:
                    continue
                k = sum(int(gvec(r, g)[cmask(r, c)].sum()) for r in ls)
                n = sum(int(r["tot"][cmask(r, c)].sum()) for r in ls)
                vals[c] = (k, n)
                if allk:
                    shares[c].append(k / allk)
            if sum(k for k, n in vals.values()) < S.MIN_READS:
                continue
            n_pat += 1
            top[max(vals, key=lambda c: cpm(*vals[c]))] += 1
        summ["secondary_3"][g] = dict(patients=n_pat, highest=top)
        summ["secondary_4"][g] = {c: span(v, 3) for c, v in shares.items()}

    # extra condition for the public sentence "mainly in tumour cells, among the cell types measured"
    summ["extra_condition"] = {}
    for g in L.PRIMARY:
        t = summ["secondary_3"][g]["highest"]
        mal_top = t["malignant"] > max(v for c, v in t.items() if c != "malignant")
        big = [b for b in OTHERS if summ["secondary_2"][g][b]["k"] >= 8]
        all_pos = all(summ["secondary_2"][g][b]["mean"] > 0 for b in big)
        summ["extra_condition"][g] = dict(malignant_highest_in_most=bool(mal_top), comparisons_with_8=len(big),
                                          all_above_0=bool(all_pos), holds=bool(mal_top and len(big) >= 3 and all_pos))

    # ---- secondary 5 and 6: per-cell shares in malignant cells
    summ["secondary_5"], summ["secondary_6"] = {}, {}
    for g in L.PANEL:
        obs, exp_, above, het = [], [], 0, 0
        for p in qc_pats:
            ls = libs_of(p)
            rng = S.rng_for(ls[0]["i"], grow(ls[0], g), 5)
            o = e = n = 0.0
            zero_obs = zero_exp = 0.0
            kmal = sum(int(gvec(r, g)[cmask(r, "malignant")].sum()) for r in ls)
            nmal = sum(int(r["tot"][cmask(r, "malignant")].sum()) for r in ls)
            for r in ls:
                mk = cmask(r, "malignant")
                gv, tot = gvec(r, g)[mk], r["tot"][mk]
                thin = rng.hypergeometric(gv, tot - gv, S.THIN_READS)
                o += float((thin >= 1).sum())
                e += float(mk.sum()) * (1 - np.exp(-rho(r, mk, "malignant") * S.THIN_READS * gshare(r, g)))
                n += float(mk.sum())
                zero_obs += float((gv == 0).sum())
                zero_exp += float(np.exp(-tot * kmal / nmal).sum())
            obs.append(o / n); exp_.append(e / n); above += (o / n) > (e / n)
            het += (zero_obs / n - zero_exp / n) > 0.20
        summ["secondary_5"][g] = dict(patients=len(obs), share_with_read=span(obs, 3), ambient_expected=span(exp_, 3), patients_above_ambient=int(above))
        summ["secondary_6"][g] = dict(patients=len(obs), patients_zero_share_20_points_above_expected=int(het))

    # ---- secondary 8: by group (primary genes; every lesion). As the plan says, each group gives the number of
    # patients and the range only (no median, which with 3 patients would be a single patient's value); groups of
    # fewer than 3 patients give the number only.
    summ["secondary_8"] = {}
    for g in L.PRIMARY:
        res, rows = compare(pats, libs_of, g, "fibroblast", S.ALPHA_DESCRIPTIVE)
        out = {}
        for attr in ("lesion", "chemo", "cohort", "method"):
            grp = {}
            for r in rows:
                grp.setdefault(pats[r["patient"]][attr], []).append(r["L"])
            out[attr] = {k: (dict(n=len(v), min=round(min(v), 2), max=round(max(v), 2)) if len(v) >= 3 else dict(n=len(v)))
                         for k, v in sorted(grp.items())}
        summ["secondary_8"][g] = out

    # ---- secondary 9: sensitivity analyses of H1 and H2 (no verdict changes)
    def amb(p, r):
        ka, kb = max(r["ka"] - r["lam_a"], 0.0), max(r["kb"] - r["lam_b"], 0.0)
        return dict(r, L=float(S.log2_ratio(ka, r["Na"], kb, r["Nb"])), var=max(r["var"], float(S.poisson_var(ka, kb))))

    def recentre(p, r):
        c = p.get("c5_L") or {}
        return dict(r, L=r["L"] - float(np.median(list(c.values())))) if c else r
    sens = [("never-used patients only", dict(select=lambda p: p["primary_set"] and p["never_used"])),
            ("all lesions, lung metastases included", dict(select=None)),
            ("primary tumours only", dict(select=lambda p: p["lesion"] == "primary")),
            ("method A calls alone", dict(select=prim_sel, variant="A")),
            ("method B calls alone", dict(select=prim_sel, variant="B")),
            ("fibroblasts and mural cells pooled", dict(select=prim_sel, b="fibroblast+mural")),
            ("fibroblasts with muscle-class cells added back", dict(select=prim_sel, b="fibroblast+muscle")),
            ("ambient-corrected L", dict(select=prim_sel, transform=amb))]
    for c in ("GSE152048", "GSE162454", "GSE299023", "GSE318840"):
        sens.append((f"leaving out {c}", dict(select=lambda p, c=c: p["primary_set"] and p["cohort"] != c)))
    sens += [("leaving out patients with fewer than two reference classes", dict(select=lambda p: p["primary_set"] and min(p["ref_classes"] or [0]) >= 2)),
             ("without the 10-read minimum", dict(select=prim_sel, min_reads=0)),
             ("L re-centred on the patient's median over the 11 C5 genes", dict(select=prim_sel, transform=recentre))]
    summ["secondary_9"] = {}
    for g in L.PRIMARY:
        out = {}
        for name, kw in sens:
            b = kw.pop("b", "fibroblast") if "b" in kw else "fibroblast"
            res, _ = compare(pats, libs_of, g, b, S.ALPHA_PRIMARY, **kw)
            cls = classify(res, c6_pass) if res["k"] >= S.MIN_PATIENTS else None
            out[name] = brief(res, cls)
            add("secondary 9 (sensitivity)", g, name, "", res, "97.5%", cls or "")
            if b != "fibroblast":
                kw["b"] = b
        y = np.array([r["L"] for r in prim_rows[g]])
        if len(y) >= 2:
            t = stats.ttest_1samp(y, 0.0)
            npos = int((y > 0).sum()); nnz = int((y != 0).sum())
            out["unweighted t-test"] = dict(k=len(y), mean=round(float(y.mean()), 3), p=round(float(t.pvalue), 4))
            out["sign test"] = dict(k=nnz, positive=npos, p=round(float(stats.binomtest(npos, nnz).pvalue), 4))
        if summ["primary"][g]["cls"] == "both":
            rows = prim_rows[g]
            f_found = None
            for f in np.arange(0.0, 0.99, 0.001):
                ys = []
                for r in rows:
                    cm, cf_ = (r["ka"] + 0.5) / r["Na"], (r["kb"] + 0.5) / r["Nb"]
                    corr = (cf_ - f * cm) / (1 - f)
                    ys.append(np.log2(cm / corr) if corr > 0 else 20.0)
                pr = S.pooled(ys, [r["var"] for r in rows], alpha=S.ALPHA_PRIMARY)
                if pr["lo"] <= -1 or pr["hi"] >= 1:
                    f_found = round(float(f), 3)
                    break
            out["smallest tumour share f that leaves +-1"] = f_found
        summ["secondary_9"][g] = out

    # ---- secondary 10: context among all genes (counting-noise variance; 95%)
    both_pats = [p for p in pats.values() if p["primary_set"] and p["both"]]
    syms = sorted(set().union(*[set(libs[p["libraries"][0]]["all_symbols"]) for p in both_pats])) if both_pats else []
    ix = {s: i for i, s in enumerate(syms)}
    Y = np.full((len(syms), len(both_pats)), np.nan); V = Y.copy()
    for jj, p in enumerate(both_pats):
        r = libs[p["libraries"][0]]
        km, kf = r["all_sums"]["malignant"], r["all_sums"]["fibroblast"]
        nm, nf = int(r["tot"][cmask(r, "malignant")].sum()), int(r["tot"][cmask(r, "fibroblast")].sum())
        rows_ = np.array([ix[s] for s in r["all_symbols"]])
        ok = (km + kf) >= S.MIN_READS
        Y[rows_[ok], jj] = S.log2_ratio(km[ok], nm, kf[ok], nf)
        V[rows_[ok], jj] = S.poisson_var(km[ok], kf[ok])
    kk, mu = pooled_many(Y, V)
    good = kk >= S.MIN_PATIENTS
    summ["secondary_10"] = dict(genes_with_8=int(good.sum()), all_genes_median=rng_round(np.median(mu[good]), 3),
                                percentile={g: (rng_round(stats.percentileofscore(mu[good], mu[ix[g]], kind="mean"), 1) if g in ix and good[ix[g]] else None) for g in L.PANEL + L.NEGATIVE_CONTROL})

    # ---- secondary 11 and 12: cells and reads per cell
    tot_cells = {}
    for p in pats.values():
        for c, n in p["cells"].items():
            tot_cells[c] = tot_cells.get(c, 0) + n
    mrpc = []
    for p in both_pats:
        r = libs[p["libraries"][0]]
        mrpc.append(float(np.median(r["tot"][cmask(r, "malignant")]) / np.median(r["tot"][cmask(r, "fibroblast")])))
    # per library (passing libraries only), for every compartment: cells, and the median reads per cell where the
    # library has any such cell; reported as the number of libraries and the range (aggregate only)
    comp_names = sorted(set().union(*[set(np.unique(r["comps"]["main"]).tolist()) for r in libs.values()]))
    per_lib_cells = {c: span([int((r["comps"]["main"] == c).sum()) for r in libs.values()], 0) for c in comp_names}
    per_lib_cells["all cells passing quality control"] = span([int(len(r["tot"])) for r in libs.values()], 0)
    # (fewer than 4 libraries: no median; fewer than 3: the number only, so that no single library's value is shown)
    def span_small(vals, d=0):
        out = span(vals, d)
        if out["n"] < 4:
            out.pop("median", None)
        return out if out["n"] >= 3 else dict(n=out["n"])
    per_lib_mrpc = {c: span_small([float(np.median(r["tot"][r["comps"]["main"] == c])) for r in libs.values()
                                   if (r["comps"]["main"] == c).any()], 0) for c in comp_names}
    summ["secondary_11"] = dict(cells_by_compartment_passing_libraries=tot_cells,
                                cells_per_library_by_compartment=per_lib_cells,
                                median_reads_per_cell_per_library_by_compartment=per_lib_mrpc,
                                malignant_cells_per_patient_both=span([p["cells"]["malignant"] for p in both_pats], 0),
                                fibroblast_cells_per_patient_both=span([p["cells"]["fibroblast"] for p in both_pats], 0),
                                median_reads_per_cell_ratio_mal_over_fib=span(mrpc, 2))
    summ["secondary_7"] = {g: dict(tau=summ["secondary_1"][g]["tau"], L_min=summ["secondary_1"][g]["L_min"], L_max=summ["secondary_1"][g]["L_max"]) for g in L.PANEL}
    summ["c7_c5_reference"] = dict(C5_median=ctrl["C5"]["median"], C7=ctrl["C7"])

    # ---- outputs
    with open(os.path.join(OUT, "results.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(csv_rows[0]))
        w.writeheader()
        w.writerows(csv_rows)
    with open(os.path.join(OUT, "summary.json"), "w") as fh:
        json.dump(summ, fh, indent=1, default=float)
        fh.write("\n")
    per_patient = {g: [dict(patient=r["patient"], L=r["L"], var=r["var"], ka=r["ka"], kb=r["kb"], Na=r["Na"], Nb=r["Nb"], ca=r["ca"], cb=r["cb"],
                            above_a=r["above_a"], above_b=r["above_b"]) for r in prim_rows[g]] for g in L.PRIMARY}
    json.dump(per_patient, open(os.path.join(RAW, "patient_values_primary.json"), "w"), indent=1, default=float)
    figures(summ)
    print("verdicts:", {g: (summ["primary"][g]["cls"], summ["primary"][g]["verdict"]) for g in L.PRIMARY})
    return summ


# ================================================================ figures
INK, MUTED, GRID = "#1d2430", "#525b6b", "#e2e5ea"


def figures(summ):
    os.makedirs(FIG, exist_ok=True)
    # 1. forest: malignant cells against the fibroblast compartment, every panel gene and control C7
    rows = []
    for g in L.PANEL:
        r = summ["primary"][g] if g in L.PRIMARY else summ["secondary_1"][g]
        if r["mean"] is None:
            continue
        lab = f"{g} ({'primary, 97.5%' if g in L.PRIMARY else 'descriptive, 95%'}; {r['k']} patients)"
        rows.append((lab, r, "#1f5fa8" if g in L.PRIMARY else "#6b7686"))
    c7 = summ["controls"]["C7"]
    if c7["mean"] is not None:
        rows.append((f"Control C7: MKI67 + TOP2A (97.5%; {c7['k']} patients)", c7, "#b0592a"))
    W, top, rh, left = 980, 76, 28, 400
    H = top + rh * len(rows) + 66
    lo_ax, hi_ax = 1 / 32, 32.0
    X = lambda v: left + (np.log2(min(max(v, lo_ax), hi_ax)) - np.log2(lo_ax)) / (np.log2(hi_ax) - np.log2(lo_ax)) * (W - left - 170)
    title = "Malignant cells against the same sample's non-malignant connective-tissue cells (fibroblasts and similar cells)"
    sub = "Pooled ratio of the gene's share of RNA reads, malignant over connective-tissue cells (fold, log scale; above 1 = more in malignant cells)"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="system-ui, sans-serif" font-size="13" role="img" aria-label="{html.escape(title)}">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="26" font-weight="600" fill="{INK}" font-size="12">{html.escape(title)}</text>',
         f'<text x="16" y="44" fill="{MUTED}" font-size="12">{html.escape(sub)}</text>']
    for v in (1 / 32, 1 / 8, 1 / 2, 1, 2, 8, 32):
        s.append(f'<line x1="{X(v):.1f}" y1="{top - 8}" x2="{X(v):.1f}" y2="{H - 52}" stroke="{MUTED if v == 1 else GRID}"/>')
        s.append(f'<text x="{X(v):.1f}" y="{H - 36}" text-anchor="middle" fill="{MUTED}" font-size="12">{("1/%d" % round(1 / v)) if v < 1 else "%g" % v}</text>')
    for i, (label, r, col) in enumerate(rows):
        y = top + rh * i + rh / 2
        s.append(f'<text x="16" y="{y + 4:.1f}" fill="{INK}">{html.escape(label)}</text>')
        s.append(f'<line x1="{X(2 ** r["lo"]):.1f}" y1="{y:.1f}" x2="{X(2 ** r["hi"]):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2"/>')
        s.append(f'<circle cx="{X(2 ** r["mean"]):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        s.append(f'<text x="{W - 10}" y="{y + 4:.1f}" text-anchor="end" fill="{MUTED}" font-size="12">{2 ** r["mean"]:.2f} ({2 ** r["lo"]:.2f}–{2 ** r["hi"]:.2f})</text>')
    note = "RNA from dissociated cells, public data; primary tumours and recurrences; patients pooled (random effects). Not protein. Intervals are cut at the axis edge."
    s.append(f'<text x="16" y="{H - 14}" fill="{MUTED}" font-size="11">{html.escape(note)}</text>')
    s.append("</svg>")
    open(os.path.join(FIG, "engine25_target_location.svg"), "w").write("\n".join(s))

    # 2. grid: malignant cells against every compartment (pooled log2 ratio, 95% interval; descriptive)
    cols = ("fibroblast",) + OTHERS
    names = {"fibroblast": "Connective-tissue", "mural": "Mural", "endothelial": "Blood-vessel", "myeloid": "Myeloid",
             "osteoclast": "Osteoclast", "lymphoid": "Lymphoid"}
    W2, left2, cw, rh2, top2 = 980, 110, 140, 26, 96
    H2 = top2 + rh2 * len(L.PANEL) + 60

    def colour(v):
        if v is None:
            return "#f4f5f7"
        t = max(-1.0, min(1.0, v / 4.0))
        if t >= 0:
            return "#%02x%02x%02x" % (int(255 - 200 * t), int(255 - 140 * t), int(255 - 60 * t))
        t = -t
        return "#%02x%02x%02x" % (int(255 - 40 * t), int(255 - 150 * t), int(255 - 200 * t))
    t2 = "Malignant cells against each other cell compartment: pooled log2 ratio of the gene's share of RNA reads"
    st2 = "Per patient, then pooled (descriptive, 95% intervals). +1 = twice the share in malignant cells; -1 = half. Blank: fewer than 2 measurable patients."
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" font-family="system-ui, sans-serif" font-size="12" role="img" aria-label="{html.escape(t2)}">',
         f'<rect width="{W2}" height="{H2}" fill="#ffffff"/>',
         f'<text x="16" y="26" font-weight="600" fill="{INK}" font-size="12">{html.escape(t2)}</text>',
         f'<text x="16" y="44" fill="{MUTED}" font-size="11">{html.escape(st2)}</text>']
    for ci, c in enumerate(cols):
        s.append(f'<text x="{left2 + cw * ci + cw / 2:.0f}" y="{top2 - 12}" text-anchor="middle" fill="{INK}" font-weight="600">{names[c]}</text>')
    for gi, g in enumerate(L.PANEL):
        y = top2 + rh2 * gi
        s.append(f'<text x="16" y="{y + rh2 / 2 + 4:.0f}" fill="{INK}">{g}</text>')
        for ci, c in enumerate(cols):
            r = summ["secondary_1"][g] if c == "fibroblast" else summ["secondary_2"][g][c]
            v = r["mean"]
            x = left2 + cw * ci
            s.append(f'<rect x="{x + 2}" y="{y + 2}" width="{cw - 4}" height="{rh2 - 4}" fill="{colour(v)}" stroke="{GRID}"/>')
            if v is not None:
                s.append(f'<text x="{x + cw / 2:.0f}" y="{y + rh2 / 2 + 4:.0f}" text-anchor="middle" fill="{INK}">{v:+.1f} (n={r["k"]})</text>')
    s.append(f'<text x="16" y="{H2 - 16}" fill="{MUTED}" font-size="11">{html.escape("Blue: more in malignant cells; orange: more in the other compartment. RNA from dissociated cells in public data, primary tumours and recurrences. Not protein.")}</text>')
    s.append("</svg>")
    open(os.path.join(FIG, "engine25_compartments.svg"), "w").write("\n".join(s))


# ================================================================ main
if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "fetch":
        sys.exit(subprocess.run([sys.executable, os.path.join(HERE, "engine_cycle25_fetch.py")] + sys.argv[2:]).returncode)
    elif arg == "stage1":
        run_stage1()
    elif arg == "controls":
        run_controls()
    elif arg == "panel":
        run_panel()
    elif arg == "":
        run_stage1()
        run_controls()
        run_panel()
    else:
        sys.exit(__doc__)
