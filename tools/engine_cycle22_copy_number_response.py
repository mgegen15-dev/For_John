#!/usr/bin/env python3
"""Engine cycle 22: in biopsies taken before chemotherapy, does MYC copy-number gain, measured directly,
go with a poor response to chemotherapy before surgery? (CCNE1 gain and 9p21 loss tested alongside.)

Pre-registered in research_notes/Engine/cycle-22-copy-number-response/PREREGISTRATION.md (commit 81e6976).

  python3 tools/engine_cycle22_copy_number_response.py fetch   # GSE154540 series matrix and GPL5477 platform table
                                                               # into data/engine/cycle22/raw/ (about 19 MB, not in git)
  python3 tools/engine_cycle22_copy_number_response.py         # analysis (seconds)

Data: NCBI GEO GSE154540, 50 pre-chemotherapy osteosarcoma biopsies (Chiba Cancer Center), Agilent 4x44K array CGH
(GPL5477), tumour (Cy3) against normal placenta (Cy5), normalised log2 ratios. Response from the sample titles.

Method, as pre-registered: re-centre each tumour on its autosomal median; gene value = median of probes whose midpoint
lies within the gene (GRCh37) +/-100 kb; each measure z-scored across the 50 tumours (ddof 1); unadjusted logistic
model for poor response (cycle 15's `logistic`); verdicts on Bonferroni 98.33% Wald intervals (z = 2.394).

Outputs (aggregate only; no per-patient table): data/engine/cycle22/results.csv, data/engine/cycle22/summary.json,
docs/figures/engine22_copy_number_response.svg
"""
import csv
import gzip
import hashlib
import html
import json
import math
import os
import subprocess
import sys

import numpy as np
from scipy import stats
from scipy.stats.contingency import odds_ratio as cond_odds_ratio

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine_cycle15_chemo_response as c15   # noqa: E402  (logistic model and z-score of cycle 15)

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "engine", "cycle22", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle22")
FIG = os.path.join(ROOT, "docs", "figures")
MATRIX = "GSE154540_series_matrix.txt.gz"
PLATFORM = "GPL5477_full.soft"
FILES = [
    (MATRIX, "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE154nnn/GSE154540/matrix/GSE154540_series_matrix.txt.gz",
     "99e650f8766102ae17a494183d28b78da4ad29e849f7c4878d62ce958c2ee01a"),
    (PLATFORM, "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL5477&targ=self&form=text&view=full",
     "c24ad7115e3154c79b3e59b773b8d262bd2a9be0c9e5d39a4330b79f753fab49"),
]

# GRCh37 coordinates, NCBI Gene annotation RS_2024_09 (pre-registration, "Measures")
REGIONS = {
    "MYC": ("chr8", 128747680, 128755197),
    "CCNE1": ("chr19", 30302898, 30315219),
    "9p21 region": ("chr9", 21802635, 21995323),
    "CDKN2A": ("chr9", 21967751, 21995323),
    "MTAP": ("chr9", 21802635, 21941114),
    "CDK4": ("chr12", 58141510, 58146093),
}
WINDOW, WINDOW_SENS = 100_000, 500_000
Z_BONF = stats.norm.ppf(1 - 0.05 / 3 / 2)        # 2.394, two-sided 98.33%
Z95 = stats.norm.ppf(0.975)
AMP, GAIN, LOSS, DEEP = 1.0, 0.585, -0.621, -1.0
DLRS_CUT = 0.30
TARGET_FREQ = {"MYC amplification (>= 1.0)": 0.321, "CCNE1 amplification (>= 1.0)": 0.185,
               "CDKN2A relative loss (< -0.621)": 0.481, "CDKN2A deep deletion (<= -1.0)": 0.136}
CYCLE15_MYC_RNA = {"or": 1.58, "lo95": 1.05, "hi95": 2.40}   # reports/Engine cycle 15 (pooled, 95% CI)


# ---------------------------------------------------------------- download
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch():
    os.makedirs(RAW, exist_ok=True)
    for name, url, expected in FILES:
        dest = os.path.join(RAW, name)
        subprocess.run(["curl", "-sS", "-f", "-L", "--retry", "3", "-o", dest, url], check=True)
        d = sha256(dest)
        print(f"{name}\t{os.path.getsize(dest)} bytes\tsha256 {d}\t{'matches recorded' if d == expected else 'DIFFERS from recorded ' + expected}")
        if d != expected and name == MATRIX:
            print("WARNING: the series matrix differs from the copy the plan was written against; record this under Deviations.", file=sys.stderr)


# ---------------------------------------------------------------- reading
def read_platform():
    pos, hdr, inside = {}, None, False
    for line in open(os.path.join(RAW, PLATFORM), errors="replace"):
        if line.startswith("!platform_table_begin"):
            inside = True
            continue
        if line.startswith("!platform_table_end"):
            break
        if not inside:
            continue
        f = line.rstrip("\n").split("\t")
        if hdr is None:
            hdr = f
            continue
        r = dict(zip(hdr, f))
        if r.get("CONTROL_TYPE") != "FALSE" or ":" not in r.get("CHROMOSOMAL_LOCATION", ""):
            continue
        c, se = r["CHROMOSOMAL_LOCATION"].split(":")
        s, e = map(int, se.split("-"))
        pos[r["ID"]] = (c, (s + e) // 2)
    return pos


def read_matrix():
    head, ids, vals, cols, inside = {}, [], [], None, False
    with gzip.open(os.path.join(RAW, MATRIX), "rt", errors="replace") as fh:
        for line in fh:
            if line.startswith("!series_matrix_table_begin"):
                inside = True
                continue
            if line.startswith("!series_matrix_table_end"):
                break
            if not inside:
                if line.startswith("!Sample_"):
                    k, *v = line.rstrip("\n").split("\t")
                    head.setdefault(k, [x.strip('"') for x in v])
                continue
            f = line.rstrip("\n").split("\t")
            if cols is None:
                cols = [x.strip('"') for x in f[1:]]
                continue
            ids.append(f[0].strip('"'))
            vals.append([float(x) if x not in ("", "null", "NA") else np.nan for x in f[1:]])
    return head, cols, ids, np.array(vals)


def outcome(head, cols):
    assert head["!Sample_geo_accession"] == cols
    titles, desc = head["!Sample_title"], head["!Sample_description"]
    resp = [t.rsplit("_", 1)[-1] for t in titles]
    agree = all(d.split("_")[1] == r for d, r in zip(desc, resp))
    pids = [t.split(":")[0] for t in titles]
    y = np.array([1.0 if r == "poor" else 0.0 if r == "good" else np.nan for r in resp])
    return y, agree, len(set(pids))


# ---------------------------------------------------------------- measures
def dlrs(X, chrom, bp, auto):
    order = np.lexsort((bp, chrom))
    out = []
    for j in range(X.shape[1]):
        d = []
        for c in np.unique(chrom[auto]):
            m = order[chrom[order] == c]
            v = X[m, j]
            d.extend(np.diff(v[~np.isnan(v)]))
        q75, q25 = np.percentile(d, [75, 25])
        out.append((q75 - q25) / 1.349 / math.sqrt(2))
    return np.array(out)


def region_values(Xc, chrom, bp, window):
    vals, nprobe = {}, {}
    for g, (c, s, e) in REGIONS.items():
        m = (chrom == c) & (bp >= s - window) & (bp <= e + window)
        nprobe[g] = int(m.sum())
        vals[g] = np.nanmedian(Xc[m], axis=0)
    return vals, nprobe


def directed(vals):
    """Measure in the hypothesised direction: copy number for gains, minus copy number (loss score) for 9p21 genes."""
    return {"MYC": vals["MYC"], "CCNE1": vals["CCNE1"], "9p21 loss": -vals["9p21 region"],
            "CDKN2A loss": -vals["CDKN2A"], "MTAP loss": -vals["MTAP"], "CDK4": vals["CDK4"]}


def inverse_normal(v):
    r = stats.rankdata(v)
    return stats.norm.ppf((r - 0.375) / (len(v) + 0.25))


# ---------------------------------------------------------------- models
def fit(x, y):
    """Unadjusted logistic model per SD (cycle 15's `logistic`), with 98.33% and 95% Wald intervals."""
    r = c15.logistic(c15.z(x), y)
    b, se = r["beta"], r["se"]
    return {"n": r["n"], "poor": r["poor"], "beta": b, "se": se, "or": math.exp(b),
            "lo98": math.exp(b - Z_BONF * se), "hi98": math.exp(b + Z_BONF * se),
            "lo95": math.exp(b - Z95 * se), "hi95": math.exp(b + Z95 * se), "p": r["p"]}


def fit_adjusted(x, cov, y):
    """Logistic model with one covariate (both z-scored); effect of x per SD with 98.33% and 95% Wald intervals."""
    X = np.column_stack([np.ones(len(y)), c15.z(x), c15.z(cov)])
    b = np.zeros(3)
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ b))
        H = X.T @ (X * (p * (1 - p))[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.max(np.abs(step)) < 1e-10:
            break
    se = float(np.sqrt(np.linalg.inv(H)[1, 1]))
    return {"n": int(len(y)), "poor": int(y.sum()), "beta": float(b[1]), "se": se, "or": math.exp(b[1]),
            "lo98": math.exp(b[1] - Z_BONF * se), "hi98": math.exp(b[1] + Z_BONF * se),
            "lo95": math.exp(b[1] - Z95 * se), "hi95": math.exp(b[1] + Z95 * se), "p": float(2 * stats.norm.sf(abs(b[1] / se)))}


def verdict(m):
    if m["or"] > 1 and m["lo98"] > 1:
        return "Supported"
    if m["hi98"] < 1.5:
        return "Refuted"
    return "Inconclusive"


def binary(called, y):
    tab = [[int((called & (y == 1)).sum()), int((called & (y == 0)).sum())],
           [int((~called & (y == 1)).sum()), int((~called & (y == 0)).sum())]]
    res = cond_odds_ratio(tab, kind="conditional")
    ci = res.confidence_interval(0.95)
    return {"altered_poor": tab[0][0], "altered_good": tab[0][1], "unaltered_poor": tab[1][0], "unaltered_good": tab[1][1],
            "fisher_p": float(stats.fisher_exact(tab)[1]), "cond_or": float(res.statistic), "cond_lo": float(ci.low), "cond_hi": float(ci.high)}


def wilson(k, n):
    zz = Z95
    p = k / n
    c = (p + zz * zz / (2 * n)) / (1 + zz * zz / n)
    h = zz * math.sqrt(p * (1 - p) / n + zz * zz / (4 * n * n)) / (1 + zz * zz / n)
    return c - h, c + h


def finite(o):
    """JSON has no infinity: an odds ratio from a table with a zero cell is written as the string "inf"."""
    if isinstance(o, dict):
        return {k: finite(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [finite(v) for v in o]
    if isinstance(o, (float, np.floating)) and not math.isfinite(o):
        return "inf" if o > 0 else "-inf"
    return o


# ---------------------------------------------------------------- figure
def forest(rows, path, title, subtitle):
    """Rows: (label, result, colour). Thick line = 95% CI, thin line = 98.33% CI (used for verdicts), dot = odds ratio; log scale."""
    W, top, rh, left = 900, 70, 30, 330
    H = top + rh * len(rows) + 60
    lo_ax, hi_ax = 0.125, 8.0
    X = lambda v: left + (np.log(min(max(v, lo_ax), hi_ax)) - np.log(lo_ax)) / (np.log(hi_ax) - np.log(lo_ax)) * (W - left - 190)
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
        s.append(f'<line x1="{X(r["lo95"]):.1f}" y1="{y:.1f}" x2="{X(r["hi95"]):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="4"/>')
        if "lo98" in r:
            s.append(f'<line x1="{X(r["lo98"]):.1f}" y1="{y:.1f}" x2="{X(r["hi98"]):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="1.5"/>')
        s.append(f'<circle cx="{X(r["or"]):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        txt = f'{r["or"]:.2f} ({r["lo98"]:.2f}–{r["hi98"]:.2f})' if "lo98" in r else f'{r["or"]:.2f} ({r["lo95"]:.2f}–{r["hi95"]:.2f}, 95%)'
        s.append(f'<text x="{W - 10}" y="{y + 4:.1f}" text-anchor="end" fill="#525b6b" font-size="12">{txt}</text>')
    s.append(f'<text x="16" y="{H - 12}" fill="#525b6b" font-size="11">Thick line: 95% CI. Thin line and numbers: 98.33% CI (Bonferroni for three tests; used for the verdicts). Axis clipped at 0.125 and 8.</text>')
    s.append("</svg>")
    open(path, "w").write("\n".join(s))


# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    pos = read_platform()
    head, cols, ids, Xraw = read_matrix()
    y, agree, n_ids = outcome(head, cols)
    chrom = np.array([pos.get(i, ("NA", 0))[0] for i in ids])
    bp = np.array([pos.get(i, ("NA", 0))[1] for i in ids])
    auto = np.isin(chrom, [f"chr{k}" for k in range(1, 23)])
    med = np.nanmedian(Xraw[auto], axis=0)
    Xc = Xraw - med
    noise = dlrs(Xraw, chrom, bp, auto)
    spread = np.median(np.abs(Xc[auto] - np.median(Xc[auto], axis=0)), axis=0)   # MAD of re-centred autosomal values

    vals, nprobe = region_values(Xc, chrom, bp, WINDOW)
    vals500, nprobe500 = region_values(Xc, chrom, bp, WINDOW_SENS)
    valsraw, _ = region_values(Xraw, chrom, bp, WINDOW)
    M, M500, Mraw = directed(vals), directed(vals500), directed(valsraw)

    S = {"preregistration": "research_notes/Engine/cycle-22-copy-number-response/PREREGISTRATION.md", "preregistration_commit": "81e6976",
         "data": {"probes": int(len(ids)), "samples": int(len(cols)), "distinct_patient_ids": n_ids, "missing_values": int(np.isnan(Xraw).sum()),
                  "probes_with_position": int(sum(i in pos for i in ids)), "autosomal_probes": int(auto.sum()),
                  "poor": int(y.sum()), "good": int((y == 0).sum()), "title_and_description_agree": agree,
                  "sample_median_before_recentring": [float(med.min()), float(np.median(med)), float(med.max())],
                  "dlrs_min_median_max": [float(noise.min()), float(np.median(noise)), float(noise.max())],
                  "arrays_dlrs_above_0.30": int((noise > DLRS_CUT).sum()),
                  "probes_in_window_100kb": nprobe, "probes_in_window_500kb": nprobe500,
                  "z_bonferroni": float(Z_BONF)},
         "sd_log2": {}, "primary": {}, "verdicts": {}}
    rows = []

    def row(section, measure, variant, r=None, b=None, note="", sd=""):
        rows.append([section, measure, variant,
                     r["n"] if r else (sum(b[k] for k in ("altered_poor", "altered_good", "unaltered_poor", "unaltered_good")) if b else ""),
                     r["poor"] if r else (b["altered_poor"] + b["unaltered_poor"] if b else ""),
                     f"{sd:.3f}" if sd != "" else "",
                     f'{r["or"]:.3f}' if r else f'{b["cond_or"]:.3f}',
                     f'{r["lo98"]:.3f}' if r else "", f'{r["hi98"]:.3f}' if r else "",
                     f'{r["lo95"]:.3f}' if r else f'{b["cond_lo"]:.3f}', f'{r["hi95"]:.3f}' if r else f'{b["cond_hi"]:.3f}',
                     f'{r["p"]:.4f}' if r else f'{b["fisher_p"]:.4f}',
                     *([b["altered_poor"], b["altered_good"], b["unaltered_poor"], b["unaltered_good"]] if b else ["", "", "", ""]), note])

    for k, v in M.items():
        S["sd_log2"][k] = float(np.std(v, ddof=1))

    # built-in check first: CDK4
    chk = {"lenient_gain_0.585": binary(vals["CDK4"] >= GAIN, y), "amplification_1.0": binary(vals["CDK4"] >= AMP, y),
           "continuous_per_SD": fit(M["CDK4"], y)}
    lg = chk["lenient_gain_0.585"]
    chk["passed"] = bool(lg["altered_poor"] / y.sum() > lg["altered_good"] / (y == 0).sum() and lg["fisher_p"] < 0.05)
    S["built_in_check_CDK4"] = chk
    row("built-in check", "CDK4", "lenient gain >= 0.585 (Fisher; conditional OR, exact 95% CI)", b=chk["lenient_gain_0.585"],
        note="passed" if chk["passed"] else "not passed")
    row("built-in check", "CDK4", "amplification >= 1.0 (Fisher; conditional OR, exact 95% CI)", b=chk["amplification_1.0"])
    row("built-in check", "CDK4", "per SD, +/-100 kb", r=chk["continuous_per_SD"], sd=S["sd_log2"]["CDK4"])

    # primary
    for h, k in (("H1", "MYC"), ("H2", "CCNE1"), ("H3", "9p21 loss")):
        r = fit(M[k], y)
        r["verdict"] = verdict(r)
        S["primary"][h] = {"measure": k, **r}
        S["verdicts"][h] = r["verdict"]
        row("primary", k, "per SD, +/-100 kb", r=r, note=r["verdict"], sd=S["sd_log2"][k])
    S["primary_per_log2_unit"] = {h: {k2: math.exp(math.log(P_[k2]) / S["sd_log2"][P_["measure"]]) for k2 in ("or", "lo98", "hi98", "lo95", "hi95")}
                                  for h, P_ in S["primary"].items()}   # per doubling (gains) or per halving (9p21 loss)
    S["cycle15_MYC_RNA_1.58_inside_MYC_95CI"] = bool(S["primary"]["H1"]["lo95"] <= 1.58 <= S["primary"]["H1"]["hi95"])

    # secondary analyses
    sec = S.setdefault("secondary", {})
    calls = [("MYC", vals["MYC"] >= AMP, "amplification >= 1.0"), ("MYC", vals["MYC"] >= GAIN, "lenient gain >= 0.585"),
             ("CCNE1", vals["CCNE1"] >= AMP, "amplification >= 1.0"), ("CCNE1", vals["CCNE1"] >= GAIN, "lenient gain >= 0.585"),
             ("9p21 region", vals["9p21 region"] < LOSS, "relative loss < -0.621"), ("9p21 region", vals["9p21 region"] <= DEEP, "likely deep deletion <= -1.0"),
             ("CDKN2A", vals["CDKN2A"] < LOSS, "relative loss < -0.621"), ("CDKN2A", vals["CDKN2A"] <= DEEP, "likely deep deletion <= -1.0"),
             ("MTAP", vals["MTAP"] < LOSS, "relative loss < -0.621"), ("MTAP", vals["MTAP"] <= DEEP, "likely deep deletion <= -1.0")]
    sec["binary_calls"] = {}
    for g, called, lab in calls:
        b = binary(called, y)
        sec["binary_calls"][f"{g}: {lab}"] = b
        row("secondary: binary call", g, lab + " (Fisher; conditional OR, exact 95% CI)", b=b)
    keep = noise <= DLRS_CUT
    spread_ok = spread
    for name, MM, sub, label in (("window_500kb", M500, None, "per SD, +/-500 kb"),
                                 ("noisy_arrays_left_out", M, keep, f"per SD, {int(keep.sum())} arrays with DLRS <= 0.30 (re-standardised)"),
                                 ("rank_based", {k: inverse_normal(v) for k, v in M.items()}, None, "per SD of rank-based normal scores"),
                                 ("not_recentred", Mraw, None, "per SD, GEO values as given (no re-centring)")):
        sec[name] = {}
        for k in ("MYC", "CCNE1", "9p21 loss", "CDKN2A loss", "MTAP loss"):
            x, yy = (MM[k], y) if sub is None else (MM[k][sub], y[sub])
            r = fit(x, yy)
            sec[name][k] = r
            row("secondary", k, label, r=r)
    sec["adjusted_for_genome_wide_spread"] = {}
    for k in ("MYC", "CCNE1", "9p21 loss", "CDKN2A loss", "MTAP loss"):
        r = fit_adjusted(M[k], spread_ok, y)
        sec["adjusted_for_genome_wide_spread"][k] = r
        row("secondary", k, "per SD, adjusted for genome-wide spread (MAD, per SD)", r=r)
    sec["genome_wide_spread_alone"] = fit(spread_ok, y)
    row("secondary", "genome-wide spread (MAD of re-centred autosomal log2 ratios)", "per SD, alone", r=sec["genome_wide_spread_alone"])
    for k in ("CDKN2A loss", "MTAP loss"):
        r = fit(M[k], y)
        sec[f"{k} per SD"] = r
        row("secondary", k, "per SD, +/-100 kb", r=r, sd=S["sd_log2"][k])
    sec["probes_identical_MTAP_and_9p21_region"] = bool(np.allclose(vals["MTAP"], vals["9p21 region"]))

    # frequencies at diagnosis against TARGET-OS
    freq = {}
    for lab, called in (("MYC amplification (>= 1.0)", vals["MYC"] >= AMP), ("MYC lenient gain (>= 0.585)", vals["MYC"] >= GAIN),
                        ("CCNE1 amplification (>= 1.0)", vals["CCNE1"] >= AMP), ("CCNE1 lenient gain (>= 0.585)", vals["CCNE1"] >= GAIN),
                        ("CDKN2A relative loss (< -0.621)", vals["CDKN2A"] < LOSS), ("CDKN2A deep deletion (<= -1.0)", vals["CDKN2A"] <= DEEP),
                        ("9p21 region relative loss (< -0.621)", vals["9p21 region"] < LOSS), ("9p21 region deep deletion (<= -1.0)", vals["9p21 region"] <= DEEP),
                        ("CDK4 lenient gain (>= 0.585)", vals["CDK4"] >= GAIN), ("CDK4 amplification (>= 1.0)", vals["CDK4"] >= AMP)):
        k = int(called.sum())
        lo, hi = wilson(k, len(called))
        freq[lab] = {"k": k, "n": int(len(called)), "share": k / len(called), "lo": lo, "hi": hi, "target_os": TARGET_FREQ.get(lab)}
        rows.append(["frequency at diagnosis", lab, "share of 50 tumours (Wilson 95% CI)", len(called), "", "", f"{k / len(called):.3f}", "", "",
                     f"{lo:.3f}", f"{hi:.3f}", "", "", "", "", "", f"TARGET-OS {TARGET_FREQ[lab]:.3f}" if lab in TARGET_FREQ else ""])
    S["frequencies"] = freq
    S["descriptive_ranges_log2"] = {k: {"median": float(np.median(v)), "min": float(v.min()), "max": float(v.max())} for k, v in vals.items()}

    S["P58"] = "right" if S["verdicts"]["H1"] == "Supported" else "wrong"
    S["P59"] = "right" if S["primary"]["H1"]["or"] > 1 else "wrong"

    json.dump(finite(S), open(os.path.join(OUT, "summary.json"), "w"), indent=1, default=float)
    with open(os.path.join(OUT, "results.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "measure", "variant", "patients", "poor_response", "sd_log2_ratio", "odds_ratio_or_share",
                    "lo_98_33", "hi_98_33", "lo_95", "hi_95", "p", "altered_poor", "altered_good", "unaltered_poor", "unaltered_good", "verdict_or_note"])
        w.writerows(rows)

    P = S["primary"]
    fr = [(f"H1: MYC copy number", P["H1"], "#1c5cab"), (f"H2: CCNE1 copy number", P["H2"], "#1c5cab"),
          (f"H3: 9p21 loss (MTAP to CDKN2A)", P["H3"], "#1c5cab"),
          ("   CDKN2A loss alone", sec["CDKN2A loss per SD"], "#9aa3b2"),
          ("   Check: CDK4 copy number", chk["continuous_per_SD"], "#9aa3b2"),
          ("   Cycle 15: MYC RNA, 3 cohorts (for comparison)", CYCLE15_MYC_RNA, "#c47a1c")]
    forest(fr, os.path.join(FIG, "engine22_copy_number_response.svg"),
           title="Poor response to chemotherapy before surgery: odds ratio per standard deviation of each copy-number measure (loss measures: per SD of loss)",
           subtitle="50 pre-chemotherapy biopsies, 21 poor responders (GEO GSE154540), array CGH, re-centred log2 ratio. Log scale. Right of 1: poorer response.")

    for r in rows:
        print(r)
    print(json.dumps({k: S[k] for k in ("data", "sd_log2", "verdicts", "P58", "P59", "cycle15_MYC_RNA_1.58_inside_MYC_95CI")}, indent=1, default=float))
    print("built-in check passed:", chk["passed"])


if __name__ == "__main__":
    fetch() if sys.argv[1:] == ["fetch"] else main()
