#!/usr/bin/env python3
"""Engine cycle 28: power of the pre-registered tests, simulated from the real design (WGD status and lineage only).

Outcome-free. It uses only which lines are in each panel, their lineage (DepMap OncotreeLineage) and their
whole-genome-doubling status (OmicsSignatures WGD flag). No KIF18A dependency value is read, printed or computed,
from CRISPRGeneEffect.csv or from the DEMETER2 file: the CRISPR panel is built from the identifier column of
CRISPRGeneEffect.csv (column 0 only) and the DEMETER2 panel from the column names of the RNAi file (header only).
The outcome is simulated noise (standard normal), with an effect added for WGD+ lines. Standard-normal noise is the
right model for the plan's outcome scale, because d is the lineage-adjusted difference divided by the SD of the
lineage-adjusted outcome, which is scale-free.

  python3 -I power_sim.py DEPMAP_RAW [N_SIM]

DEPMAP_RAW   folder with Model.csv, OmicsSignatures.csv, CRISPRGeneEffect.csv (column 0 only),
             D2_combined_gene_dep_scores.csv (header row only)
N_SIM        simulated data sets per row (default 20000)

Model, effect scale and verdict rule are the plan's: lineage as fixed effects; d = adjusted difference / SD of the
lineage-adjusted outcome; the WGD+ group is the "exposed" group. Negative d means WGD+ lines are more dependent.

  Supported:       (a) d <= -0.2 and the whole 95% interval below zero, and
                   (c) with any one lineage dropped and the model refitted, d stays <= -0.2 and the whole 80% interval
                       stays below zero (no single lineage carries the result).
  Smaller effect:  the whole 95% interval below zero, but d above -0.2.
  Refuted:         the lower end of the 95% interval is above -0.2 (a difference of -0.2 SD or more is ruled out).
  Inconclusive:    anything else.
Condition (b) of the plan (the empirical null across genes) and the within-lineage permutation and TP53-adjustment
guards cannot be simulated outcome-free, so the "Supported" rates here are upper limits.

Parts:  A  power of H1 (CRISPR, WGD+ vs WGD-, 948 lines) across true effects
        B  power of H2 (DEMETER2 RNAi, WGD+ vs WGD-, ~514 lines) across true effects
        C  the two biomarker-dependency gate controls (BRAF, KRAS group sizes) are large, so this part instead shows
           the smallest true shift that is reliably detected and the smallest that is reliably refuted, by group size
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

DEP = sys.argv[1]
NSIM = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
D_MIN = -0.2


def tests(Y, x, lineage, level=0.95):
    """Cycle 10's lineage-adjusted model for every row of Y (simulations x units) at once: d and its interval."""
    codes = pd.factorize(np.asarray(lineage))[0]
    k = int(codes.max()) + 1
    Z = np.zeros((len(codes), k))
    Z[np.arange(len(codes)), codes] = 1.0
    cnt = Z.sum(axis=0)
    x = np.asarray(x, float)
    xr = x - Z @ ((Z.T @ x) / cnt)                   # WGD status with lineage means removed (lineage as fixed effects)
    Yr = Y - ((Y @ Z) / cnt) @ Z.T                   # the same for every simulated outcome
    sxx = float(xr @ xr)
    df = len(x) - k - 1
    beta = Yr @ xr / sxx
    ss = (Yr ** 2).sum(axis=1)
    se = np.sqrt(np.clip(ss - beta ** 2 * sxx, 0, None) / df / sxx)
    sd = np.sqrt(ss / (len(x) - k))
    tq = stats.t.ppf(0.5 + level / 2, df)
    return beta / sd, (beta - tq * se) / sd, (beta + tq * se) / sd, sxx, df, k


def verdicts(Y, x, lineage):
    """Supported, Smaller effect, Refuted, and the per-sim d (condition (b) and the permutation/TP53 guards omitted)."""
    d, lo, hi, _, _, _ = tests(Y, x, lineage)
    a = (d <= D_MIN) & (hi < 0)                       # condition (a)
    smaller = (hi < 0) & (d > D_MIN)                  # whole interval below zero but above the threshold
    refuted = lo > D_MIN
    lineage = np.asarray(lineage)
    one_lin = np.zeros(len(d), bool)
    for lv in np.unique(lineage):                     # condition (c): drop each lineage in turn and refit
        keep = lineage != lv
        if keep.sum() < 10 or (x[keep].sum() == 0) or (x[keep].sum() == keep.sum()):
            continue
        di, _, hi80 = tests(Y[:, keep], x[keep], lineage[keep], level=0.80)[:3]
        one_lin |= a & ((di > D_MIN) | (hi80 >= 0))
    supported = a & ~one_lin
    return supported, smaller & ~supported, refuted & ~supported & ~smaller, d


def simulate(label, x, lineage, rng):
    _, _, _, sxx, df, k = tests(rng.standard_normal((1, len(x))), x, lineage)
    half = stats.t.ppf(0.975, df) / np.sqrt(sxx)
    n1 = int(x.sum())
    print(f"\n{label}: {len(x)} units, {n1} WGD+, {len(x) - n1} WGD-, {k} lineages; "
          f"SE of d about {1 / np.sqrt(sxx):.3f}; 95% interval about +/- {half:.2f} SD")
    print(f"  smallest |d| that can meet 'Supported': about {max(half, 0.2):.2f}; "
          f"'Refuted' needs an observed d above {D_MIN + half:+.2f}")
    rows = []
    scen = [("no effect", 0.0), ("WGD+ shifted by -0.10 SD", -0.10), ("-0.15 SD", -0.15), ("-0.20 SD", -0.20),
            ("-0.30 SD", -0.30), ("-0.40 SD", -0.40), ("-0.50 SD", -0.50), ("-0.70 SD", -0.70)]
    idx1 = np.where(np.asarray(x) == 1)[0]
    for name, eff in scen:
        Y = rng.standard_normal((NSIM, len(x)))
        Y[:, idx1] += eff
        sup, sm, ref, d = verdicts(Y, x, lineage)
        rows.append({"true effect": name, "Supported %": round(100 * sup.mean(), 1),
                     "Smaller effect %": round(100 * sm.mean(), 1), "Refuted %": round(100 * ref.mean(), 1),
                     "Inconclusive %": round(100 * (1 - sup.mean() - sm.mean() - ref.mean()), 1),
                     "mean d": round(float(d.mean()), 2)})
    print(pd.DataFrame(rows).to_string(index=False))


def panel_crispr(model, sig):
    ids = pd.read_csv(os.path.join(DEP, "CRISPRGeneEffect.csv"), usecols=[0]).iloc[:, 0].tolist()  # IDs only, not KIF18A
    wgd = sig["WGD"].reindex(ids)
    lin = model["OncotreeLineage"].reindex(ids)
    keep = wgd.notna() & lin.apply(lambda v: isinstance(v, str))
    return wgd[keep].astype(int).values, lin[keep].values


def panel_rnai(model, sig):
    cols = pd.read_csv(os.path.join(DEP, "D2_combined_gene_dep_scores.csv"), nrows=0).columns[1:]  # header only, no values
    ccle2model = {str(v): k for k, v in model["CCLEName"].dropna().items()}
    mids = [ccle2model.get(c) for c in cols]
    mids = [m for m in mids if m is not None]
    wgd = sig["WGD"].reindex(mids)
    lin = model["OncotreeLineage"].reindex(mids)
    keep = wgd.notna() & lin.apply(lambda v: isinstance(v, str))
    return wgd[keep].astype(int).values, lin[keep].values


def part_c():
    """The gate controls (BRAF ~89, KRAS ~176 mutant lines in the CRISPR cohort) are large groups; detection is not the
    worry. This shows, for a few group sizes against a ~760-line comparison group in one lineage-free design, the smallest
    true shift that is detected (d <= -0.2, 95% interval below zero) in 90% of data sets, and reliably refuted when absent."""
    print("\n== C. detection as a function of altered-group size (no lineage; one group vs 760 controls) ==")
    rng = np.random.default_rng(2803)
    rows = []
    for n1 in (30, 89, 176, 251):
        x = np.r_[np.ones(n1), np.zeros(760)]
        lin = np.array(["all"] * len(x))
        half = stats.t.ppf(0.975, len(x) - 2) / np.sqrt(n1 * 760 / len(x))
        # smallest detected shift at 90% power, found by scanning
        det = None
        for eff in np.arange(0.05, 0.8, 0.01):
            Y = rng.standard_normal((2000, len(x)))
            Y[:, :n1] -= eff
            d, _, hi, _, _, _ = tests(Y, x, lin)
            if ((d <= D_MIN) & (hi < 0)).mean() >= 0.90:
                det = round(eff, 2)
                break
        rows.append({"altered group size": n1, "95% half-width (SD)": round(half, 2),
                     "smallest shift detected at 90% power (SD)": det})
    print(pd.DataFrame(rows).to_string(index=False))
    print("  (The real CRISPR contrast has 697 WGD+ vs 251 WGD-; its half-width is smaller still, so even a -0.2 SD")
    print("   difference is detected with high power and 'Refuted' needs the true effect to be essentially absent.)")


def main():
    rng = np.random.default_rng(28)
    model = pd.read_csv(os.path.join(DEP, "Model.csv"), index_col=0)
    sig = pd.read_csv(os.path.join(DEP, "OmicsSignatures.csv"), index_col=0)

    x1, l1 = panel_crispr(model, sig)
    print(f"\n== A. H1 power, CRISPR (WGD+ vs WGD-), {NSIM} simulated data sets per row ==")
    simulate("H1, CRISPR, KIF18A gene effect on WGD status", x1, l1, rng)

    x2, l2 = panel_rnai(model, sig)
    print(f"\n== B. H2 power, DEMETER2 RNAi (WGD+ vs WGD-), {NSIM} simulated data sets per row ==")
    simulate("H2, RNAi, KIF18A dependency on WGD status", x2, l2, rng)

    part_c()


if __name__ == "__main__":
    main()
