#!/usr/bin/env python3
"""Engine cycle 27: power of the pre-registered test, simulated from the real design (exposure and lineage only).

Outcome-free. The group sizes below are the plan's: the Project Score (2019) lines that map to one Cell Model Passports
model, have PTEN copy-number and mutation data, and are either PTEN-lost by the plan's rule (26, none of them among cycle 8's
18 PTEN-deleted lines) or PTEN-intact (262), by tissue. They were counted from Cell Model Passports annotation files only;
no dependency value was read. The outcome is simulated: a tissue effect, plus noise, plus an effect added to PTEN-lost lines.

  python3 power_sim.py [N_SIM]

Model and rules are the plan's: OLS of the scaled FERMT2 score on PTEN-lost plus tissue fixed effects.
  Supported:  (a) estimate <= -0.20 and the whole 95% interval below zero, and
              (c) with any one PTEN-lost line left out and the model refitted, the estimate stays <= -0.20 and the whole
                  80% interval stays below zero.
              Condition (b) (FERMT2 among the most negative 5% of all genes) cannot be simulated, so "Supported" rates
              here are upper limits.
  Smaller:    the whole 95% interval below zero, with the estimate above -0.20.
  Refuted:    the 95% interval includes or is above zero, and its lower end is above -0.20.
  Inconclusive: anything else, including (a) met but (c) not.
The noise SD (sigma) is unknown before the data are opened. Cycle 8's published standard error (0.0999 with 18 deleted lines
among 1,178) implies a lineage-adjusted SD of about 0.42 for FERMT2 in DepMap's scores; 0.30 and 0.60 bracket it.
"""
import sys

import numpy as np

NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
# tissue: (intact, lost); lost split as (deletion, truncating) is not needed except for the "deletion-only" scenario
DESIGN = {"Bone": (10, 0), "Breast": (18, 5), "Central Nervous System": (17, 8), "Endometrium": (3, 3),
          "Esophagus": (24, 0), "Haematopoietic and Lymphoid": (11, 1), "Head and Neck": (29, 0), "Kidney": (3, 0),
          "Large Intestine": (26, 2), "Lung": (40, 1), "Ovary": (24, 3), "Pancreas": (23, 0),
          "Peripheral Nervous System": (16, 0), "Prostate": (2, 1), "Skin": (3, 0), "Soft Tissue": (1, 0), "Stomach": (12, 2)}
# which lost lines are deletions (by tissue order of the lost lines below): A172 CNS, HCC1395 breast, HGC-27 stomach,
# OPM-2 haematopoietic, SK-PN-DW CNS, TMK-1 stomach
DELETED = {"Central Nervous System": 2, "Breast": 1, "Stomach": 2, "Haematopoietic and Lymphoid": 1}

tissues, lost, isdel = [], [], []
for k, (ni, nl) in DESIGN.items():
    nd = DELETED.get(k, 0)
    for _ in range(ni):
        tissues.append(k); lost.append(0); isdel.append(0)
    for j in range(nl):
        tissues.append(k); lost.append(1); isdel.append(1 if j < nd else 0)
tissues, lost, isdel = np.array(tissues), np.array(lost), np.array(isdel)
names = sorted(set(tissues))
D = np.column_stack([lost] + [(tissues == t).astype(float) for t in names])
N, P = D.shape
LOST_IDX = np.where(lost == 1)[0]
T975 = {}


def tq(q, df):
    from scipy import stats
    key = (q, df)
    if key not in T975:
        T975[key] = stats.t.ppf(q, df)
    return T975[key]


def fit(X, y):
    XtX_inv = np.linalg.pinv(X.T @ X)
    b = XtX_inv @ X.T @ y
    r = y - X @ b
    df = X.shape[0] - np.linalg.matrix_rank(X)
    s2 = r @ r / df
    return b[0], np.sqrt(s2 * XtX_inv[0, 0]), df


def verdict(y):
    est, se, df = fit(D, y)
    lo, hi = est - tq(0.975, df) * se, est + tq(0.975, df) * se
    if hi < 0 and est <= -0.20:
        ok = True
        for i in LOST_IDX:
            keep = np.ones(N, bool); keep[i] = False
            e2, s2, d2 = fit(D[keep], y[keep])
            if not (e2 <= -0.20 and e2 + tq(0.90, d2) * s2 < 0):
                ok = False
                break
        return "Supported" if ok else "Inconclusive"
    if hi < 0:
        return "Smaller"
    if lo > -0.20:
        return "Refuted"
    return "Inconclusive"


def run(effect_vec, sigma, tails, rng):
    out = {"Supported": 0, "Smaller": 0, "Refuted": 0, "Inconclusive": 0}
    for _ in range(NSIM):
        tis = {t: rng.normal(0, 0.3) for t in names}
        base = np.array([tis[t] for t in tissues])
        if tails == "normal":
            e = rng.normal(0, sigma, N)
        else:  # t with 4 df, scaled to the same SD
            e = rng.standard_t(4, N) * sigma / np.sqrt(2.0)
        out[verdict(base + effect_vec + e)] += 1
    return {k: v / NSIM for k, v in out.items()}


def main():
    rng = np.random.default_rng(27)
    print(f"design: {N} lines, {lost.sum()} PTEN-lost ({isdel.sum()} by deletion), {len(names)} tissues; {NSIM} runs per row")
    rows = [("no effect", 0.0 * lost),
            ("every lost line -0.10", -0.10 * lost),
            ("every lost line -0.20", -0.20 * lost),
            ("every lost line -0.30", -0.30 * lost),
            ("every lost line -0.40 (cycle 8's estimate)", -0.40 * lost),
            ("deletion lines only, -0.40 (6 lines)", -0.40 * isdel),
            ("deletion lines only, -0.80 (6 lines)", -0.80 * isdel)]
    for sigma in (0.30, 0.42, 0.60):
        for tails in ("normal", "t4"):
            if tails == "t4" and sigma != 0.42:
                continue
            print(f"\nsigma {sigma}, noise {tails}")
            print(f"{'truth':45s} Supported  Smaller  Refuted  Inconclusive")
            for label, eff in rows:
                r = run(eff, sigma, tails, rng)
                print(f"{label:45s} {r['Supported']:8.1%} {r['Smaller']:8.1%} {r['Refuted']:8.1%} {r['Inconclusive']:10.1%}")


if __name__ == "__main__":
    main()
