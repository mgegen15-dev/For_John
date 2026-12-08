#!/usr/bin/env python3
"""Engine cycle 26: power of the pre-registered tests, simulated from the real design (exposure and lineage only).

Outcome-free: it uses which lines are in each panel, their lineage and their exposure status. No drug-response or dependency
value is used: the RNAi file is opened only to see which lines have a PDGFRA score, and only the identifier columns of the
drug file are read. The outcome is simulated noise (standard normal), with an effect added for exposed lines. Standard normal
noise is the right model for the plan's outcome scale: every drug outcome is a rank-based normal score.

  python3 -I power_sim.py DEPMAP_RAW PRISM_RAW [N_SIM] [NEW_DOWNLOADS]

DEPMAP_RAW     folder with Model.csv, OmicsCNGene.csv, OmicsExpressionProteinCodingGenesTPMLogp1.csv,
               OmicsSomaticMutationsMatrixHotspot.csv, OmicsSomaticMutationsMatrixDamaging.csv, D2_combined_gene_dep_scores.csv
PRISM_RAW      folder with secondary-dose-response.csv (only depmap_id, screen_id, name, passed_str_profiling are read)
N_SIM          simulated data sets per row (default 20000)
NEW_DOWNLOADS  optional: folder with OmicsFusionFiltered.csv and OmicsSomaticMutations.csv (cycle 26's new files). With it,
               the known-lesion lines are removed as in the plan and the BRAF gate control (G3) is included in part C.

Model, effect scale and verdict rule are the plan's: lineage as fixed effects, d = adjusted difference divided by the SD of
the lineage-adjusted outcome.
  Supported: (a) d <= -0.2 and the whole 95% interval below zero, and (c) with any one exposed unit left out and the model
             refitted, d <= -0.2 and the whole 80% interval below zero.
  Refuted:   the whole 95% interval above -0.2.
Condition (b) of the plan (the empirical null) cannot be simulated and is left out, so the "Supported" rates here are upper
limits. Lines from the same patient (Model.csv PatientID) with the same exposure status count as one unit, as in the plan.

Parts:  A  power of H1 and H2 (the table in the plan)
        B  what a shift of the composite means per drug (a formula, no simulation)
        C  a positive control cut down to nine exposed units: how its detection rate depends on its true size
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

DEP, PRISM = sys.argv[1], sys.argv[2]
NSIM = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
NEW = sys.argv[4] if len(sys.argv) > 4 else None
CN_AMP, RNA_ON, D_MIN = 2.0, 1.0, -0.2
MG63, EOL1 = "ACH-000359", "ACH-000198"
SET_S = {"imatinib": "HTS002", "crenolanib": "HTS002", "cp-673451": "HTS002", "quizartinib": "HTS002", "gtp-14564": "HTS002", "pexidartinib": "MTS010"}


def read_cols(name, genes):
    path = os.path.join(DEP, name)
    cols = pd.read_csv(path, nrows=0).columns
    keep = [cols[0]] + [c for c in cols[1:] if c.split(" (")[0] in genes]
    df = pd.read_csv(path, usecols=keep, index_col=0)
    df.columns = [c.split(" (")[0] for c in df.columns]
    return df.loc[:, ~df.columns.duplicated()]


def tests(Y, x, lineage, level=0.95):
    """Cycle 10's adjusted() for every row of Y (simulations x units) at once: d and its interval at the given level."""
    codes = pd.factorize(np.asarray(lineage))[0]
    k = int(codes.max()) + 1
    Z = np.zeros((len(codes), k))
    Z[np.arange(len(codes)), codes] = 1.0
    cnt = Z.sum(axis=0)
    x = np.asarray(x, float)
    xr = x - Z @ ((Z.T @ x) / cnt)                  # exposure with lineage means removed (lineage as fixed effects)
    Yr = Y - ((Y @ Z) / cnt) @ Z.T                  # the same for every simulated outcome
    sxx = float(xr @ xr)
    df = len(x) - k - 1
    beta = Yr @ xr / sxx
    ss = (Yr ** 2).sum(axis=1)
    se = np.sqrt(np.clip(ss - beta ** 2 * sxx, 0, None) / df / sxx)
    sd = np.sqrt(ss / (len(x) - k))
    tq = stats.t.ppf(0.5 + level / 2, df)
    return beta / sd, (beta - tq * se) / sd, (beta + tq * se) / sd, sxx, df, k


def verdicts(Y, x, lineage):
    """Returns Supported, Refuted, 'condition (a) held but (c) failed', and d."""
    d, lo, hi, _, _, _ = tests(Y, x, lineage)
    sup = (d <= D_MIN) & (hi < 0)                    # condition (a)
    ref = (lo > D_MIN) & ~sup
    one_line = np.zeros(len(d), bool)
    for i in np.where(x == 1)[0]:                    # condition (c): leave each exposed unit out in turn and refit
        keep = np.ones(len(x), bool)
        keep[i] = False
        di, _, hi80 = tests(Y[:, keep], x[keep], lineage[keep], level=0.80)[:3]
        one_line |= sup & ((di > D_MIN) | (hi80 >= 0))
    return sup & ~one_line, ref, sup & one_line, d


def simulate(label, x, lineage, rng):
    _, _, _, sxx, df, k = tests(rng.standard_normal((1, len(x))), x, lineage)
    half = stats.t.ppf(0.975, df) / np.sqrt(sxx)
    n1 = int(x.sum())
    print(f"\n{label}: {len(x)} units, {n1} exposed, {k} lineages; SE of d about {1 / np.sqrt(sxx):.3f}; 95% interval about +/- {half:.2f} SD")
    print(f"  smallest |d| that can meet 'Supported': about {max(half, 0.2):.2f}; 'Refuted' needs an observed d of about {half - 0.2:+.2f} or higher")
    rows = []
    scen = [("no effect", 0.0, 0), ("every exposed unit shifted by -0.2 SD", -0.2, 0), ("-0.5 SD", -0.5, 0), ("-0.7 SD", -0.7, 0), ("-0.9 SD", -0.9, 0), ("-1.2 SD", -1.2, 0),
            ("1 exposed unit at -3 SD, the rest unchanged", -3.0, 1), ("1 exposed unit at -4 SD, the rest unchanged", -4.0, 1), ("1 exposed unit at -5 SD, the rest unchanged", -5.0, 1),
            ("2 exposed units at -4 SD", -4.0, 2), ("3 exposed units at -4 SD", -4.0, 3), ("4 exposed units at -4 SD", -4.0, 4)]
    idx1 = np.where(x == 1)[0]
    for name, eff, k_resp in scen:
        Y = rng.standard_normal((NSIM, len(x)))
        if k_resp == 0:
            Y[:, idx1] += eff
        else:
            for r in range(NSIM):
                Y[r, rng.choice(idx1, k_resp, replace=False)] += eff
        sup, ref, one, d = verdicts(Y, x, lineage)
        rows.append({"true effect": name, "Supported %": round(100 * sup.mean(), 1), "Refuted %": round(100 * ref.mean(), 1),
                     "Inconclusive %": round(100 * (1 - sup.mean() - ref.mean()), 1), "(a) held, blocked by (c) %": round(100 * one.mean(), 1),
                     "mean d": round(float(d.mean()), 2), "mean d when Supported": round(float(d[sup].mean()), 2) if sup.any() else np.nan})
    print(pd.DataFrame(rows).to_string(index=False))


def composite_scale():
    """Part B. Six drugs, each a standard score, pairwise correlation rho; a unit's composite is their mean, rescaled to SD 1.
    If k of the six are truly shifted by 1 SD in an exposed unit, the rescaled composite shifts by (k/6) / sqrt((1 + 5 rho) / 6)."""
    print("\n== B. what a composite shift means per drug (six drugs; k of them shifted by 1 SD in every exposed unit) ==")
    for rho in (0.0, 0.15, 0.3):
        sd = np.sqrt((1 + 5 * rho) / 6)
        print(f"between-drug correlation {rho}: SD of the mean of six before rescaling {sd:.2f}; composite shift for k = 2, 3, 4, 6: "
              + ", ".join(f"{(k / 6) / sd:.2f}" for k in (2, 3, 4, 6)))


def detection_curve(label, x, lineage, rng, n_data=400, n_draws=250, size=9):
    """Part C. A control with n exposed units and a true shift in every exposed unit. In each simulated data set the exposed group is cut
    down to `size` at random n_draws times (unexposed kept, other exposed set aside); the detection rate is the share of draws that
    meet conditions (a) and (c). Reported: how often the full-size control is detected (d <= -0.2, 95% interval below zero), the mean
    detection rate, and how often the detection rate is 50% or more."""
    idx1, idx0 = np.where(x == 1)[0], np.where(x == 0)[0]
    draws = [np.sort(np.concatenate([idx0, rng.choice(idx1, size, replace=False)])) for _ in range(n_draws)]
    rows = []
    for eff in (-0.5, -0.7, -0.9, -1.2, -1.5):
        Y = rng.standard_normal((n_data, len(x)))
        Y[:, idx1] += eff
        d, _, hi = tests(Y, x, lineage)[:3]
        full = (d <= D_MIN) & (hi < 0)
        rate = np.zeros(n_data)
        for keep in draws:
            rate += verdicts(Y[:, keep], x[keep], lineage[keep])[0]
        rate /= n_draws
        rows.append({"true shift (SD)": eff, "detected at full size %": round(100 * full.mean()), "mean detection rate at nine %": round(100 * rate.mean()),
                     "detection rate is 50% or more, % of data sets": round(100 * (rate >= 0.5).mean())})
    print(f"\n{label}: {len(x)} units, {len(idx1)} exposed")
    print(pd.DataFrame(rows).to_string(index=False))


def units(lines, exposed, model):
    """One unit per patient and exposure status: the first line of each (PatientID, exposure) group stands for the group."""
    lines = sorted(lines)                                                   # the plan's order: by DepMap ModelID
    t = pd.DataFrame({"pid": model.loc[lines, "PatientID"].fillna(pd.Series(lines, index=lines)).values, "x": exposed.loc[lines].values.astype(float),
                      "lin": model.loc[lines, "OncotreeLineage"].values}, index=lines)
    t = t[~t.duplicated(["pid", "x"])]
    return list(t.index), t["x"].values, t["lin"].values


def main():
    rng = np.random.default_rng(26)
    model = pd.read_csv(os.path.join(DEP, "Model.csv"), index_col=0)
    model = model[model["OncotreeLineage"].apply(lambda v: isinstance(v, str))]
    genes = {"PDGFRA", "KIT", "MET", "ERBB2", "TP53"}
    cn = read_cols("OmicsCNGene.csv", genes).reindex(model.index)
    ex = read_cols("OmicsExpressionProteinCodingGenesTPMLogp1.csv", genes).reindex(model.index)
    ok = cn["PDGFRA"].notna() & cn["KIT"].notna() & ex["PDGFRA"].notna() & ex["KIT"].notna()
    amp = lambda g: (cn[g] >= CN_AMP) & (ex[g] >= RNA_ON)
    E = pd.DataFrame({"PDGFRA": amp("PDGFRA"), "KIT": amp("KIT")})[ok]
    E["4q12"] = E["PDGFRA"] | E["KIT"]

    # known-lesion lines (removed from every panel): hotspot KIT or PDGFRA mutation, BCR::ABL1 fusion, EOL-1
    hot = read_cols("OmicsSomaticMutationsMatrixHotspot.csv", {"KIT", "PDGFRA", "TP53"})
    lesion = set(hot.index[(hot[[c for c in ("KIT", "PDGFRA") if c in hot.columns]] > 0).any(axis=1)]) | {EOL1}
    if NEW:
        fu = pd.read_csv(os.path.join(NEW, "OmicsFusionFiltered.csv"), usecols=["ModelID", "FusionName"])
        lesion |= set(fu.loc[fu["FusionName"] == "BCR--ABL1", "ModelID"])
        print("known-lesion lines removed from every panel:", len(lesion))
    else:
        print("NEW_DOWNLOADS not given: BCR::ABL1 lines are not removed (none is in the drug panel; three unexposed ones stay in the RNAi panel) and G3 is left out of part C")

    ids = pd.read_csv(os.path.join(PRISM, "secondary-dose-response.csv"), usecols=["depmap_id", "screen_id", "name", "passed_str_profiling"])
    ids = ids[ids["passed_str_profiling"].astype(str).str.upper() == "TRUE"]
    ids["name"] = ids["name"].astype(str).str.lower()
    h = pd.concat([ids[(ids["screen_id"] == b) & (ids["name"] == d)] for d, b in SET_S.items()]).drop_duplicates(["depmap_id", "name"])
    n_drugs = h.groupby("depmap_id")["name"].nunique()
    lines = [i for i in n_drugs.index[n_drugs >= 3] if i in E.index and i not in lesion]           # at least 3 of the 6 primary drugs
    panel, x, lin = units(lines, E["4q12"], model)
    print("PRISM panel for the primary composite:", len(lines), "lines ->", len(panel), "units;", int(x.sum()), "exposed; MG-63 in panel:", MG63 in panel)
    print("exposed by lineage:", pd.Series(lin[x == 1]).value_counts().to_dict())
    print("unexposed units in those lineages:", {l: int(((lin == l) & (x == 0)).sum()) for l in np.unique(lin[x == 1])})
    print(f"\n== A. power, {NSIM} simulated data sets per row ==")
    keep = np.array([i != MG63 for i in panel])
    simulate("H1, PRISM, without MG-63 (carries the verdict)", x[keep], lin[keep], rng)
    simulate("H1, PRISM, with MG-63", x, lin, rng)

    d2 = pd.read_csv(os.path.join(DEP, "D2_combined_gene_dep_scores.csv"), index_col=0)
    d2.index = [i.split(" (")[0] for i in d2.index]
    has = d2.loc["PDGFRA"].notna()
    del d2
    ccle = {str(v): k for k, v in model["CCLEName"].dropna().items()}
    rn = [ccle[c] for c in has.index[has.values] if c in ccle and ccle[c] in E.index and ccle[c] not in lesion]
    u, xr, lr = units(rn, E["PDGFRA"], model)
    print("\nRNAi panel for PDGFRA:", len(rn), "lines ->", len(u), "units;", int(xr.sum()), "exposed")
    simulate("H2, RNAi, PDGFRA-exposed units against the rest", xr, lr, rng)

    composite_scale()

    # ---- part C: the gate controls' real designs (exposure and lineage only), cut down to nine
    print("\n== C. a positive control cut down to nine exposed units: detection rate against its true size (400 data sets, 250 draws each) ==")
    hts = lambda d: set(ids.loc[(ids["name"] == d) & (ids["screen_id"] == "HTS002"), "depmap_id"])
    for key, gene, drug in (("G1", "MET", "crizotinib"), ("G2", "ERBB2", "lapatinib")):
        okg = cn[gene].notna() & ex[gene].notna()
        Eg = amp(gene)[okg]
        ln = [i for i in hts(drug) if i in Eg.index and i not in lesion and i != MG63]
        _, xg, lg = units(ln, Eg, model)
        detection_curve(f"{key}: {drug} and {gene} amplified and switched on", xg, lg, rng)
    if NEW:
        mut_models = set(hot.index)
        v600e = set()
        for ch in pd.read_csv(os.path.join(NEW, "OmicsSomaticMutations.csv"), usecols=["HugoSymbol", "ProteinChange", "ModelID"], chunksize=400000, low_memory=False):
            v600e |= set(ch.loc[(ch["HugoSymbol"] == "BRAF") & (ch["ProteinChange"] == "p.V600E"), "ModelID"])
        idx = [i for i in model.index if i in mut_models]
        Eb = pd.Series([i in v600e for i in idx], index=idx)
        ln = [i for i in hts("plx-4720") if i in Eb.index and i not in lesion and i != MG63]
        _, xg, lg = units(ln, Eb, model)
        detection_curve("G3: PLX-4720 and BRAF p.V600E", xg, lg, rng)
    dam = read_cols("OmicsSomaticMutationsMatrixDamaging.csv", {"TP53"}).reindex(model.index)["TP53"]
    hot53 = hot.reindex(model.index)["TP53"]
    alt = (dam > 0) | (hot53 > 0) | (cn["TP53"] < 0.25)
    known = alt | (dam.notna() & hot53.notna() & cn["TP53"].notna())
    Et = (~alt)[known]                                                       # exposed = TP53 intact (cycle 9's rule)
    k3 = ids[(ids["screen_id"] == "HTS002") & ids["name"].isin(["amg-232", "idasanutlin", "cgm097"])].drop_duplicates(["depmap_id", "name"]).groupby("depmap_id")["name"].nunique()
    ln = [i for i in k3.index[k3 >= 2] if i in Et.index and i not in lesion and i != MG63]
    _, xg, lg = units(ln, Et, model)
    detection_curve("G4: MDM2-inhibitor composite and intact TP53", xg, lg, rng)


if __name__ == "__main__":
    main()
