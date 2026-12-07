#!/usr/bin/env python3
"""Engine cycle 21: in 186 more pet dogs with osteosarcoma, do the project's leads go with faster relapse?

Pre-registered in research_notes/Engine/cycle-21-dog-replication/PREREGISTRATION.md (commit 81e6976).
A replication of engine cycle 13 (GSE180303, 59 dogs) in GEO GSE238110 (COTC021/022 trials, 186 dogs, RNA-seq),
with per-dog disease-free interval from Mannheimer et al. 2023 (Commun Biol), Supplementary Data 1, sheet "Figure S1",
and treatment received and tumour location from Garg et al. 2026 (Clin Cancer Res), Table S2.

  python3 tools/engine_cycle21_dog_replication.py fetch   # four open files into data/engine/cycle21/raw/ (sha256 checked)
  python3 tools/engine_cycle21_dog_replication.py         # analysis

Outputs: data/engine/cycle21/results.csv, data/engine/cycle21/summary.json, docs/figures/engine21_dogs.svg
(aggregate results only; no per-dog table is written).

Every hazard ratio and odds ratio is per one standard deviation across the 186 dogs (composite scores are the mean
of the genes' z-scores, rescaled to SD 1), except the alkaline-phosphatase check and the binary covariates
(elevated against normal; sirolimus against not; proximal humerus against not; IL1B detected against not).
"""
import csv
import gzip
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import zipfile

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survival_analysis as sa          # noqa: E402  (shared, tested Cox code, xlsx reader, Kaplan-Meier)
import engine_cycle13_dog_inflammation as c13   # noqa: E402  (cycle 13's verdict rule for H1-H3)

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "engine", "cycle21", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle21")
FIG = os.path.join(ROOT, "docs", "figures")
C13 = os.path.join(ROOT, "data", "engine", "cycle13", "summary.json")

# ------------------------------------------------------------------ fetch (from the planning fetch.py)
GEO = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE238nnn/GSE238110"
MANNHEIMER = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-023-05208-z/MediaObjects/"
              "42003_2023_5208_MOESM4_ESM.xlsx")
MANNHEIMER_FALLBACK = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10435536/supplementaryFiles"
GARG_BUNDLE = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13430567/supplementaryFiles"
COUNTS = "GSE238110_RawCountFile_combined.csv.gz"
MATRIX = "GSE238110_series_matrix.txt.gz"
MANN = "42003_2023_5208_MOESM4_ESM.xlsx"
GARG = "ccr-25-4593_table_s2_suppts2.xlsx"
DIRECT = {COUNTS: f"{GEO}/suppl/{COUNTS}", MATRIX: f"{GEO}/matrix/{MATRIX}"}
SHA256 = {  # recorded December 7, 2026, when the plan was written
    COUNTS: "9d3097adca8fac12eaeaeb5687bde5b33b48c3509145789329c906564b2e91b2",
    MATRIX: "b20d34942589649233fee333c45d0cdcb60c5fe0a39e23882fb1c53933a658ee",
    MANN: "724001b58090ce685ee8548d426437f07dc7c471d43d3e1cdbaf69a894128008",
    GARG: "0b3b70d202cce1641f64b79072457d345f5e81547faf764ea6f70b1feb655aaa",
}


def _curl(url, path):
    subprocess.run(["curl", "-sS", "-f", "-L", "--retry", "3", "-o", path, url], check=True)


def _member_from_bundle(url, member, dest):
    """Download a Europe PMC supplementary zip to a temp file and keep one named member only."""
    with tempfile.TemporaryDirectory() as tmp:
        z = os.path.join(tmp, "bundle.zip")
        _curl(url, z)
        with zipfile.ZipFile(z) as zf:
            data = zf.read(member)
    with open(dest, "wb") as f:
        f.write(data)


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch():
    os.makedirs(RAW, exist_ok=True)
    for name, url in DIRECT.items():
        _curl(url, os.path.join(RAW, name))
    try:
        _curl(MANNHEIMER, os.path.join(RAW, MANN))
        src = MANNHEIMER
    except subprocess.CalledProcessError:
        _member_from_bundle(MANNHEIMER_FALLBACK, MANN, os.path.join(RAW, MANN))
        src = MANNHEIMER_FALLBACK
    print("Mannheimer Supplementary Data 1 from", src)
    _member_from_bundle(GARG_BUNDLE, GARG, os.path.join(RAW, GARG))
    bad = 0
    for name in SHA256:
        p = os.path.join(RAW, name)
        s = _sha(p)
        bad += s != SHA256[name]
        print(f"{name}\t{os.path.getsize(p)} bytes\tsha256 {s}\t{'ok' if s == SHA256[name] else 'DIFFERS from recorded value'}")
    if bad:
        sys.exit(f"{bad} file(s) differ from the recorded checksum: check before analysing.")


# ------------------------------------------------------------------ data
GENES = ["IL6", "IL1B", "CXCL8", "IL1A", "DKK1", "PTK2", "CD163", "CD14", "CD68", "CD3E", "CD8A"]
SCORES = {"H1": ["IL6", "IL1B", "CXCL8"], "H4": ["CD163", "CD14", "CD68"], "H5": ["CD3E", "CD8A"]}
SINGLE = {"H2": "DKK1", "H3": "PTK2"}
LABEL = {"H1": "inflammation score (IL6, IL1B, CXCL8)", "H2": "DKK1", "H3": "PTK2 (FAK)",
         "H4": "macrophage score (CD163, CD14, CD68)", "H5": "T-cell score (CD3E, CD8A)"}
FASTER = ("H1", "H2", "H3")      # direction tested: more -> faster relapse (cycle 13's rule)
SLOWER = ("H4", "H5")            # direction tested: more -> slower relapse (cycle 14's rule)


def _col(header, name):
    return [str(h).strip() if h is not None else "" for h in header].index(name)


def outcomes():
    """{dog id: dict} from Mannheimer "Figure S1" plus Garg Table S2 covariates."""
    rows = sa.read_xlsx_sheet(os.path.join(RAW, MANN), "Figure S1")
    h = rows[0]
    ix = {k: _col(h, k) for k in ("DFI", "DFI.Censor", "Survival", "Surv.Censor", "Study", "ALP Status")}
    dogs = {}
    for r in rows[1:]:
        if r[0] is None:
            continue
        dogs[int(r[0])] = {"dfi": float(r[ix["DFI"]]), "dfi_e": int(r[ix["DFI.Censor"]]),
                           "os": float(r[ix["Survival"]]), "os_e": int(r[ix["Surv.Censor"]]),
                           "study": str(r[ix["Study"]]).strip(), "alp": str(r[ix["ALP Status"]]).strip().lower()}
    g = sa.read_xlsx_sheet(os.path.join(RAW, GARG), "Originial")
    gh = g[0]
    gi = {k: _col(gh, k) for k in ("Patient ID", "Coded ID", "Bulk mRNAseq", "Treatment", "PH vs NPH")}
    for r in g[1:]:
        r = r + [None] * (len(gh) - len(r))
        try:
            pid = int(r[gi["Patient ID"]])
        except (TypeError, ValueError):
            continue
        trial = str(r[gi["Coded ID"]]).strip()
        if pid in dogs and str(r[gi["Bulk mRNAseq"]]).strip() == "Yes" and trial in ("COTC021", "COTC022"):
            d = dogs[pid]
            if "treatment" in d:
                raise SystemExit(f"two Garg rows for dog {pid}")
            d["trial"] = trial
            d["treatment"] = " ".join(str(r[gi["Treatment"]]).split())
            d["ph"] = str(r[gi["PH vs NPH"]]).strip()
    miss = [k for k, d in dogs.items() if "treatment" not in d]
    if miss:
        raise SystemExit(f"no Garg row for dogs {miss}")
    return dogs


def expression(dog_ids):
    """log2(CPM+1) for the named genes, raw counts for zero checks, columns ordered as dog_ids."""
    with gzip.open(os.path.join(RAW, COUNTS), "rt", encoding="utf-8-sig") as f:
        rd = csv.reader(f)
        hdr = next(rd)
        names, mat = [], []
        for r in rd:
            names.append(r[0])
            mat.append(r[1:])
    cols = hdr[1:]
    where = {}
    for k, c in enumerate(cols):
        lc = c.lower()
        if lc.endswith("tumor") and "met" not in lc:
            dog = int(re.match(r"^\d+_(\d{4})", c).group(1))
            if dog in where:
                raise SystemExit(f"two tumour columns for dog {dog}")
            where[dog] = k
    missing = [d for d in dog_ids if d not in where]
    if missing:
        raise SystemExit(f"no tumour column for dogs {missing}")
    keep = [where[d] for d in dog_ids]
    M = np.array(mat, float)[:, keep]
    lib = M.sum(0)
    L = np.log2(M / lib * 1e6 + 1)
    sym = [re.sub(r"_\d+$", "", n) for n in names]
    out, counts, rows_used = {}, {}, {}
    for g in GENES:
        idx = [i for i, s in enumerate(sym) if s == g]
        if not idx:
            continue
        best = max(idx, key=lambda i: L[i].mean())
        out[g], counts[g], rows_used[g] = L[best], M[best], {"row": names[best], "rows_for_symbol": len(idx)}
    info = {"gene_rows": len(names), "tumour_columns_used": len(keep), "tumour_columns_in_file": len(where),
            "library_size_min": float(lib.min()), "library_size_median": float(np.median(lib)),
            "library_size_max": float(lib.max()), "rows": rows_used}
    return out, counts, info


# ------------------------------------------------------------------ statistics
def z(v):
    v = np.asarray(v, float)
    return (v - v.mean()) / v.std(ddof=1)


def inverse_normal(v):
    """Rank-based inverse-normal transform (Blom offsets, ties averaged)."""
    r = stats.rankdata(v)
    return stats.norm.ppf((r - 0.375) / (len(v) + 0.25))


def measures(expr, transform=None):
    """Per-SD measures across the 186 dogs: single genes as z-scores, composites rescaled to SD 1."""
    g = {k: z(transform(v) if transform else v) for k, v in expr.items()}
    m, raw_sd = {}, {}
    for h, genes in SCORES.items():
        s = np.mean([g[x] for x in genes], axis=0)
        raw_sd[h] = float(s.std(ddof=1))
        m[h] = z(s)
    for h, x in SINGLE.items():
        m[h] = g[x]
    return m, g, raw_sd


def cox(X, t, e):
    """Cox model on X exactly as given (no rescaling); returns the first term."""
    X = np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    r = sa.cox(X, t, e)
    return {"hr": float(r["hr"][0]), "lo": float(r["lo"][0]), "hi": float(r["hi"][0]), "p": float(r["p"][0]),
            "n": int(len(t)), "events": int(np.sum(e)), "converged": bool(r["converged"])}


def logistic(X, y):
    """Logistic regression by IRLS on X as given (intercept added); returns the first term's odds ratio."""
    X = np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    X = np.column_stack([np.ones(len(y)), X])
    y = np.asarray(y, float)
    b = np.zeros(X.shape[1])
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ b))
        H = X.T @ (X * (p * (1 - p))[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.max(np.abs(step)) < 1e-10:
            break
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return {"hr": float(np.exp(b[1])), "lo": float(np.exp(b[1] - 1.959964 * se[1])),
            "hi": float(np.exp(b[1] + 1.959964 * se[1])), "p": float(2 * stats.norm.sf(abs(b[1] / se[1]))),
            "n": int(len(y)), "events": int(y.sum())}


def verdict(h, r):
    if h in SLOWER:
        if r["hi"] < 1 and r["hr"] < 1:
            return "Supported"
        if r["lo"] > 0.77:
            return "Refuted"
        return "Inconclusive"
    return c13.verdict(r)       # Supported: whole CI above 1; Refuted: upper end below 1.3


def pool_fixed(rs):
    b = np.array([math.log(r["hr"]) for r in rs])
    se = np.array([(math.log(r["hi"]) - math.log(r["lo"])) / (2 * 1.959964) for r in rs])
    w = 1 / se ** 2
    est, s = float((w * b).sum() / w.sum()), float(math.sqrt(1 / w.sum()))
    q = float((w * (b - est) ** 2).sum())
    i2 = max(0.0, (q - (len(rs) - 1)) / q) if q > 0 else 0.0
    return {"hr": math.exp(est), "lo": math.exp(est - 1.959964 * s), "hi": math.exp(est + 1.959964 * s),
            "p": float(2 * stats.norm.sf(abs(est / s))), "cochran_q": q, "i2": i2,
            "q_p": float(stats.chi2.sf(q, len(rs) - 1))}


# ------------------------------------------------------------------ figure
def forest(rows, path):
    W, top, rh, left = 900, 74, 30, 400
    H = top + rh * len(rows) + 56
    lo_ax, hi_ax = 0.25, 4.0
    X = lambda v: left + (np.log(min(max(v, lo_ax), hi_ax)) - np.log(lo_ax)) / (np.log(hi_ax) - np.log(lo_ax)) * (W - left - 170)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="system-ui, sans-serif" font-size="13" role="img" '
         f'aria-label="Hazard ratios for faster relapse in 186 pet dogs with osteosarcoma, per standard deviation across the 186 dogs">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         '<text x="16" y="26" font-weight="600" fill="#1d2430">Faster relapse in 186 pet dogs (GSE238110): hazard ratio per standard deviation</text>',
         '<text x="16" y="44" fill="#525b6b" font-size="12">Disease-free interval, unadjusted Cox model; SD across the 186 dogs; 95% CI, log scale. Right of 1: faster relapse.</text>',
         '<text x="16" y="60" fill="#525b6b" font-size="12">The alkaline-phosphatase check is elevated against normal, not per SD. H4 and H5 were tested for left of 1.</text>']
    for v in (0.25, 0.5, 1, 2, 4):
        s.append(f'<line x1="{X(v):.1f}" y1="{top - 6}" x2="{X(v):.1f}" y2="{H - 46}" stroke="{"#525b6b" if v == 1 else "#e2e5ea"}"/>')
        s.append(f'<text x="{X(v):.1f}" y="{H - 30}" text-anchor="middle" fill="#525b6b" font-size="12">{v:g}</text>')
    for i, (label, r, col) in enumerate(rows):
        y = top + rh * i + rh / 2
        s.append(f'<text x="16" y="{y + 4:.1f}" fill="#1d2430">{label}</text>')
        s.append(f'<line x1="{X(r["lo"]):.1f}" y1="{y:.1f}" x2="{X(r["hi"]):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2"/>')
        s.append(f'<circle cx="{X(r["hr"]):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        s.append(f'<text x="{W - 10}" y="{y + 4:.1f}" text-anchor="end" fill="#525b6b" font-size="12">{r["hr"]:.2f} ({r["lo"]:.2f}–{r["hi"]:.2f})</text>')
    s.append("</svg>")
    with open(path, "w") as f:
        f.write("\n".join(s))


# ------------------------------------------------------------------ analysis
def main():
    os.makedirs(OUT, exist_ok=True)
    dogs = outcomes()
    ids = sorted(dogs)
    expr, counts, info = expression(ids)
    if any(g not in expr for g in GENES):
        raise SystemExit("gene missing: " + str([g for g in GENES if g not in expr]))
    D = lambda k, f=float: np.array([f(dogs[i][k]) for i in ids])
    t, e = D("dfi"), D("dfi_e", int)
    ot, oe = D("os"), D("os_e", int)
    alp = np.array([dogs[i]["alp"] == "elevated" for i in ids], float)
    siro = np.array([dogs[i]["treatment"] == "SOC + Sirolimus" for i in ids], float)
    ph = np.array([dogs[i]["ph"] == "PH" for i in ids], float)
    trial = np.array([dogs[i]["trial"] for i in ids])
    study = np.array([dogs[i]["study"] for i in ids])
    one = np.where((e == 1) & (t < 365), 1.0, np.where(t >= 365, 0.0, np.nan))
    keep1 = ~np.isnan(one)

    S = {"preregistration": "research_notes/Engine/cycle-21-dog-replication/PREREGISTRATION.md",
         "preregistration_commit": "81e6976", "dogs": len(ids), "dfi_events": int(e.sum()),
         "deaths": int(oe.sum()), "km_median_dfi_days": float(sa.km_median(t, e)),
         "km_median_os_days": float(sa.km_median(ot, oe)),
         "one_year": {"relapsed_before_365": int(np.nansum(one)), "dfi_365_or_more": int((one == 0).sum()),
                      "excluded_censored_before_365": int((~keep1).sum())},
         "alp_elevated": int(alp.sum()), "sirolimus_received_garg": int(siro.sum()), "proximal_humerus": int(ph.sum()),
         "trial_counts": {k: int((trial == k).sum()) for k in ("COTC021", "COTC022")},
         "trial_label_check": {f"{a}|{b}": int(((trial == a) & (study == b)).sum())
                               for a in ("COTC021", "COTC022") for b in ("Rapa", "SOC")},
         "treatment_values": sorted({dogs[i]["treatment"] for i in ids}),
         "expression": info,
         "zero_counts": {g: int((counts[g] == 0).sum()) for g in GENES}}
    n_ev = int(e.sum())
    S["power"] = {"schoenfeld_min_hr_per_sd_80pct": float(math.exp((stats.norm.ppf(0.975) + stats.norm.ppf(0.8)) / math.sqrt(n_ev))),
                  "expected_ci_if_null": [float(math.exp(-1.959964 / math.sqrt(n_ev))), float(math.exp(1.959964 / math.sqrt(n_ev)))]}

    m, g, raw_sd = measures(expr)
    S["composite_sd_before_rescaling"] = raw_sd
    rows, R = [], {}

    def rec(kind, name, outcome, r, scale, vd=""):
        R.setdefault(kind, {})[name] = dict(r, verdict=vd) if vd else dict(r)
        rows.append([kind, name, outcome, scale, r["n"], r["events"], f'{r["hr"]:.3f}', f'{r["lo"]:.3f}',
                     f'{r["hi"]:.3f}', f'{r["p"]:.4f}', vd])
        return r

    # built-in check, reported first
    chk = rec("check", "ALP elevated vs normal", "DFI", cox(alp, t, e), "elevated vs normal")
    S["check_alp_hr_above_1"] = chk["hr"] > 1
    S["check_alp_ci_above_1"] = chk["lo"] > 1

    # H1-H5: unadjusted Cox, DFI (verdicts)
    prim = {}
    for h in ("H1", "H2", "H3", "H4", "H5"):
        r = cox(m[h], t, e)
        prim[h] = rec(h, LABEL[h], "DFI", r, "per SD", verdict(h, r))
    S["verdicts"] = {h: verdict(h, r) for h, r in prim.items()}

    # 1. adjusted for treatment received (Garg), ALP status and proximal humerus
    adj = {}
    for h in prim:
        r = cox(np.column_stack([m[h], siro, alp, ph]), t, e)
        adj[h] = rec("adjusted (secondary)", f"{LABEL[h]}, adjusted for sirolimus, ALP and proximal humerus", "DFI",
                     r, "per SD", verdict(h, r))
    S["adjusted_verdicts"] = {h: R["adjusted (secondary)"][f"{LABEL[h]}, adjusted for sirolimus, ALP and proximal humerus"]["verdict"] for h in prim}
    S["adjusted_verdict_differs"] = {h: S["adjusted_verdicts"][h] != S["verdicts"][h] for h in prim}

    # 1b. UNPLANNED (added after the sirolimus check below came out far from 1; see the plan's Deviations):
    # the same adjustment with the trial (the assigned arm, known at baseline) in place of Garg's "treatment received"
    t021 = (trial == "COTC021").astype(float)
    S["adjusted_trial_verdicts"] = {}
    for h in prim:
        r = cox(np.column_stack([m[h], t021, alp, ph]), t, e)
        S["adjusted_trial_verdicts"][h] = verdict(h, r)
        rec("adjusted, trial in place of treatment received (unplanned)",
            f"{LABEL[h]}, adjusted for trial, ALP and proximal humerus", "DFI", r, "per SD", verdict(h, r))
    S["treatment_label_diagnostic"] = {}
    for tr, trt in (("COTC021", "SOC"), ("COTC021", "SOC + Sirolimus"), ("COTC022", "SOC")):
        k = np.array([dogs[i]["trial"] == tr and dogs[i]["treatment"] == trt for i in ids])
        S["treatment_label_diagnostic"][f"{tr} | {trt}"] = {"dogs": int(k.sum()), "events": int(e[k].sum()),
                                                           "km_median_dfi_days": float(sa.km_median(t[k], e[k]))}

    # 2. IL1B alone (research queue item 25), H1's rule; and detected vs not
    il1b = cox(g["IL1B"], t, e)
    rec("IL1B (secondary, queue item 25)", "IL1B alone", "DFI", il1b, "per SD", c13.verdict(il1b))
    det = (counts["IL1B"] > 0).astype(float)
    rec("IL1B (secondary, queue item 25)", "IL1B detected vs not detected", "DFI", cox(det, t, e), "detected vs not")
    S["il1b"] = {"verdict_by_h1_rule": c13.verdict(il1b), "detected": int(det.sum()), "not_detected": int((det == 0).sum())}

    # 3. each gene alone
    for x in ("IL6", "IL1B", "CXCL8", "IL1A", "CD163", "CD14", "CD68", "CD3E", "CD8A"):
        rec("single gene (secondary)", x, "DFI", cox(g[x], t, e), "per SD")

    # 4. overall survival
    for h in prim:
        rec("overall survival (secondary)", LABEL[h], "OS", cox(m[h], ot, oe), "per SD")
    rec("overall survival (secondary)", "ALP elevated vs normal", "OS", cox(alp, ot, oe), "elevated vs normal")

    # 5. one-year relapse, logistic, per SD across the 186 dogs
    for h in prim:
        rec("one-year relapse (secondary)", LABEL[h], "relapse before day 365", logistic(m[h][keep1], one[keep1]), "odds ratio per SD")
    rec("one-year relapse (secondary)", "ALP elevated vs normal", "relapse before day 365",
        logistic(alp[keep1], one[keep1]), "odds ratio, elevated vs normal")

    # 6. rank-based inverse-normal expression
    mr, _, _ = measures(expr, inverse_normal)
    S["rank_based_verdicts"] = {}
    for h in prim:
        r = cox(mr[h], t, e)
        S["rank_based_verdicts"][h] = verdict(h, r)
        rec("rank-based (secondary)", LABEL[h], "DFI", r, "per SD (inverse-normal ranks)", verdict(h, r))

    # 7. each trial alone (per SD across all 186 dogs)
    for tr in ("COTC021", "COTC022"):
        k = trial == tr
        for h in prim:
            rec(f"{tr} alone (secondary)", LABEL[h], "DFI", cox(m[h][k], t[k], e[k]), "per SD (186-dog scale)")
        rec(f"{tr} alone (secondary)", "ALP elevated vs normal", "DFI", cox(alp[k], t[k], e[k]), "elevated vs normal")

    # 8. pooled with cycle 13 (H1-H3), fixed effect, descriptive
    c13s = json.load(open(C13))["results"]
    c13name = {"H1": "inflammation score (IL6, IL1B, CXCL8)", "H2": "DKK1", "H3": "PTK2"}
    S["pooled_with_cycle13"] = {}
    for h in FASTER:
        a = c13s[c13name[h]]["cox"]
        p = pool_fixed([a, prim[h]])
        p.update(n=59 + len(ids), events=int(a["events"]) + n_ev)
        S["pooled_with_cycle13"][h] = dict(p, cycle13={k: a[k] for k in ("hr", "lo", "hi")})
        rec("pooled with cycle 13 (secondary, descriptive)", LABEL[h], "progression (c13) / DFI (c21)", p, "per SD (within each cohort)")
    a = c13s["IL1B"]["cox"]
    p = pool_fixed([a, il1b])
    p.update(n=59 + len(ids), events=int(a["events"]) + n_ev)
    S["pooled_with_cycle13"]["IL1B"] = dict(p, cycle13={k: a[k] for k in ("hr", "lo", "hi")})
    rec("pooled with cycle 13 (secondary, descriptive)", "IL1B alone", "progression (c13) / DFI (c21)", p, "per SD (within each cohort)")

    # 9. checks: sirolimus and proximal humerus
    rec("check (secondary)", "sirolimus received vs not (Garg)", "DFI", cox(siro, t, e), "received vs not")
    rec("check (secondary)", "COTC021 vs COTC022 (trial)", "DFI", cox((trial == "COTC021").astype(float), t, e), "COTC021 vs COTC022")
    rec("check (secondary)", "proximal humerus vs other", "DFI", cox(ph, t, e), "proximal humerus vs other")

    S["results"] = R
    S["P56"] = "right" if S["verdicts"]["H1"] == "Supported" else "wrong"
    S["P57"] = "right" if S["verdicts"]["H4"] == "Supported" else "wrong"
    S["all_converged"] = all(v.get("converged", True) for k in R.values() for v in k.values())
    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(S, f, indent=1, default=float)
    with open(os.path.join(OUT, "results.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kind", "measure", "outcome", "scale", "dogs", "events", "ratio", "lo", "hi", "p", "verdict"])
        w.writerows(rows)

    blue, grey, light = "#1c5cab", "#6a7384", "#9aa3b2"
    fr = [("Check: ALP elevated against normal", chk, grey)]
    fr += [(f"{h}: {LABEL[h]}", prim[h], blue) for h in prim]
    fr += [("   IL1B alone (secondary)", il1b, light),
           ("   Cycle 13, H1, 59 dogs (for comparison)", c13s[c13name["H1"]]["cox"], light),
           ("   H1 pooled with cycle 13 (descriptive)", S["pooled_with_cycle13"]["H1"], light)]
    forest(fr, os.path.join(FIG, "engine21_dogs.svg"))
    for r in rows:
        print(r)
    print("verdicts:", S["verdicts"], "| adjusted:", S["adjusted_verdicts"], "| rank:", S["rank_based_verdicts"])
    print("events", n_ev, "power", S["power"], "composite SD", raw_sd, "converged", S["all_converged"])


if __name__ == "__main__":
    fetch() if sys.argv[1:] == ["fetch"] else main()
