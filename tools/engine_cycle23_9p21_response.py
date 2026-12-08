#!/usr/bin/env python3
"""Engine cycle 23: in pre-chemotherapy biopsies from two European cohorts, processed together, does 9p21
(CDKN2A/MTAP) copy-number loss go with a poor response to chemotherapy before surgery?

Pre-registered in research_notes/Engine/cycle-23-9p21-response/PREREGISTRATION.md (commit 67cdfeb), with the
second-model consultation in consultation.md and the processing thresholds in thresholds_fixed_before_processing.txt
beside it.

  python3 tools/engine_cycle23_9p21_response.py fetch            # small files (annotations, CDF, marker positions, the
                                                                 # Leiden authors' values in the check windows; about
                                                                 # 90 MB) into data/engine/cycle23/raw/ (not in git),
                                                                 # each checked against tools/engine_cycle23_manifest.json
  python3 tools/engine_cycle23_9p21_response.py [--dest DIR] [--keep-signal]
                                                                 # process the 79 CEL files, then the analysis

Processing (tools/snp6_cel.py, tools/snp6cn.py): the 79 CEL files (32 Leiden tumours, GEO GSE33153; 44 Munich
tumours, ArrayExpress E-MTAB-3034; 3 Leiden normal controls, GEO GSE22984, used only for the quantile target) total
4.2 GB. Each is downloaded to DIR (default /dev/shm/c23, a RAM disk), checked against its SHA-256 in the manifest,
reduced to its marker signal (log2 theta, float16, about 3.7 MB) and deleted. The signal files are deleted after the
analysis unless --keep-signal is given. Raw CEL files are never written to the repository.

Method, as pre-registered: per-cohort tumour-median reference; log2 ratio re-centred on the array's autosomal median;
gene value = median of markers within the gene +/-100 kb (GRCh37); 9p21 loss score = minus the 9p21 region value
(MTAP start to CDKN2A end); z-scored within each cohort across the patients with a response (ddof 1); logistic model
of poor response on the z-score plus a cohort indicator (Newton-Raphson, cycle 15's code extended by one term), with
Firth's penalised likelihood and profile intervals on non-convergence or |coefficient| or SE above 10; Wald 95%
interval; built-in check 1 (Spearman >= 0.8 against the Leiden authors' values) gates the verdict; "Refuted" must
also hold without flat arrays.

Outputs (aggregate only; no per-patient copy-number table): data/engine/cycle23/results.csv,
data/engine/cycle23/summary.json, docs/figures/engine23_9p21_response.svg
"""
import concurrent.futures as cf
import csv
import gzip
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time

import numpy as np
from scipy import stats
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine_cycle01_ramp1 as c1             # noqa: E402  (read_matrix, probe_map, gene_values: cycle 1's probe rule)
import engine_cycle15_chemo_response as c15   # noqa: E402  (z, logistic, pool)
import engine_cycle23_fetch as F              # noqa: E402  (verified downloads)
import snp6_cel                               # noqa: E402
import snp6cn as cn                           # noqa: E402

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "engine", "cycle23", "raw")
C1RAW = os.path.join(ROOT, "data", "engine", "cycle01", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle23")
FIG = os.path.join(ROOT, "docs", "figures")
C22 = os.path.join(ROOT, "data", "engine", "cycle22", "summary.json")
PLAN = "research_notes/Engine/cycle-23-9p21-response/PREREGISTRATION.md"
COMMIT = "67cdfeb"

# GRCh37, the same coordinates as cycle 22 (plan, "Processing", step 8)
REGIONS = {"9p21 region": (9, 21802635, 21995323), "MYC": (8, 128747680, 128755197),
           "CDKN2A": (9, 21967751, 21995323), "MTAP": (9, 21802635, 21941114), "CDK4": (12, 58141510, 58146093)}
FLANK = 100_000
LOSS, DEEP, AMP, GAIN = -0.621, -1.0, 1.0, 0.585          # cycle 22's call thresholds
FAIL_DLRS, NOISY_X, FLAT_SD = 0.80, 1.5, 0.08              # thresholds_fixed_before_processing.txt
GATE_RHO = 0.8
FOCAL_K = 25
Z95 = stats.norm.ppf(0.975)
TARGET_FREQ = {"MYC amplification": 0.321, "CDKN2A relative loss": 0.481, "CDKN2A deep deletion": 0.136}
FEAS = {"GSM820994": False, "GSM820995": False, "OS_011": False, "OS_005": True, "OS_016": True}   # flat in feasibility


# ================================================================ processing (outcome-free)
def cel_path(dest, name):
    return os.path.join(dest, F.cel_url(name)[1])


def signal_path(dest, name):
    return os.path.join(dest, "signal", f"{name}.npy")


def process(dest):
    """Download, verify, reduce to log2 theta and delete each CEL file. Resumable: arrays already reduced are skipped."""
    os.makedirs(os.path.join(dest, "signal"), exist_ok=True)
    idx = os.path.join(dest, "cdf_index.npz")
    if not os.path.exists(idx):
        t = time.time()
        print("CDF index:", snp6_cel.parse_cdf(os.path.join(RAW, "A-AFFY-142.cdf.gz"), idx), f"{time.time() - t:.0f} s", flush=True)
    D = cn.Design(idx, os.path.join(RAW, "GPL6801_positions.tsv.gz"))
    tpath = os.path.join(dest, "target.npy")
    if not os.path.exists(tpath):
        paths = F.fetch_cel(F.NORMALS, dest)
        L = [D.probe_log2(p) for p in paths]
        target = np.mean([np.sort(v) for v in L], axis=0).astype(np.float32)
        for nm, l, p in zip(F.NORMALS, L, paths):
            np.save(signal_path(dest, nm), np.log2(D.theta(cn.quantile_normalise(l, target))).astype(np.float16))
            os.remove(p)
        np.save(tpath, target)
    target = np.load(tpath)
    todo = [n for n in F.LEIDEN + F.MUNICH if not os.path.exists(signal_path(dest, n))]
    print(f"design: {D.n} markers; arrays to process: {len(todo)}", flush=True)

    def dl(name):
        for attempt in range(3):
            try:
                return F.fetch_cel([name], dest)[0]
            except BaseException as e:   # noqa: BLE001  (fetch raises SystemExit on failure)
                print(f"  download of {name} failed (attempt {attempt + 1}): {e}", flush=True)
                time.sleep(20)
        return None

    failed = []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(dl, n): n for n in todo}
        for fu in cf.as_completed(futs):
            name, p = futs[fu], fu.result()
            if p is None:
                failed.append(name)
                continue
            try:
                th = D.theta(cn.quantile_normalise(D.probe_log2(p), target))
                np.save(signal_path(dest, name), np.log2(th).astype(np.float16))
                print(f"  processed {name}", flush=True)
            except Exception as e:   # noqa: BLE001
                print(f"  could not read {name}: {e}", flush=True)
                failed.append(name)
            finally:
                os.remove(p)
    return D, failed


# ================================================================ annotations
def series_header(path):
    rows = {}
    with gzip.open(path, "rt", errors="replace") as fh:
        for line in fh:
            if line.startswith("!series_matrix_table_begin"):
                break
            if line.startswith("!Sample_"):
                k, *v = line.rstrip("\n").split("\t")
                rows.setdefault(k, []).append([x.strip('"') for x in v])
    chars = [dict() for _ in rows["!Sample_geo_accession"][0]]
    for v in rows.get("!Sample_characteristics_ch1", []):
        for d, x in zip(chars, v):
            if ": " in x:
                k, val = x.split(": ", 1)
                d[k] = val
    return rows["!Sample_geo_accession"][0], rows["!Sample_title"][0], chars


def lid(title):
    m = re.search(r"(L\d+)", title)
    return m.group(1) if m else None


def annotations():
    """Array name -> cohort, patient id, response (1 poor, 0 good, nan unknown), recorded sex (Leiden)."""
    gsm, titles, ch = series_header(os.path.join(RAW, "GSE33153_series_matrix.txt.gz"))
    A = {}
    for g, t, c in zip(gsm, titles, ch):
        h = c.get("huvos grade", "")
        y = 1.0 if h in ("1", "2", "1 or 2") else 0.0 if h in ("3", "4", "3 or 4") else np.nan
        A[g] = {"cohort": "Leiden", "pid": lid(t), "y": y, "sex": c.get("gender", "unknown")}
    S = list(csv.reader(open(os.path.join(RAW, "E-MTAB-3034.sdrf.txt")), delimiter="\t"))
    h = S[0]
    for r in S[1:]:
        v = r[h.index("Characteristics[clinical information]")].lower()
        y = 0.0 if "good responder" in v else 1.0 if "poor responder" in v else np.nan
        A[r[h.index("Array Data File")].replace(".CEL", "")] = {"cohort": "Munich", "pid": r[h.index("Source Name")], "y": y, "sex": None}
    assert sorted(A) == sorted(F.LEIDEN + F.MUNICH)
    return A


# ================================================================ per-array measures (outcome-free)
def per_array(dest, D, A):
    """Per-cohort reference, log2 ratios and the scalar measures of every tumour array. Only scalars are kept."""
    names = F.LEIDEN + F.MUNICH
    win = {g: D.window(*REGIONS[g], FLANK) for g in REGIONS}
    win["9p21 region, no flanks"] = D.window(*REGIONS["9p21 region"], 0)
    focal_idx = D.order[win["CDKN2A"][D.order]]           # CDKN2A +/-100 kb in genome order
    nref = np.median(np.vstack([np.exp2(np.load(signal_path(dest, n)).astype(np.float64)) for n in F.NORMALS]), axis=0)
    lnref = np.log2(nref)
    M, failed = {}, []
    for cohort in ("Leiden", "Munich"):
        members = [n for n in names if A[n]["cohort"] == cohort and os.path.exists(signal_path(dest, n))]
        failed += [n for n in names if A[n]["cohort"] == cohort and not os.path.exists(signal_path(dest, n))]
        for _ in range(2):                                 # second pass only if an array fails the DLRS rule
            L = np.vstack([np.load(signal_path(dest, n)).astype(np.float32) for n in members])
            ref = np.log2(np.median(np.exp2(L.astype(np.float64)), axis=0))
            out = {}
            for i, n in enumerate(members):
                raw = L[i].astype(np.float64) - ref
                m = cn.recentre(raw, D.auto)
                mn = cn.recentre(L[i].astype(np.float64) - lnref, D.auto)
                f = m[focal_idx]
                run = np.array([np.median(f[k:k + FOCAL_K]) for k in range(len(f) - FOCAL_K + 1)])
                out[n] = {"dlrs": cn.dlrs(m, D), "profile_sd": cn.profile_sd(m, D), "profile_sd_normals": cn.profile_sd(mn, D),
                          "x_median": float(np.median(m[D.chr == 23])), "y_median": float(np.median(m[D.chr == 24])),
                          "spread_mad": float(np.median(np.abs(m[D.auto] - np.median(m[D.auto])))),
                          "focal_loss": float(-run.min()),
                          **{g: float(np.median(m[w])) for g, w in win.items()},
                          **{f"{g} uncentred": float(np.median(raw[w])) for g, w in win.items()}}
            bad = [n for n in members if out[n]["dlrs"] > FAIL_DLRS]
            if not bad:
                break
            failed += bad
            members = [n for n in members if n not in bad]
        M.update(out)
    nwin = {g: int(w.sum()) for g, w in win.items()}
    nwin["focal markers"] = int(len(focal_idx))
    return M, sorted(set(failed)), nwin


def qc_flags(M, A):
    """Noisy (DLRS > 1.5 x cohort median) and flat (SD of 1-Mb bin medians < 0.08) arrays. The flat rule uses the
    plan's per-cohort reference unless that misclassifies an array whose status the feasibility run fixed (rule set
    in the script before the run; see the report's Deviations)."""
    for cohort in ("Leiden", "Munich"):
        ns = [n for n in M if A[n]["cohort"] == cohort]
        med = float(np.median([M[n]["dlrs"] for n in ns]))
        for n in ns:
            M[n]["noisy"] = M[n]["dlrs"] > NOISY_X * med
    per_cohort_ok = all((M[n]["profile_sd"] < FLAT_SD) == flat for n, flat in FEAS.items() if n in M)
    key = "profile_sd" if per_cohort_ok else "profile_sd_normals"
    for n in M:
        M[n]["flat"] = M[n][key] < FLAT_SD
    return {"flat_rule_reference": "per-cohort tumour median (as planned)" if per_cohort_ok else "the three normal controls (as in the feasibility calibration)",
            "per_cohort_reference_matches_feasibility": per_cohort_ok,
            "feasibility_arrays": {n: {"profile_sd_per_cohort_ref": M[n]["profile_sd"], "profile_sd_normals_ref": M[n]["profile_sd_normals"],
                                       "flat_in_feasibility": FEAS[n]} for n in FEAS if n in M}}


# ================================================================ statistics
def sigmoid(v):
    return 1 / (1 + np.exp(-v))


def ml_fit(X, y):
    """Newton-Raphson maximum likelihood; plan's trigger for the Firth fallback."""
    b = np.zeros(X.shape[1])
    conv = False
    with np.errstate(all="ignore"):
        for _ in range(100):
            p = sigmoid(X @ b)
            H = X.T @ (X * (p * (1 - p))[:, None])
            try:
                step = np.linalg.solve(H, X.T @ (y - p))
            except np.linalg.LinAlgError:
                break
            b = b + step
            if np.max(np.abs(step)) <= 1e-8:
                conv = True
                break
        p = sigmoid(X @ b)
        H = X.T @ (X * (p * (1 - p))[:, None])
        try:
            se = np.sqrt(np.diag(np.linalg.inv(H)))
        except np.linalg.LinAlgError:
            se = np.full(len(b), np.inf)
    ok = conv and np.all(np.isfinite(b)) and np.all(np.isfinite(se)) and np.max(np.abs(b)) <= 10 and np.max(se) <= 10
    return b, se, ok


def _pll(X, y, b):
    p = np.clip(sigmoid(X @ b), 1e-15, 1 - 1e-15)
    W = p * (1 - p)
    sign, logdet = np.linalg.slogdet(X.T @ (X * W[:, None]))
    return float(np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)) + 0.5 * logdet)


def firth_fit(X, y, fix=None):
    """Firth's penalised likelihood; `fix` = (index, value) holds one coefficient fixed (for profile intervals)."""
    k = X.shape[1]
    b = np.zeros(k)
    free = np.ones(k, bool)
    if fix is not None:
        b[fix[0]] = fix[1]
        free[fix[0]] = False
    conv = False
    for _ in range(300):
        p = sigmoid(X @ b)
        W = p * (1 - p)
        info = X.T @ (X * W[:, None])
        inv = np.linalg.inv(info)
        Xw = X * np.sqrt(W)[:, None]
        h = np.einsum("ij,jk,ik->i", Xw, inv, Xw)
        U = X.T @ (y - p + h * (0.5 - p))
        step = np.zeros(k)
        step[free] = np.linalg.solve(info[np.ix_(free, free)], U[free])
        mx = np.max(np.abs(step))
        if mx > 5:
            step *= 5 / mx
        old = _pll(X, y, b)
        t = 1.0
        while _pll(X, y, b + t * step) < old - 1e-12 and t > 1e-4:
            t /= 2
        b = b + t * step
        if np.max(np.abs(t * step)) <= 1e-8:
            conv = True
            break
    return b, conv, _pll(X, y, b)


def firth(X, y, j=1):
    b, conv, lmax = firth_fit(X, y)
    if not conv:
        return None
    crit = stats.chi2.ppf(0.95, 1)
    g = lambda v: 2 * (lmax - firth_fit(X, y, (j, v))[2]) - crit
    try:
        lo = brentq(g, b[j] - 50, b[j]) if g(b[j] - 50) > 0 else -np.inf
        hi = brentq(g, b[j], b[j] + 50) if g(b[j] + 50) > 0 else np.inf
    except ValueError:
        return None
    p = float(stats.chi2.sf(2 * (lmax - firth_fit(X, y, (j, 0.0))[2]), 1))
    return {"beta": float(b[j]), "lo_beta": float(lo), "hi_beta": float(hi), "p": p}


def fit(x, y, covars=()):
    """Odds ratio per unit of x (x is already a z-score), adjusted for the given covariates (e.g. the cohort
    indicator). Maximum likelihood with Wald 95% CI, or Firth with profile 95% CI under the plan's trigger."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), x] + [np.asarray(c, float) for c in covars])
    b, se, ok = ml_fit(X, y)
    r = {"n": int(len(y)), "poor": int(y.sum())}
    if ok:
        lo, hi = b[1] - Z95 * se[1], b[1] + Z95 * se[1]
        r.update({"method": "maximum likelihood", "beta": float(b[1]), "se": float(se[1]), "or": math.exp(b[1]),
                  "lo": math.exp(lo), "hi": math.exp(hi), "p": float(2 * stats.norm.sf(abs(b[1] / se[1])))})
        return r
    f = firth(X, y)
    if f is None:
        r.update({"method": "not estimable (maximum likelihood and Firth both failed)", "or": float("nan"), "lo": float("nan"),
                  "hi": float("nan"), "p": float("nan"), "beta": float("nan"), "se": float("nan")})
        return r
    r.update({"method": "Firth penalised likelihood, profile 95% CI", "beta": f["beta"],
              "se": (f["hi_beta"] - f["lo_beta"]) / (2 * Z95), "or": math.exp(f["beta"]),
              "lo": math.exp(f["lo_beta"]), "hi": math.exp(f["hi_beta"]), "p": f["p"]})
    return r


def zc(v, coh):
    """z-score within each cohort (ddof 1)."""
    v, out = np.asarray(v, float), np.empty(len(v))
    for c in np.unique(coh):
        k = coh == c
        out[k] = c15.z(v[k])
    return out


def blom_c(v, coh):
    v, out = np.asarray(v, float), np.empty(len(v))
    for c in np.unique(coh):
        k = coh == c
        r = stats.rankdata(v[k])
        out[k] = stats.norm.ppf((r - 0.375) / (k.sum() + 0.25))
    return zc(out, coh)


def mantel_haenszel(tables):
    """Mantel-Haenszel odds ratio with the Robins-Breslow-Greenland 95% CI. Table = (a, b, c, d) =
    (altered poor, altered good, unaltered poor, unaltered good)."""
    R = S = PR = PSQR = QS = 0.0
    for a, b, c, d in tables:
        n = a + b + c + d
        if n == 0:
            continue
        P, Q, r, s = (a + d) / n, (b + c) / n, a * d / n, b * c / n
        R, S, PR, PSQR, QS = R + r, S + s, PR + P * r, PSQR + P * s + Q * r, QS + Q * s
    if R == 0 or S == 0:
        return {"or": (float("inf") if S == 0 and R > 0 else 0.0 if R == 0 and S > 0 else float("nan")), "lo": float("nan"), "hi": float("nan")}
    lor = math.log(R / S)
    se = math.sqrt(PR / (2 * R * R) + PSQR / (2 * R * S) + QS / (2 * S * S))
    return {"or": R / S, "lo": math.exp(lor - Z95 * se), "hi": math.exp(lor + Z95 * se)}


def two_by_two(called, y):
    called = np.asarray(called, bool)
    t = (int((called & (y == 1)).sum()), int((called & (y == 0)).sum()), int((~called & (y == 1)).sum()), int((~called & (y == 0)).sum()))
    return {"altered_poor": t[0], "altered_good": t[1], "unaltered_poor": t[2], "unaltered_good": t[3],
            "fisher_p": float(stats.fisher_exact([[t[0], t[1]], [t[2], t[3]]])[1])}, t


def wilson(k, n):
    p = k / n
    c = (p + Z95 ** 2 / (2 * n)) / (1 + Z95 ** 2 / n)
    h = Z95 * math.sqrt(p * (1 - p) / n + Z95 ** 2 / (4 * n * n)) / (1 + Z95 ** 2 / n)
    return c - h, c + h


def spearman_ci(x, y):
    rho = float(stats.spearmanr(x, y)[0])
    n = len(x)
    se = math.sqrt((1 + rho ** 2 / 2) / (n - 3))
    zz = math.atanh(rho)
    return {"rho": rho, "lo": math.tanh(zz - Z95 * se), "hi": math.tanh(zz + Z95 * se), "n": n,
            "p": float(stats.spearmanr(x, y)[1])}


def band(rho):
    return "tracks copy number well" if rho >= 0.5 else "tracks it moderately" if rho >= 0.3 else "tracks it poorly"


def finite(o):
    if isinstance(o, dict):
        return {k: finite(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [finite(v) for v in o]
    if isinstance(o, (float, np.floating)) and not math.isfinite(o):
        return "nan" if math.isnan(o) else ("inf" if o > 0 else "-inf")
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.integer):
        return int(o)
    return o


# ================================================================ built-in checks and calibration (outcome-free)
def check_authors(M, D):
    """Check 1: our uncentred +/-100 kb window values against the median of the Leiden authors' GEO Log2Ratio in the
    same window, Spearman across the Leiden arrays."""
    pos = dict(zip(D.names, zip(D.chr.astype(int), D.pos)))
    vals = {}
    with gzip.open(os.path.join(RAW, "GSE33153_authors_log2ratio_windows.tsv.gz"), "rt") as fh:
        next(fh)
        for line in fh:
            g, mid, _w, v = line.rstrip("\n").split("\t")
            if mid in pos:
                try:
                    vals.setdefault(g, []).append((pos[mid], float(v)))
                except ValueError:
                    pass
    out = {}
    for gene in ("9p21 region", "MYC"):
        c, s, e = REGIONS[gene]
        ours, theirs, nmark = [], [], []
        for g in F.LEIDEN:
            if g not in M:
                continue
            w = [v for (cc, pp), v in vals[g] if cc == c and s - FLANK <= pp <= e + FLANK]
            ours.append(M[g][f"{gene} uncentred"])
            theirs.append(float(np.median(w)))
            nmark.append(len(w))
        rho, p = stats.spearmanr(ours, theirs)
        out[gene] = {"spearman": float(rho), "p": float(p), "arrays": len(ours), "authors_markers_per_array": [min(nmark), max(nmark)],
                     "pearson": float(np.corrcoef(ours, theirs)[0, 1]), "passed": bool(rho >= GATE_RHO)}
    return out


def check_sex(M, A):
    out = {}
    for sex in ("M", "F", "unknown"):
        v = [M[n]["x_median"] for n in F.LEIDEN if n in M and A[n]["sex"] == sex]
        out[f"Leiden {sex}"] = {"arrays": len(v), "median_of_X_medians": float(np.median(v)) if v else None,
                                "min": float(min(v)) if v else None, "max": float(max(v)) if v else None}
    v = [M[n]["x_median"] for n in F.MUNICH if n in M]
    out["Munich (no recorded sex)"] = {"arrays": len(v), "median_of_X_medians": float(np.median(v)), "min": float(min(v)), "max": float(max(v))}
    out["male_lower_than_female"] = bool(out["Leiden M"]["median_of_X_medians"] < out["Leiden F"]["median_of_X_medians"])
    male = [M[n]["x_median"] for n in F.LEIDEN if n in M and A[n]["sex"] == "M"]
    fem = [M[n]["x_median"] for n in F.LEIDEN if n in M and A[n]["sex"] == "F"]
    out["male_vs_female_mann_whitney_p"] = float(stats.mannwhitneyu(male, fem, alternative="two-sided")[1])
    out["female_arrays_above_every_male_array"] = int(sum(f > max(male) for f in fem))
    return out


def rna_scores(path, keep_fn, z_fn_keep):
    """Cycle 15's RNA measures in a GPL10295 series matrix: cycle 1's probe rule over the arrays in `keep_fn`,
    z-scores across the arrays in `z_fn_keep`. Returns {L-ID: {measure: value}} and the probes."""
    gsm, titles, ch = series_header(path)
    ids, chars, expr = c1.read_matrix(path)
    assert ids == gsm
    pmap = c1.probe_map("GPL10295", ["MYC", "CDKN2A", "MTAP"])
    sel = np.array([keep_fn(c) for c in ch])
    zsel = np.array([z_fn_keep(c) for c in ch])
    sub = {p: v[sel] for p, v in expr.items()}
    probes, vals = {}, {}
    for g in ("MYC", "CDKN2A", "MTAP"):
        probes[g], v = c1.gene_values(sub, pmap[g])
        full = np.full(len(gsm), np.nan)
        full[sel] = v
        vals[g] = full
    zs = {g: np.full(len(gsm), np.nan) for g in vals}
    for g in vals:
        zs[g][zsel] = c15.z(vals[g][zsel])
    loss = -np.mean(np.vstack([zs["CDKN2A"], zs["MTAP"]]), axis=0)
    out = {}
    for i, t in enumerate(titles):
        if zsel[i] and lid(t):
            out[lid(t)] = {"MYC RNA": vals["MYC"][i], "9p21 RNA loss score": loss[i], "CDKN2A RNA": vals["CDKN2A"][i], "MTAP RNA": vals["MTAP"][i]}
    return out, probes, int(zsel.sum()), int(sel.sum())


def calibration(M, A):
    cal = {}
    lmap = {A[n]["pid"]: n for n in F.LEIDEN if n in M}
    for name, path, keep, zkeep in (
            ("GSE33382", os.path.join(C1RAW, "GSE33382_series_matrix.txt.gz"),
             lambda c: c.get("type") == "biopsy", lambda c: c.get("type") == "biopsy"),
            ("GSE21257", os.path.join(C1RAW, "GSE21257_series_matrix.txt.gz"),
             lambda c: True, lambda c: c.get("huvos grade", "") in ("1", "2", "3", "4"))):
        rna, probes, nz, nsel = rna_scores(path, keep, zkeep)
        common = sorted(set(rna) & set(lmap))
        res = {"patients": len(common), "probes": probes, "arrays_z_scored_across": nz, "arrays_for_probe_choice": nsel}
        pairs = (("9p21 RNA loss score", lambda n: -M[n]["9p21 region"], "9p21 copy-number loss score"),
                 ("MYC RNA", lambda n: M[n]["MYC"], "MYC copy number"),
                 ("MTAP RNA", lambda n: M[n]["MTAP"], "MTAP copy number"),
                 ("CDKN2A RNA", lambda n: M[n]["CDKN2A"], "CDKN2A copy number"))
        for rk, cnf, lab in pairs:
            r = spearman_ci([rna[l][rk] for l in common], [cnf(lmap[l]) for l in common])
            r["band"] = band(r["rho"])
            res[f"{rk} vs {lab}"] = r
        deep = [l for l in common if M[lmap[l]]["9p21 region"] <= DEEP]
        if name == "GSE33382":
            allscores = np.array([v["9p21 RNA loss score"] for v in rna.values()])
            res["deep_deletion_tumours"] = {"count": len(deep), "rna_loss_score_percentile_among_84": sorted(
                round(float(stats.percentileofscore(allscores, rna[l]["9p21 RNA loss score"])), 0) for l in deep)}
        else:
            res["deep_deletion_tumours"] = {"count": len(deep)}
        cal[name] = res
    return cal


# ================================================================ figure
def forest(rows, path, title, subtitle, note):
    W, top, rh, left = 980, 70, 30, 430
    H = top + rh * len(rows) + 60
    lo_ax, hi_ax = 0.125, 8.0
    X = lambda v: left + (np.log(min(max(v, lo_ax), hi_ax)) - np.log(lo_ax)) / (np.log(hi_ax) - np.log(lo_ax)) * (W - left - 170)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="system-ui, sans-serif" font-size="13" role="img" '
         f'aria-label="{html.escape(title)}">', f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="26" font-weight="600" fill="#1d2430" font-size="12">{html.escape(title)}</text>',
         f'<text x="16" y="44" fill="#525b6b" font-size="12">{html.escape(subtitle)}</text>']
    for v in (0.125, 0.25, 0.5, 1, 2, 4, 8):
        s.append(f'<line x1="{X(v):.1f}" y1="{top - 6}" x2="{X(v):.1f}" y2="{H - 50}" stroke="{"#525b6b" if v == 1 else "#e2e5ea"}"/>')
        s.append(f'<text x="{X(v):.1f}" y="{H - 34}" text-anchor="middle" fill="#525b6b" font-size="12">{v:g}</text>')
    for i, (label, r, col) in enumerate(rows):
        y = top + rh * i + rh / 2
        s.append(f'<text x="16" y="{y + 4:.1f}" fill="#1d2430">{html.escape(label)}</text>')
        s.append(f'<line x1="{X(r["lo"]):.1f}" y1="{y:.1f}" x2="{X(r["hi"]):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2"/>')
        s.append(f'<circle cx="{X(r["or"]):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        s.append(f'<text x="{W - 10}" y="{y + 4:.1f}" text-anchor="end" fill="#525b6b" font-size="12">{r["or"]:.2f} ({r["lo"]:.2f}–{r["hi"]:.2f})</text>')
    s.append(f'<text x="16" y="{H - 12}" fill="#525b6b" font-size="11">{html.escape(note)}</text>')
    s.append("</svg>")
    open(path, "w").write("\n".join(s))


# ================================================================ main
def main(dest, keep_signal):
    os.makedirs(OUT, exist_ok=True)
    A = annotations()
    D, dl_failed = process(dest)
    M, failed, nwin = per_array(dest, D, A)
    failed = sorted(set(failed) | set(dl_failed))
    qc = qc_flags(M, A)
    S = {"preregistration": PLAN, "preregistration_commit": COMMIT, "markers": {"total": int(D.n), "snp": int(D.is_snp.sum()),
         "cn": int((~D.is_snp).sum()), "autosomal": int(D.auto.sum()), "X": int((D.chr == 23).sum()), "Y": int((D.chr == 24).sum())},
         "markers_in_windows": nwin, "failed_arrays": failed}
    rows = []

    def row(section, measure, variant, r=None, note="", extra=None):
        e = extra or {}
        rows.append([section, measure, variant, r["n"] if r else e.get("n", ""), r["poor"] if r else e.get("poor", ""),
                     f'{r["or"]:.3f}' if r else e.get("est", ""), f'{r["lo"]:.3f}' if r else e.get("lo", ""),
                     f'{r["hi"]:.3f}' if r else e.get("hi", ""), f'{r["p"]:.4f}' if r else e.get("p", ""),
                     r["method"] if r else e.get("method", ""), *(e.get("tab", ("", "", "", ""))), note])

    # --- QC
    for cohort, names in (("Leiden", F.LEIDEN), ("Munich", F.MUNICH)):
        ns = [n for n in names if n in M]
        d = [M[n]["dlrs"] for n in ns]
        S.setdefault("qc", {})[cohort] = {"arrays_processed": len(ns), "failed": [n for n in names if n in failed],
                                          "dlrs_min_median_max": [min(d), float(np.median(d)), max(d)],
                                          "noisy": int(sum(M[n]["noisy"] for n in ns)), "flat": int(sum(M[n]["flat"] for n in ns)),
                                          "profile_sd_min_median_max": [min(M[n]["profile_sd"] for n in ns), float(np.median([M[n]["profile_sd"] for n in ns])),
                                                                        max(M[n]["profile_sd"] for n in ns)],
                                          "flat_with_response": int(sum(M[n]["flat"] for n in ns if not np.isnan(A[n]["y"]))),
                                          "noisy_with_response": int(sum(M[n]["noisy"] for n in ns if not np.isnan(A[n]["y"])))}
    S["qc"]["flat_rule"] = qc
    for cohort in ("Leiden", "Munich"):
        q = S["qc"][cohort]
        row("quality", cohort, "arrays processed; noisy; flat (all arrays)", note=f'{q["arrays_processed"]} processed, {len(q["failed"])} failed, '
            f'{q["noisy"]} noisy, {q["flat"]} flat; DLRS median {q["dlrs_min_median_max"][1]:.3f}')

    # --- built-in checks (first)
    chk = check_authors(M, D)
    S["built_in_check_1_authors_values"] = chk
    S["gate_passed"] = chk["9p21 region"]["passed"]
    for g in ("9p21 region", "MYC"):
        row("built-in check 1", g, "Spearman: our uncentred window value vs authors' GEO Log2Ratio, Leiden arrays",
            extra={"n": chk[g]["arrays"], "est": f'{chk[g]["spearman"]:.3f}', "p": f'{chk[g]["p"]:.2g}'},
            note=("gate passed" if chk[g]["passed"] else "gate FAILED") if g == "9p21 region" else ("passed" if chk[g]["passed"] else "below 0.8: MYC possibly mis-measured"))
    S["built_in_check_2_sex"] = check_sex(M, A)
    for k, v in S["built_in_check_2_sex"].items():
        if isinstance(v, dict):
            row("built-in check 2", "X chromosome", f"median re-centred log2 ratio on X, {k}", extra={"n": v["arrays"],
                "est": f'{v["median_of_X_medians"]:.3f}' if v["median_of_X_medians"] is not None else ""},
                note=f'range {v["min"]:.3f} to {v["max"]:.3f}' if v["min"] is not None else "")

    # --- outcome-free calibration
    cal = calibration(M, A)
    S["calibration"] = cal
    for ds, res in cal.items():
        for k, v in res.items():
            if isinstance(v, dict) and "rho" in v:
                row("calibration (outcome-free)", k, f"Spearman, {ds} RNA vs this cycle's Leiden copy number",
                    extra={"n": v["n"], "est": f'{v["rho"]:.3f}', "lo": f'{v["lo"]:.3f}', "hi": f'{v["hi"]:.3f}', "p": f'{v["p"]:.2g}',
                           "method": "Fisher z, Bonett-Wright SE"}, note=v["band"])

    # --- outcome analyses
    resp = [n for n in F.LEIDEN + F.MUNICH if n in M and not np.isnan(A[n]["y"])]
    y = np.array([A[n]["y"] for n in resp])
    coh = np.array([A[n]["cohort"] for n in resp])
    munich = (coh == "Munich").astype(float)
    V = lambda key: np.array([M[n][key] for n in resp])
    loss9 = -V("9p21 region")
    S["data"] = {"patients_with_response": len(resp), "poor": int(y.sum()),
                 "by_cohort": {c: {"patients": int((coh == c).sum()), "poor": int(y[coh == c].sum())} for c in ("Leiden", "Munich")}}
    S["sd_log2_within_cohort"] = {c: {"9p21 loss": float(np.std(loss9[coh == c], ddof=1)), "MYC": float(np.std(V("MYC")[coh == c], ddof=1))}
                                  for c in ("Leiden", "Munich")}

    prim = fit(zc(loss9, coh), y, [munich])
    S["primary"] = prim
    # flat arrays left out (needed for the "Refuted" rule)
    nf = ~np.array([M[n]["flat"] for n in resp])
    noflat = fit(zc(loss9[nf], coh[nf]), y[nf], [munich[nf]]) if nf.sum() < len(resp) else dict(prim)
    raw_verdict = ("Supported" if prim["or"] > 1 and prim["lo"] > 1 else
                   "Refuted" if prim["hi"] < 1.5 and noflat["hi"] < 1.5 else "Inconclusive")
    if not math.isfinite(prim["or"]):
        raw_verdict = "Inconclusive"
    verdict = raw_verdict if S["gate_passed"] else "Inconclusive"
    S["verdict_H1"] = verdict
    S["verdict_before_gate"] = raw_verdict
    S["refuted_condition"] = {"primary_upper_below_1.5": bool(prim["hi"] < 1.5), "without_flat_upper_below_1.5": bool(noflat["hi"] < 1.5)}
    S["primary_per_halving"] = {k: {c: math.exp(math.log(prim[k]) / S["sd_log2_within_cohort"][c]["9p21 loss"]) for c in ("Leiden", "Munich")}
                                for k in ("or", "lo", "hi")}
    row("primary", "9p21 loss (region +/-100 kb)", "per within-cohort SD of loss, cohort term", r=prim, note=f"verdict: {verdict}")

    sec = S.setdefault("secondary", {})
    # 1 MYC
    sec["1_MYC"] = fit(zc(V("MYC"), coh), y, [munich])
    row("secondary 1", "MYC copy number", "per within-cohort SD, cohort term", r=sec["1_MYC"],
        note="" if chk["MYC"]["passed"] else "possibly mis-measured (check 1 below 0.8)")
    # 2 meta-analysis with cycle 22
    c22 = json.load(open(C22))["primary"]
    sec["2_meta_with_cycle22"] = {}
    for lab, mine, theirs in (("9p21 loss", prim, c22["H3"]), ("MYC", sec["1_MYC"], c22["H1"])):
        m = c15.pool([{"beta": mine["beta"], "se": mine["se"], "n": mine["n"], "poor": mine["poor"]},
                      {"beta": theirs["beta"], "se": theirs["se"], "n": theirs["n"], "poor": theirs["poor"]}])
        m["cycle22_input"] = {"beta": theirs["beta"], "se": theirs["se"]}
        sec["2_meta_with_cycle22"][lab] = m
        row("secondary 2", lab, "fixed-effect meta-analysis with cycle 22 (descriptive; unlike SD scales)", r={**m, "method": "inverse variance"},
            note=f'random effects {m["random"]["or"]:.3f} ({m["random"]["lo"]:.3f}-{m["random"]["hi"]:.3f}); I2 {m["I2"]:.2f}')
    # 3 without the GSE21257 patients
    g21 = {lid(t) for t in series_header(os.path.join(C1RAW, "GSE21257_series_matrix.txt.gz"))[1] if lid(t)}
    k3 = np.array([A[n]["pid"] not in g21 for n in resp])
    sec["3_without_GSE21257_patients"] = fit(zc(loss9[k3], coh[k3]), y[k3], [munich[k3]])
    sec["3_without_GSE21257_patients"]["left_out"] = int((~k3).sum())
    row("secondary 3", "9p21 loss", f"without the {int((~k3).sum())} Leiden patients also in GSE21257 (re-standardised)", r=sec["3_without_GSE21257_patients"])
    # 4 each cohort alone, then pooled
    per = []
    sec["4_each_cohort"] = {}
    for c in ("Leiden", "Munich"):
        k = coh == c
        r = fit(c15.z(loss9[k]), y[k])
        per.append(r)
        sec["4_each_cohort"][c] = r
        row("secondary 4", "9p21 loss", f"{c} alone, unadjusted, per SD", r=r, note=f'SD {S["sd_log2_within_cohort"][c]["9p21 loss"]:.3f} log2')
    sec["4_each_cohort"]["pooled_inverse_variance"] = c15.pool(per)
    bf = math.log(sec["4_each_cohort"]["pooled_inverse_variance"]["or"])
    q = sum((r["beta"] - bf) ** 2 / r["se"] ** 2 for r in per)
    sec["4_each_cohort"]["cochran_q"] = {"q": q, "df": 1, "p": float(stats.chi2.sf(q, 1))}   # descriptive, alongside the planned I2
    row("secondary 4", "9p21 loss", "two cohorts pooled by inverse variance (cycle 15's method)", r={**sec["4_each_cohort"]["pooled_inverse_variance"], "method": "inverse variance"},
        note=f'I2 {sec["4_each_cohort"]["pooled_inverse_variance"]["I2"]:.2f}')
    # 5 array quality
    sec["5_without_flat"] = noflat
    sec["5_without_flat"]["left_out"] = int((~nf).sum())
    row("secondary 5", "9p21 loss", f"without the {int((~nf).sum())} flat arrays (re-standardised)", r=noflat)
    # unplanned, descriptive only: flat arrays defined against the three normal controls (the feasibility calibration)
    nf2 = ~np.array([M[n]["profile_sd_normals"] < FLAT_SD for n in resp])
    sec["5_unplanned_without_flat_by_normal_reference"] = fit(zc(loss9[nf2], coh[nf2]), y[nf2], [munich[nf2]])
    sec["5_unplanned_without_flat_by_normal_reference"]["left_out"] = int((~nf2).sum())
    row("secondary 5 (unplanned)", "9p21 loss", f"without the {int((~nf2).sum())} arrays flat against the normal controls (re-standardised; descriptive)",
        r=sec["5_unplanned_without_flat_by_normal_reference"])
    nn = ~np.array([M[n]["noisy"] for n in resp])
    sec["5_without_noisy"] = fit(zc(loss9[nn], coh[nn]), y[nn], [munich[nn]]) if nn.sum() < len(resp) else dict(prim)
    sec["5_without_noisy"]["left_out"] = int((~nn).sum())
    row("secondary 5", "9p21 loss", f"without the {int((~nn).sum())} noisy arrays (re-standardised)", r=sec["5_without_noisy"])
    # 6 rank-based
    sec["6_rank_based"] = fit(blom_c(loss9, coh), y, [munich])
    row("secondary 6", "9p21 loss", "per SD of within-cohort rank-based normal scores (Blom)", r=sec["6_rank_based"])
    # 7 other windows and genes, focal
    for key, lab, val in (("7_region_no_flanks", "9p21 region without flanks", -V("9p21 region, no flanks")),
                          ("7_CDKN2A", "CDKN2A loss (+/-100 kb)", -V("CDKN2A")), ("7_MTAP", "MTAP loss (+/-100 kb)", -V("MTAP")),
                          ("7_focal", "focal CDKN2A loss (minimum of 25-marker running median)", V("focal_loss"))):
        sec[key] = fit(zc(val, coh), y, [munich])
        row("secondary 7", lab, "per within-cohort SD, cohort term", r=sec[key])
    # 8 adjusted for spread
    sec["8_adjusted_for_spread"] = fit(zc(loss9, coh), y, [munich, zc(V("spread_mad"), coh)])
    row("secondary 8", "9p21 loss", "adjusted for genome-wide spread (MAD, within-cohort z)", r=sec["8_adjusted_for_spread"])
    sec["8_spread_alone"] = fit(zc(V("spread_mad"), coh), y, [munich])
    row("secondary 8", "genome-wide spread (MAD)", "per within-cohort SD, cohort term, alone", r=sec["8_spread_alone"])
    # 9 binary calls
    sec["9_binary_calls"] = {}
    for lab, called in (("9p21 region relative loss (< -0.621)", V("9p21 region") < LOSS), ("9p21 region likely deep deletion (<= -1.0)", V("9p21 region") <= DEEP),
                        ("MYC amplification (>= 1.0)", V("MYC") >= AMP), ("MYC lenient gain (>= 0.585)", V("MYC") >= GAIN)):
        res, tabs = {}, []
        for c in ("Leiden", "Munich"):
            k = coh == c
            res[c], t = two_by_two(called[k], y[k])
            tabs.append(t)
            row("secondary 9", lab, f"{c}: 2x2, Fisher's exact p", extra={"n": int(k.sum()), "poor": int(y[k].sum()), "p": f'{res[c]["fisher_p"]:.4f}', "tab": t})
        res["mantel_haenszel"] = mantel_haenszel(tabs)
        sec["9_binary_calls"][lab] = res
        mh = res["mantel_haenszel"]
        row("secondary 9", lab, "Mantel-Haenszel odds ratio across cohorts (Robins-Breslow-Greenland 95% CI)",
            extra={"n": len(y), "poor": int(y.sum()), "est": f'{mh["or"]:.3f}', "lo": f'{mh["lo"]:.3f}', "hi": f'{mh["hi"]:.3f}',
                   "tab": tuple(sum(t[i] for t in tabs) for i in range(4))})
    # 10 frequencies at diagnosis, all processed arrays
    sec["10_frequencies"] = {}
    c22f = json.load(open(C22))["frequencies"]
    for lab, key, fn, c22k, tk in (("9p21 region relative loss", "9p21 region", lambda v: v < LOSS, "9p21 region relative loss (< -0.621)", None),
                                   ("9p21 region likely deep deletion", "9p21 region", lambda v: v <= DEEP, "9p21 region deep deletion (<= -1.0)", None),
                                   ("CDKN2A relative loss", "CDKN2A", lambda v: v < LOSS, "CDKN2A relative loss (< -0.621)", "CDKN2A relative loss"),
                                   ("CDKN2A likely deep deletion", "CDKN2A", lambda v: v <= DEEP, "CDKN2A deep deletion (<= -1.0)", "CDKN2A deep deletion"),
                                   ("MYC amplification", "MYC", lambda v: v >= AMP, "MYC amplification (>= 1.0)", "MYC amplification")):
        sec["10_frequencies"][lab] = {}
        for c, names in (("Leiden", F.LEIDEN), ("Munich", F.MUNICH)):
            v = np.array([M[n][key] for n in names if n in M])
            kk = int(fn(v).sum())
            lo, hi = wilson(kk, len(v))
            sec["10_frequencies"][lab][c] = {"k": kk, "n": len(v), "share": kk / len(v), "lo": lo, "hi": hi}
            row("secondary 10", lab, f"{c}: share of all processed arrays (Wilson 95% CI)", extra={"n": len(v), "est": f"{kk / len(v):.3f}", "lo": f"{lo:.3f}", "hi": f"{hi:.3f}"},
                note=f'cycle 22 {c22f[c22k]["share"]:.3f}' + (f"; TARGET-OS {TARGET_FREQ[tk]:.3f}" if tk else ""))
        sec["10_frequencies"][lab]["cycle22_share"] = c22f[c22k]["share"]
        sec["10_frequencies"][lab]["target_os_share"] = TARGET_FREQ.get(tk)
    # 11 flat status against response
    res, tabs = {}, []
    fl = ~nf
    for c in ("Leiden", "Munich"):
        k = coh == c
        res[c], t = two_by_two(fl[k], y[k])
        tabs.append(t)
        row("secondary 11", "flat array", f"{c}: 2x2 (flat poor, flat good, other poor, other good), Fisher's exact p",
            extra={"n": int(k.sum()), "poor": int(y[k].sum()), "p": f'{res[c]["fisher_p"]:.4f}', "tab": t})
    res["mantel_haenszel"] = mantel_haenszel(tabs)
    sec["11_flat_vs_response"] = res
    mh = res["mantel_haenszel"]
    row("secondary 11", "flat array", "Mantel-Haenszel odds ratio of poor response, flat vs other", extra={"n": len(y), "poor": int(y.sum()),
        "est": f'{mh["or"]:.3f}', "lo": f'{mh["lo"]:.3f}', "hi": f'{mh["hi"]:.3f}', "tab": tuple(sum(t[i] for t in tabs) for i in range(4))})
    # 12 noise floor
    sec["12_noise_floor"] = {}
    for c, names in (("Leiden", F.LEIDEN), ("Munich", F.MUNICH)):
        ns = [n for n in names if n in M]
        flat = [n for n in ns if M[n]["flat"]]
        other = [n for n in ns if not M[n]["flat"]]
        d = {}
        for key in ("9p21 region", "focal_loss"):
            d[key] = {"sd_flat": float(np.std([M[n][key] for n in flat], ddof=1)) if len(flat) > 1 else None,
                      "sd_other": float(np.std([M[n][key] for n in other], ddof=1)), "flat_arrays": len(flat), "other_arrays": len(other)}
            row("secondary 12", key, f"{c}: SD across flat arrays vs across the others (all processed arrays)",
                extra={"n": len(ns), "est": f'{d[key]["sd_flat"]:.3f}' if d[key]["sd_flat"] is not None else ""},
                note=f'estimate = SD across the {len(flat)} flat arrays; SD across the {len(other)} others {d[key]["sd_other"]:.3f}')
        sec["12_noise_floor"][c] = d

    # descriptive ranges (aggregate)
    S["descriptive_window_values"] = {c: {g: {"median": float(np.median([M[n][g] for n in names if n in M])),
                                              "min": float(min(M[n][g] for n in names if n in M)), "max": float(max(M[n][g] for n in names if n in M))}
                                          for g in ("9p21 region", "MYC", "CDKN2A", "MTAP", "CDK4")} for c, names in (("Leiden", F.LEIDEN), ("Munich", F.MUNICH))}
    S["P60"] = "right" if verdict == "Supported" else "wrong"
    S["P61"] = "right" if cal["GSE33382"]["9p21 RNA loss score vs 9p21 copy-number loss score"]["rho"] >= 0.5 else "wrong"

    json.dump(finite(S), open(os.path.join(OUT, "summary.json"), "w"), indent=1, default=float)
    with open(os.path.join(OUT, "results.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "measure", "variant", "patients_or_arrays", "poor_response", "estimate", "lo_95", "hi_95", "p", "method",
                    "altered_poor", "altered_good", "unaltered_poor", "unaltered_good", "note"])
        w.writerows(rows)

    c22r = {"or": math.exp(c22["H3"]["beta"]), "lo": c22["H3"]["lo95"], "hi": c22["H3"]["hi95"]}
    fr = [("H1: 9p21 loss, two cohorts (primary)", prim, "#1c5cab"),
          ("   Leiden alone", sec["4_each_cohort"]["Leiden"], "#9aa3b2"), ("   Munich alone", sec["4_each_cohort"]["Munich"], "#9aa3b2"),
          (f'   Without the {sec["3_without_GSE21257_patients"]["left_out"]} patients also in GSE21257', sec["3_without_GSE21257_patients"], "#9aa3b2"),
          (f'   Without the {sec["5_without_flat"]["left_out"]} flat arrays', noflat, "#9aa3b2"),
          ("   Rank-based normal scores", sec["6_rank_based"], "#9aa3b2"),
          ("   Focal CDKN2A loss", sec["7_focal"], "#9aa3b2"),
          ("MYC copy number (secondary)", sec["1_MYC"], "#1c5cab"),
          ("Cycle 22: 9p21 loss, 50 patients in Japan (comparison)", c22r, "#c47a1c"),
          ("9p21 loss, this cycle with cycle 22 (descriptive)", sec["2_meta_with_cycle22"]["9p21 loss"], "#c47a1c")]
    forest(fr, os.path.join(FIG, "engine23_9p21_response.svg"),
           title="Poor response to chemotherapy before surgery: odds ratio per within-cohort standard deviation of 9p21 copy-number loss (MYC row: of copy number)",
           subtitle=f"{len(resp)} pre-chemotherapy biopsies, {int(y.sum())} poor responders (GEO GSE33153, ArrayExpress E-MTAB-3034). 95% CI, log scale. Right of 1: poorer response.",
           note="Cycle 22's SD is across 50 tumours on another array type (0.63 log2 units), so the pooled row is descriptive. Axis clipped at 0.125 and 8.")

    for r in rows:
        print(r)
    print(json.dumps(finite({k: S[k] for k in ("data", "sd_log2_within_cohort", "gate_passed", "verdict_before_gate", "verdict_H1", "refuted_condition", "P60", "P61")}), indent=1))
    if not keep_signal:
        shutil.rmtree(dest, ignore_errors=True)
        print("signal files deleted:", dest)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["fetch"]:
        subprocess.run([sys.executable, os.path.join(HERE, "engine_cycle23_fetch.py"), "small"], check=True)
    else:
        dest = args[args.index("--dest") + 1] if "--dest" in args else "/dev/shm/c23"
        main(dest, "--keep-signal" in args)
