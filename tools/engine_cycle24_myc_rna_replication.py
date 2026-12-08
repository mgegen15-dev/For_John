#!/usr/bin/env python3
"""Engine cycle 24: in new patients, do tumours with more MYC RNA respond worse to chemotherapy before surgery?
(Look 1 of the new-patients-only MYC replication pool: GEO GSE87437.)

Pre-registered in research_notes/Engine/cycle-24-myc-rna-replication/PREREGISTRATION.md (commit 8944af5),
with the second-model consultation in consultation.md beside it.

  python3 tools/engine_cycle24_myc_rna_replication.py fetch   # runs tools/engine_cycle24_fetch.py: GSE87437 series matrix,
                                                              # GPL570 annotation (and the GSE21257 files used only by the
                                                              # plan's overlap check) into data/engine/cycle24/raw/ (not in git)
  python3 tools/engine_cycle24_myc_rna_replication.py         # analysis (seconds)

Data: NCBI GEO GSE87437, 21 high-grade extremity osteosarcomas (Rizzoli Institute samples), biopsies at diagnosis,
Affymetrix HG-U133 Plus 2.0 (GPL570), MAS5.0 signal. Response: Huvos grade (1-2 = poor), as in cycle 15.

Method, as pre-registered: the three tumours found by the outcome-blind overlap check to be GSE21257's IOR-001, IOR-008
and IOR-015 (itcc0486, itcc0078, itcc0503; all in cycle 15) are excluded, leaving 18 new patients. Probe per gene by cycle 1's
rule (highest mean over all 21 arrays; cycle 15's `gpl570_map`, here reading data/engine/cycle24/raw/GPL570.annot.gz, which is
byte-identical to cycle 1's copy); log2 (cycle 1's `gene_values`); each measure z-scored across the patients analysed (ddof 1);
the 9p21 loss score re-standardised after averaging; unadjusted logistic model per SD with Wald 95% interval (cycle 15's
`logistic`), Firth fallback only on non-convergence or |log OR| > 10; cycle 15's verdict rule; replication pool by cycle 15's `pool`.

Outputs (aggregate only; no per-patient table): data/engine/cycle24/results.csv, data/engine/cycle24/summary.json,
docs/figures/engine24_myc_rna_replication.svg
"""
import csv
import html
import json
import math
import os
import subprocess
import sys

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine_cycle01_ramp1 as c1            # noqa: E402  (read_matrix, gene_values)
import engine_cycle15_chemo_response as c15  # noqa: E402  (gpl570_map, z, logistic, pool, verdict)

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "engine", "cycle24", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle24")
FIG = os.path.join(ROOT, "docs", "figures")
MATRIX = os.path.join(RAW, "GSE87437_series_matrix.txt.gz")
C15_RESULTS = os.path.join(ROOT, "data", "engine", "cycle15", "results.csv")
GENES = ["MYC", "CCNE1", "CDKN2A", "MTAP"]
PLAN_PROBES = {"MYC": "202431_s_at", "CCNE1": "213523_at", "CDKN2A": "209644_x_at", "MTAP": "231984_at"}
# Outcome-blind overlap check (plan, "Overlap with cohorts already used"): sample id -> GEO accession
EXCLUDE = {"itcc0486": "GSM2331347", "itcc0078": "GSM2331338", "itcc0503": "GSM2331353"}
DISCORDANT = "itcc0500"     # Huvos grade 2 but labelled GOOD (plan, "Outcome")
CYCLE15 = {"MYC RNA": (1.58, 1.05, 2.40), "CCNE1 RNA": (0.88, 0.59, 1.30), "9p21 loss score, per SD": (1.29, 0.85, 1.97)}
Z95 = 1.96


def fetch():
    subprocess.run([sys.executable, os.path.join(HERE, "engine_cycle24_fetch.py")], check=True)


# ---------------------------------------------------------------- data
def load():
    c15.RAW = RAW                     # cycle 15's gpl570_map reads <RAW>/GPL570.annot.gz; point it at this cycle's copy
    gsm, chars, expr = c1.read_matrix(MATRIX)
    pmap = c15.gpl570_map(GENES)
    probes, vals = {}, {}
    for g in GENES:
        probes[g], vals[g] = c1.gene_values(expr, pmap[g])   # chosen over all 21 arrays, before any exclusion
    sid = [c["sample id"] for c in chars]
    huvos = np.array([float(c["tumor necrosis after preoperative chemotherapy (huvos grade)"].split()[-1]) for c in chars])
    label = [c["response to preoperative chemotherapy"] for c in chars]
    for s, g in EXCLUDE.items():
        assert gsm[sid.index(s)] == g, (s, g)
    return {"gsm": gsm, "sid": np.array(sid), "huvos": huvos, "y_grade": (huvos <= 2).astype(float),
            "y_label": np.array([1.0 if v == "POOR" else 0.0 if v == "GOOD" else np.nan for v in label]),
            "vals": vals, "probes": probes, "candidates": pmap, "missing": int(sum(np.isnan(v).sum() for v in expr.values())),
            "n_probes_matrix": len(expr)}


def measures(vals, keep):
    """Per-SD measures across the patients in `keep` (z-scored within them, ddof 1). 9p21 score re-standardised."""
    m = {"MYC RNA": c15.z(vals["MYC"][keep]), "CCNE1 RNA": c15.z(vals["CCNE1"][keep])}
    m["9p21 loss score, per SD"] = c15.z(-np.mean(np.vstack([c15.z(vals["CDKN2A"][keep]), c15.z(vals["MTAP"][keep])]), axis=0))
    return m


def blom(v):
    r = stats.rankdata(v)               # average ranks for ties
    return stats.norm.ppf((r - 0.375) / (len(v) + 0.25))


# ---------------------------------------------------------------- models
def converged(x, y, beta_intercept, beta):
    """True if cycle 15's Newton fit reached the maximum: the score (gradient) is zero at the returned estimate."""
    X = np.column_stack([np.ones(len(x)), x])
    p = 1 / (1 + np.exp(-X @ np.array([beta_intercept, beta])))
    return bool(np.max(np.abs(X.T @ (y - p))) < 1e-6)


def intercept_for(x, y, beta):
    """Profile the intercept at the slope returned by cycle 15's `logistic` (needed only for the convergence check)."""
    a = 0.0
    for _ in range(200):
        p = 1 / (1 + np.exp(-(a + beta * x)))
        g, h = (y - p).sum(), (p * (1 - p)).sum()
        a += g / h
        if abs(g) < 1e-12:
            break
    return a


def fit(x, y):
    r = c15.logistic(np.asarray(x, float), np.asarray(y, float))
    r["converged"] = converged(np.asarray(x, float), np.asarray(y, float), intercept_for(np.asarray(x, float), np.asarray(y, float), r["beta"]), r["beta"])
    r["method"] = "maximum likelihood (cycle 15's logistic)"
    if not r["converged"] or abs(r["beta"]) > 10:
        f = firth(x, y)
        f["fallback_from_ml"] = True
        return f
    return r


def firth(x, y):
    """Firth's penalised logistic regression (intercept + one slope), Wald 95% interval from the information matrix."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    X = np.column_stack([np.ones(len(x)), x])
    b = np.zeros(2)
    for _ in range(200):
        p = 1 / (1 + np.exp(-X @ b))
        W = p * (1 - p)
        info = X.T @ (X * W[:, None])
        inv = np.linalg.inv(info)
        h = np.einsum("ij,jk,ik->i", X * np.sqrt(W)[:, None], inv, X * np.sqrt(W)[:, None])
        step = inv @ (X.T @ (y - p + h * (0.5 - p)))
        b += step
        if np.max(np.abs(step)) < 1e-10:
            break
    p = 1 / (1 + np.exp(-X @ b))
    info = X.T @ (X * (p * (1 - p))[:, None])
    se = float(np.sqrt(np.linalg.inv(info)[1, 1]))
    return {"beta": float(b[1]), "se": se, "or": math.exp(b[1]), "lo": math.exp(b[1] - Z95 * se), "hi": math.exp(b[1] + Z95 * se),
            "p": float(2 * stats.norm.sf(abs(b[1] / se))), "n": int(len(y)), "poor": int(y.sum()), "method": "Firth penalised likelihood"}


def cycle15_rows():
    rows = []
    for r in csv.reader(open(C15_RESULTS)):
        if r[0] == "cohort" and r[2] == "MYC RNA":
            o, lo, hi = float(r[5]), float(r[6]), float(r[7])
            rows.append({"cohort": r[1], "n": int(r[3]), "poor": int(r[4]), "beta": math.log(o), "se": (math.log(hi) - math.log(lo)) / 3.92,
                         "or": o, "lo": lo, "hi": hi})
    assert len(rows) == 3
    return rows


# ---------------------------------------------------------------- figure
def forest(rows, path, title, subtitle, note):
    W, top, rh, left = 900, 70, 30, 360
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


# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    D = load()
    sid, yg, yl, hv, vals = D["sid"], D["y_grade"], D["y_label"], D["huvos"], D["vals"]
    n_all = len(sid)
    new = ~np.isin(sid, list(EXCLUDE))
    no500 = new & (sid != DISCORDANT)
    assert n_all == 21 and new.sum() == 18 and yg[new].sum() == 10 and yl[new].sum() == 9 and no500.sum() == 17
    assert all(D["probes"][g] == PLAN_PROBES[g] for g in GENES), D["probes"]
    disc = [s for s, a, b in zip(sid, yg, yl) if a != b]
    assert disc == [DISCORDANT], disc

    S = {"preregistration": "research_notes/Engine/cycle-24-myc-rna-replication/PREREGISTRATION.md", "preregistration_commit": "8944af5",
         "data": {"arrays": n_all, "probes_in_matrix": D["n_probes_matrix"], "missing_values": D["missing"],
                  "excluded_as_cycle15_patients": EXCLUDE, "main_test_patients": int(new.sum()),
                  "main_poor_by_huvos": int(yg[new].sum()), "main_good_by_huvos": int((yg[new] == 0).sum()),
                  "main_poor_by_label": int(yl[new].sum()),
                  "main_huvos_grade_counts": {str(k): int((hv[new] == k).sum()) for k in (1, 2, 3, 4)},
                  "all21_poor_by_huvos": int(yg.sum()), "all21_poor_by_label": int(yl.sum()),
                  "grade_label_disagree_count": len(disc),
                  "probes_chosen": D["probes"], "candidate_probes": D["candidates"],
                  "sd_log2_signal_main18": {g: float(np.std(vals[g][new], ddof=1)) for g in GENES}},
         "primary": {}, "secondary": {}, "verdicts": {}}
    rows = []

    def row(section, measure, variant, r, note=""):
        rows.append([section, measure, variant, r["n"], r["poor"], f'{r["or"]:.3f}', f'{r["lo"]:.3f}', f'{r["hi"]:.3f}',
                     f'{r["p"]:.4f}' if r.get("p") is not None else "", r.get("method", ""), note])

    # primary: H1, 18 new patients, Huvos coding
    M = measures(vals, new)
    h1 = fit(M["MYC RNA"], yg[new])
    h1["verdict"] = c15.verdict(h1)
    S["primary"]["H1"] = {"measure": "MYC RNA", **h1}
    S["verdicts"]["H1"] = h1["verdict"]
    S["primary"]["H1_per_doubling_of_MYC_signal"] = {k: math.exp(math.log(h1[k]) / S["data"]["sd_log2_signal_main18"]["MYC"]) for k in ("or", "lo", "hi")}
    row("primary", "MYC RNA", "18 new patients, Huvos 1-2 = poor, per SD", h1, h1["verdict"])

    # replication pool, look 1 (one cohort)
    pl = c15.pool([h1])
    pl["verdict"] = c15.verdict(pl)
    pl["look"] = 1
    pl["cohorts"] = ["GSE87437 (18 new patients)"]
    S["replication_pool"] = {"name": "new-patients-only MYC RNA replication pool", "looks_so_far": 1,
                             "rule": "cycle 15's verdict rule applied to the fixed-effect pool (cycle 15's pool()) each time a cohort is added; every look reported",
                             "look_1": pl}
    row("replication pool", "MYC RNA", "look 1 of the new-patients-only pool (1 cohort: GSE87437)", pl, pl["verdict"])

    sec = S["secondary"]
    # 1. all 21, not independent
    M21 = measures(vals, np.ones(n_all, bool))
    sec["1_all21_not_independent"] = fit(M21["MYC RNA"], yg)
    row("secondary 1", "MYC RNA", "all 21 tumours, Huvos coding (not independent of cycle 15)", sec["1_all21_not_independent"])
    # 2. GOOD/POOR label
    sec["2_label_outcome"] = fit(M["MYC RNA"], yl[new])
    row("secondary 2", "MYC RNA", "18 new patients, GOOD/POOR label as outcome", sec["2_label_outcome"])
    # 3. without itcc0500 (re-standardised across 17)
    M17 = measures(vals, no500)
    sec["3_without_discordant_tumour"] = fit(M17["MYC RNA"], yg[no500])
    row("secondary 3", "MYC RNA", "17 patients, the tumour whose label and grade disagree left out", sec["3_without_discordant_tumour"])
    # 4. Spearman with ordered Huvos grade
    rho, p_rho = stats.spearmanr(M["MYC RNA"], hv[new])
    sec["4_spearman_with_huvos_grade"] = {"rho": float(rho), "p": float(p_rho), "n": int(new.sum()),
                                          "note": "negative = poorer response (lower grade) with more MYC"}
    rows.append(["secondary 4", "MYC RNA", "Spearman correlation with Huvos grade 1-4 (18)", int(new.sum()), int(yg[new].sum()),
                 f"{rho:.3f}", "", "", f"{p_rho:.4f}", "Spearman rho (not an odds ratio)", "negative = poorer response with more MYC"])
    # 5. Firth
    sec["5_firth"] = firth(M["MYC RNA"], yg[new])
    row("secondary 5", "MYC RNA", "18 new patients, Firth penalised logistic", sec["5_firth"])
    # 6. rank-based
    sec["6_rank_based"] = fit(c15.z(blom(vals["MYC"][new])), yg[new])
    row("secondary 6", "MYC RNA", "18 new patients, per SD of rank-based normal scores (Blom)", sec["6_rank_based"])
    # 7. CCNE1 and 9p21 loss score
    sec["7_other_measures"] = {}
    for k in ("CCNE1 RNA", "9p21 loss score, per SD"):
        r = fit(M[k], yg[new])
        sec["7_other_measures"][k] = {**r, "cycle15_pooled": CYCLE15[k]}
        row("secondary 7", k, "18 new patients, per SD (no verdict)", r, "cycle 15 pooled %.2f (%.2f-%.2f)" % CYCLE15[k])
    # 8. meta-analysis with cycle 15 (one secondary row only; not evidence of replication)
    c15rows = cycle15_rows()
    meta = c15.pool(c15rows + [h1])
    w = np.array([1 / e["se"] ** 2 for e in c15rows + [h1]])
    c15fixed = c15.pool(c15rows)
    b15, se15 = math.log(c15fixed["or"]), (math.log(c15fixed["hi"]) - math.log(c15fixed["lo"])) / 3.92
    q = (b15 - h1["beta"]) ** 2 / (se15 ** 2 + h1["se"] ** 2)
    meta.update({"cycle15_weight_share": float(w[:3].sum() / w.sum()), "cochran_q_cycle15_vs_this_cycle": float(q),
                 "cochran_q_df": 1, "cochran_q_p": float(stats.chi2.sf(q, 1)),
                 "inputs": "cycle 15's three cohort-level MYC RNA rows from data/engine/cycle15/results.csv, SE = (ln hi - ln lo)/3.92, plus this cycle's H1",
                 "caution": "Not evidence of replication: cycle 15 carries most of the weight. Must not appear in any summary or family-facing text."})
    sec["8_meta_with_cycle15"] = meta
    row("secondary 8", "MYC RNA", "fixed-effect meta-analysis, cycle 15's 3 cohorts + this cycle (NOT evidence of replication)", meta,
        f"cycle 15 weight {meta['cycle15_weight_share']:.2f}; Cochran's Q (this cycle vs cycle 15) {q:.2f}, df 1, p {meta['cochran_q_p']:.2f}")

    S["P62"] = "right" if S["verdicts"]["H1"] == "Supported" else "wrong"
    S["P63"] = "right" if h1["or"] > 1 else "wrong"

    json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=1, default=float)
    with open(os.path.join(OUT, "results.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["section", "measure", "variant", "patients", "poor_response", "odds_ratio_per_sd", "lo_95", "hi_95", "p", "method", "verdict_or_note"])
        wr.writerows(rows)

    ref = {"or": CYCLE15["MYC RNA"][0], "lo": CYCLE15["MYC RNA"][1], "hi": CYCLE15["MYC RNA"][2]}
    forest([("H1: MYC RNA, 18 new patients (verdict)", h1, "#1c5cab"),
            ("   all 21 (3 also in cycle 15; not independent)", sec["1_all21_not_independent"], "#9aa3b2"),
            ("   GOOD/POOR label as outcome", sec["2_label_outcome"], "#9aa3b2"),
            ("   discordant tumour left out (17)", sec["3_without_discordant_tumour"], "#9aa3b2"),
            ("   Firth penalised model", sec["5_firth"], "#9aa3b2"),
            ("   rank-based normal scores", sec["6_rank_based"], "#9aa3b2"),
            ("CCNE1 RNA (no verdict)", sec["7_other_measures"]["CCNE1 RNA"], "#9aa3b2"),
            ("9p21 loss score (no verdict)", sec["7_other_measures"]["9p21 loss score, per SD"], "#9aa3b2"),
            ("For comparison: cycle 15, MYC RNA, 109 patients", ref, "#525b6b")],
           os.path.join(FIG, "engine24_myc_rna_replication.svg"),
           "Poor response to chemotherapy before surgery: odds ratio per standard deviation of each gene's RNA (GEO GSE87437)",
           "95% CI, log scale. Right of 1: poorer response with more RNA. Verdict row: 18 patients not in cycle 15, 10 poor responders.",
           "Axis clipped at 0.125 and 8. Secondary rows are not used for the verdict.")
    for r in rows:
        print(r)
    print(json.dumps({k: S[k] for k in ("data", "verdicts", "P62", "P63")}, indent=1, default=float))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "fetch":
        fetch()
    else:
        main()
