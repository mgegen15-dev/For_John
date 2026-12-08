#!/usr/bin/env python3
"""Engine cycle 26: in cancer cells grown in a dish (mostly not osteosarcoma), are lines with an amplified and switched-on
PDGFRA or KIT gene more sensitive to compounds that block those proteins, and do they depend on the gene?

Pre-registered in research_notes/Engine/cycle-26-kinase-pill-cell-screens/PREREGISTRATION.md (commit 4167efc), before any
drug-response or dependency value was compared between lines with and without the gene change. A re-analysis of screens that
other laboratories ran (PRISM Repurposing 20Q2, GDSC release 8.5, DEMETER2 RNAi, Project Score and DepMap CRISPR).

  python3 -I tools/engine_cycle26_kinase_pill_cells.py fetch    # runs tools/engine_cycle26_fetch.py (new files -> data/engine/cycle26/raw/)
  python3 -I tools/engine_cycle26_kinase_pill_cells.py step0    # Step 0 only: the gates, detection rates and like-for-like controls
  python3 -I tools/engine_cycle26_kinase_pill_cells.py          # the whole analysis (Step 0 first, then H1, H2 and the rest)

Needs the shared DepMap 24Q4, DEMETER2 and PRISM files of earlier cycles (data/engine/depmap/raw/, data/engine/prism/raw/).

Outputs (aggregate only; the osteosarcoma table has one row per cell line and no donor field, as the plan orders):
  data/engine/cycle26/results.csv               every estimate (d, 95% interval, p, counts), verdicts and detection rates
  data/engine/cycle26/reference_percentiles.csv the reference distribution of single-compound d values (percentiles only;
                                                no compound outside the plan's named sets is named)
  data/engine/cycle26/osteosarcoma_lines.csv    the plan's osteosarcoma table (a resource, not a test)
  data/engine/cycle26/summary.json
  data/engine/cycle26/step0.json                Step 0 alone (written by the step0 mode, which was run and read before H1 and H2)
  docs/figures/engine26_kinase_cells.svg
"""
import json
import warnings
import os
import pickle
import subprocess
import sys
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
DEP = os.path.join(ROOT, "data", "engine", "depmap", "raw")
PRISM = os.path.join(ROOT, "data", "engine", "prism", "raw")
RAW = os.path.join(ROOT, "data", "engine", "cycle26", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle26")
FIG = os.path.join(ROOT, "docs", "figures")
CACHE = os.environ.get("C26_CACHE")            # optional: a folder for cached inputs while developing (not needed for a run)

CN_AMP, RNA_ON, D_MIN = 2.0, 1.0, -0.2
MG63, EOL1 = "ACH-000359", "ACH-000198"
SET_S = [("imatinib", "HTS002"), ("crenolanib", "HTS002"), ("cp-673451", "HTS002"), ("quizartinib", "HTS002"),
         ("gtp-14564", "HTS002"), ("pexidartinib", "MTS010")]
SET_M = [("cabozantinib", "HTS002"), ("regorafenib", "HTS002"), ("apatinib", "HTS002"), ("sorafenib", "MTS010"),
         ("lenvatinib", "MTS010"), ("pazopanib", "MTS010"), ("sunitinib", "MTS010"), ("anlotinib", "MTS010")]
FRUQ, TIVO = ("fruquintinib", "MTS010"), ("tivozanib", "HTS002")
MDM2I = [("amg-232", "HTS002"), ("idasanutlin", "HTS002"), ("cgm097", "HTS002")]
GDSC_S = [("GDSC1", 34, "imatinib"), ("GDSC1", 292, "masitinib"), ("GDSC1", 293, "amuvatinib")]
VEGFR = {"KDR", "FLT1", "FLT4"}
GENES = ["PDGFRA", "KIT", "KDR", "VEGFA", "MET", "ERBB2", "EGFR", "MDM2", "TP53", "CCNE1", "KLF5", "NKX2-1", "CHIC2", "GSX2",
         "LNX1", "PDGFA", "PDGFB", "PDGFC", "PDGFD", "KITLG"]
SECONDARY_NAMES = ["1 set M (osteosarcoma-trial pills)", "2 specificity contrast (set S minus fruquintinib)",
                   "3 PDGFRA-exposed only", "4 low dose (1 uM and below)", "5 second laboratory (GDSC set S)",
                   "6 both laboratories, one value per line"]


def log(*a):
    print(*a, flush=True)


# ====================================================================== loading (all files are data; read with python3 -I)
def read_cols(path, genes):
    cols = pd.read_csv(path, nrows=0).columns
    keep = [cols[0]] + [c for c in cols[1:] if c.split(" (")[0] in genes]
    df = pd.read_csv(path, usecols=keep, index_col=0)
    df.columns = [c.split(" (")[0] for c in df.columns]
    return df.loc[:, ~df.columns.duplicated()]


def load():
    if CACHE and os.path.exists(os.path.join(CACHE, "c26.pkl")):
        return pickle.load(open(os.path.join(CACHE, "c26.pkl"), "rb"))
    L = {}
    model = pd.read_csv(os.path.join(DEP, "Model.csv"), index_col=0)
    model = model[model["OncotreeLineage"].apply(lambda v: isinstance(v, str))]
    L["model"] = model
    log("reading copy number and RNA ...")
    L["cn"] = read_cols(os.path.join(DEP, "OmicsCNGene.csv"), set(GENES)).reindex(model.index)
    L["ex"] = read_cols(os.path.join(DEP, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"), set(GENES)).reindex(model.index)
    L["hot"] = read_cols(os.path.join(DEP, "OmicsSomaticMutationsMatrixHotspot.csv"), {"KIT", "PDGFRA", "TP53"})
    L["dam"] = read_cols(os.path.join(DEP, "OmicsSomaticMutationsMatrixDamaging.csv"), {"TP53"})
    fu = pd.read_csv(os.path.join(RAW, "OmicsFusionFiltered.csv"), usecols=["ModelID", "FusionName"])
    L["bcrabl"] = set(fu.loc[fu["FusionName"] == "BCR--ABL1", "ModelID"])
    v600e, kitmut = set(), {}
    for ch in pd.read_csv(os.path.join(RAW, "OmicsSomaticMutations.csv"), usecols=["HugoSymbol", "ProteinChange", "ModelID"],
                          chunksize=400000, low_memory=False):
        v600e |= set(ch.loc[(ch["HugoSymbol"] == "BRAF") & (ch["ProteinChange"] == "p.V600E"), "ModelID"])
        k = ch[ch["HugoSymbol"] == "KIT"]
        for m, p in zip(k["ModelID"], k["ProteinChange"]):
            kitmut.setdefault(m, set()).add(str(p))
    L["v600e"], L["kitmut"] = v600e, kitmut
    log("reading PRISM ...")
    use = ["broad_id", "depmap_id", "screen_id", "auc", "name", "passed_str_profiling", "target"]
    df = pd.read_csv(os.path.join(PRISM, "secondary-dose-response.csv"), usecols=use)
    df = df[df["passed_str_profiling"].astype(str).str.upper() == "TRUE"]
    df["name"] = df["name"].astype(str).str.lower()
    L["auc"] = df.groupby(["name", "screen_id", "depmap_id"])["auc"].median()
    ti = pd.read_csv(os.path.join(PRISM, "secondary-treatment-info.csv"))
    ti["name"] = ti["name"].astype(str).str.lower()
    L["tinfo"] = ti
    L["phase"] = df.drop_duplicates("name").set_index("name")["target"]
    log("reading the per-dose file ...")
    lf = pd.read_csv(os.path.join(RAW, "secondary-replicate-collapsed-logfold-change.csv"), index_col=0)
    cl = pd.read_csv(os.path.join(PRISM, "secondary-cell-line-info.csv"))
    ok = cl[cl["passed_str_profiling"].astype(str).str.upper() == "TRUE"].drop_duplicates("row_name").set_index("row_name")["depmap_id"]
    lf = lf[lf.index.isin(ok.index)]
    keep_ids = set()
    for d, b in SET_S:
        keep_ids |= set(ti.loc[(ti["name"] == d) & (ti["screen_id"] == b), "broad_id"])
    cols = [c for c in lf.columns if c.split("::")[0] in keep_ids]
    lf = lf[cols]
    lf.index = ok.reindex(lf.index).values
    L["lfc"] = lf
    log("reading GDSC ...")
    g = pd.concat([pd.read_csv(os.path.join(RAW, f), usecols=["DATASET", "SANGER_MODEL_ID", "DRUG_ID", "DRUG_NAME", "AUC", "MAX_CONC"])
                   for f in ("GDSC1_fitted_dose_response_27Oct23.csv", "GDSC2_fitted_dose_response_27Oct23.csv")])
    sid = {str(v): k for k, v in model["SangerModelID"].dropna().items()}
    ml = pd.read_csv(os.path.join(RAW, "model_list_latest.csv.gz"), usecols=["model_id", "BROAD_ID"], low_memory=False)
    for s, b in zip(ml["model_id"], ml["BROAD_ID"]):
        if s not in sid and isinstance(b, str) and b in model.index:
            sid[s] = b
    g["ModelID"] = g["SANGER_MODEL_ID"].map(sid)
    L["sid"] = sid
    L["gdsc_lines"] = {ds: (int(g.loc[g["DATASET"] == ds, "SANGER_MODEL_ID"].nunique()), int(g.loc[(g["DATASET"] == ds) & g["ModelID"].notna(), "SANGER_MODEL_ID"].nunique()))
                       for ds in ("GDSC1", "GDSC2")}
    g = g[g["ModelID"].notna()]
    L["gdsc"] = g.groupby(["DATASET", "DRUG_ID", "ModelID"])["AUC"].median()
    L["gdsc_maxconc"] = g.groupby(["DATASET", "DRUG_ID"])["MAX_CONC"].max()
    L["gdsc_cmp"] = pd.read_csv(os.path.join(RAW, "screened_compounds_rel_8.5.csv"))
    log("reading RNAi ...")
    d2 = pd.read_csv(os.path.join(DEP, "D2_combined_gene_dep_scores.csv"), index_col=0)
    ccle = {str(v): k for k, v in model["CCLEName"].dropna().items()}
    d2.columns = [ccle.get(c) for c in d2.columns]
    d2 = d2.loc[:, [c is not None for c in d2.columns]]
    d2 = d2.loc[~d2.index.duplicated(), ~d2.columns.duplicated()]
    L["d2"] = d2.T                                                  # lines x gene rows (full row names kept)
    log("reading DepMap CRISPR ...")
    L["crispr"] = read_cols(os.path.join(DEP, "CRISPRGeneEffect.csv"), {"PDGFRA", "KIT", "CHIC2", "GSX2", "LNX1"})
    L["screenmap"] = pd.read_csv(os.path.join(RAW, "CRISPRScreenMap.csv"))
    if CACHE:
        os.makedirs(CACHE, exist_ok=True)
        pickle.dump(L, open(os.path.join(CACHE, "c26.pkl"), "wb"))
    return L


# ====================================================================== statistics
def rank_normal(v):
    v = np.asarray(v, float)
    out = np.full(len(v), np.nan)
    m = ~np.isnan(v)
    n = int(m.sum())
    if n:
        out[m] = stats.norm.ppf((stats.rankdata(v[m], method="average") - 0.5) / n)
    return out


def rescale(v):
    v = np.asarray(v, float)
    return (v - np.nanmean(v)) / np.nanstd(v, ddof=1)


def fit(y, x, codes, level=0.95):
    """Cycle 10's adjusted(): OLS of y on x with the groups in `codes` as fixed effects; d = slope / SD of group-adjusted y."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    _, inv = np.unique(codes, return_inverse=True)
    k = int(inv.max()) + 1
    cnt = np.bincount(inv)
    xr = x - (np.bincount(inv, x) / cnt)[inv]
    yr = y - (np.bincount(inv, y) / cnt)[inv]
    sxx = float(xr @ xr)
    n = len(y)
    df = n - k - 1
    if sxx <= 1e-12 or df < 3:
        return {"n": n, "d": np.nan, "lo": np.nan, "hi": np.nan, "p": np.nan, "beta": np.nan}
    beta = float(xr @ yr) / sxx
    ss = float(yr @ yr)
    se = np.sqrt(max(ss - beta ** 2 * sxx, 0) / df / sxx)
    sd = np.sqrt(ss / (n - k))
    tq = stats.t.ppf(0.5 + level / 2, df)
    return {"n": n, "d": beta / sd, "lo": (beta - tq * se) / sd, "hi": (beta + tq * se) / sd,
            "p": float(2 * stats.t.sf(abs(beta / se), df)) if se > 0 else 0.0, "beta": beta}


def fit_general(y, x, Z, level=0.95):
    """The same with any set of covariates Z (intercept included): used where two factors are adjusted for."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    Q, R = np.linalg.qr(Z)
    rank = int((np.abs(np.diag(R)) > 1e-9).sum())
    Q = Q[:, np.abs(np.diag(R)) > 1e-9]
    xr, yr = x - Q @ (Q.T @ x), y - Q @ (Q.T @ y)
    sxx, n = float(xr @ xr), len(y)
    df = n - rank - 1
    beta = float(xr @ yr) / sxx
    ss = float(yr @ yr)
    se = np.sqrt(max(ss - beta ** 2 * sxx, 0) / df / sxx)
    sd = np.sqrt(ss / (n - rank))
    tq = stats.t.ppf(0.5 + level / 2, df)
    return {"n": n, "d": beta / sd, "lo": (beta - tq * se) / sd, "hi": (beta + tq * se) / sd,
            "p": float(2 * stats.t.sf(abs(beta / se), df)), "beta": beta}


def cond_a(r):
    return bool(r["d"] <= D_MIN and r["hi"] < 0)


def cond_c(y, x, codes):
    """Leave each exposed unit out in turn, refit on the same scores: d <= -0.2 and whole 80% interval below zero each time."""
    ok, ds, his = True, [], []
    for i in np.where(np.asarray(x) == 1)[0]:
        keep = np.ones(len(x), bool)
        keep[i] = False
        r = fit(y[keep], x[keep], codes[keep], level=0.80)
        ds.append(r["d"])
        his.append(r["hi"])
        ok &= bool(r["d"] <= D_MIN and r["hi"] < 0)
    return ok, (max(ds) if ds else np.nan), (max(his) if his else np.nan)


def supported_ac(y, x, codes):
    r = fit(y, x, codes)
    if not cond_a(r):
        return False
    return cond_c(y, x, codes)[0]


def detection_rate(y, x, codes, k, rng, ndraw=1000):
    """Cut the altered group down to k at random (unexposed kept, other altered set aside); share of draws meeting (a) and (c)."""
    alt, un = np.where(x == 1)[0], np.where(x == 0)[0]
    hits = 0
    for _ in range(ndraw):
        keep = np.sort(np.concatenate([un, alt[rng.choice(len(alt), size=k, replace=False)]]))
        hits += supported_ac(y[keep], x[keep], codes[keep])
    return hits / ndraw


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.empty(len(p))
    run = 0.0
    for r, i in enumerate(o):
        run = max(run, min(1.0, (len(p) - r) * p[i]))
        adj[i] = run
    return adj


# ====================================================================== panels: lines first, then units
class Panel:
    """Units (one per patient and exposure status) from a list of lines; values are averaged over a unit's lines."""

    def __init__(self, ctx, lines, x):
        model = ctx["model"]
        lines = sorted(set(lines))
        xs = pd.Series(x, dtype=float).reindex(lines)
        pid = model.loc[lines, "PatientID"]
        pid = pid.where(pid.notna(), pd.Series(lines, index=lines)).astype(str)
        key = pid + "|" + xs.astype(int).astype(str)
        self.uid = pd.Series(lines, index=lines).groupby(key.values).transform("min")
        self.uid.index = lines
        self.units = sorted(self.uid.unique())
        self.lines = lines
        self.x = xs.groupby(self.uid).first().reindex(self.units).values
        self.lin = model.loc[self.units, "OncotreeLineage"].values
        self.dis = model.loc[self.units, "OncotreePrimaryDisease"].fillna("unknown").values

    def mean(self, df):
        """df: lines x columns -> units x columns (mean over each unit's lines that have a value)."""
        return df.reindex(self.lines).groupby(self.uid.values).mean().reindex(self.units)

    @property
    def n(self):
        return len(self.units)

    @property
    def n1(self):
        return int(np.nansum(self.x))


def scores(U):
    return U.apply(lambda c: pd.Series(rank_normal(c.values), index=c.index))


def composite(U, raw=False):
    S = U.apply(lambda c: (c - c.mean()) / c.std(ddof=1)) if raw else scores(U)
    return rescale(S.mean(axis=1, skipna=True).values)


# ====================================================================== main
def main(step0_only=False):
    warnings.simplefilter("ignore", RuntimeWarning)
    os.makedirs(OUT, exist_ok=True)
    L = load()
    model, cn, ex = L["model"], L["cn"], L["ex"]
    lineage = model["OncotreeLineage"]
    auc = L["auc"]
    rows, S = [], {"preregistration": "research_notes/Engine/cycle-26-kinase-pill-cell-screens/PREREGISTRATION.md",
                   "preregistration_commit": "4167efc", "numpy": np.__version__, "pandas": pd.__version__, "scipy": __import__("scipy").__version__}
    dev = []

    def rec(analysis, kind, r, n1, **kw):
        row = {"analysis": analysis, "kind": kind, "units": r.get("n"), "exposed_units": n1, "d": r.get("d"), "lo95": r.get("lo"),
               "hi95": r.get("hi"), "p": r.get("p"), "raw_difference": r.get("beta")}
        row.update(kw)
        rows.append(row)
        return row

    def line_name(i):
        return model.loc[i, "CellLineName"] if i in model.index else i

    # ---------------- exposure
    def amp(g, cnmin=CN_AMP, rnamin=RNA_ON, need_rna=True):
        okg = cn[g].notna() & (ex[g].notna() if need_rna else True)
        e = (cn[g] >= cnmin) & ((ex[g] >= rnamin) if need_rna else True)
        return e[okg]

    ok4 = cn["PDGFRA"].notna() & cn["KIT"].notna() & ex["PDGFRA"].notna() & ex["KIT"].notna()

    def exp4q12(cnmin=CN_AMP, rnamin=RNA_ON, need_rna=True, genes=("PDGFRA", "KIT")):
        okk = (cn["PDGFRA"].notna() & cn["KIT"].notna() & (ex["PDGFRA"].notna() & ex["KIT"].notna() if need_rna else True))
        e = pd.Series(False, index=model.index)
        for g in genes:
            e |= (cn[g] >= cnmin) & ((ex[g] >= rnamin) if need_rna else True)
        return e[okk]

    E4 = exp4q12()
    EP = exp4q12(genes=("PDGFRA",))
    hot = L["hot"]
    lesion = set(hot.index[(hot[[c for c in ("KIT", "PDGFRA") if c in hot.columns]] > 0).any(axis=1)]) | L["bcrabl"] | {EOL1}
    S["exposed_all_depmap"] = {"PDGFRA": int(amp("PDGFRA")[ok4].sum()), "KIT": int(amp("KIT")[ok4].sum()), "either": int(E4.sum()),
                               "amplified_regardless_of_rna": int(exp4q12(need_rna=False).sum()), "known_lesion_lines": len(lesion)}
    log("exposure (all DepMap):", S["exposed_all_depmap"])
    dam = L["dam"].reindex(model.index)["TP53"]
    hot53 = hot.reindex(model.index)["TP53"]
    alt53 = (dam > 0) | (hot53 > 0) | (cn["TP53"] < 0.25)
    known53 = alt53 | (dam.notna() & hot53.notna() & cn["TP53"].notna())
    intact53 = (~alt53)[known53]
    mut_idx = [i for i in model.index if i in set(hot.index)]
    Ebraf = pd.Series([i in L["v600e"] for i in mut_idx], index=mut_idx)
    h1703 = model.index[model["StrippedCellLineName"] == "NCIH1703"][0]

    # ---------------- drug values
    def prism(name, batch):
        try:
            return auc.loc[(name, batch)]
        except KeyError:
            return pd.Series(dtype=float)

    def drugs_df(spec):
        return pd.DataFrame({f"{d}|{b}": prism(d, b) for d, b in spec})

    # activity filter per (compound, batch), on all lines of the batch
    a = auc.reset_index()
    filt = a.groupby(["name", "screen_id"])["auc"].agg(n="count", low=lambda v: float((v <= 0.8).mean()))
    filt["pass"] = (filt["n"] >= 300) & (filt["low"] >= 0.02)
    passing = lambda b: sorted(filt.index[(filt.index.get_level_values(1) == b) & filt["pass"].values].get_level_values(0))
    pass_hts, pass_mts = passing("HTS002"), passing("MTS010")
    S["filter_pass_counts"] = {"HTS002": len(pass_hts), "MTS010": len(pass_mts)}
    log("activity filter passes:", S["filter_pass_counts"])

    # annotation
    ti = L["tinfo"]
    targets = {}
    for nme, t in zip(ti["name"], ti["target"]):
        if isinstance(t, str) and nme != "nan":
            targets.setdefault(nme, set()).update(s.strip() for s in t.split(",") if s.strip())
    batches = a.groupby("name")["screen_id"].agg(lambda s: set(s))
    rule_batch = lambda d: "MTS010" if "MTS010" in batches.get(d, set()) else "HTS002"
    # set S by the rule, as a check that the plan's list is reproduced
    ruleS = sorted(d for d, t in targets.items() if (t & {"PDGFRA", "KIT"}) and not (t & VEGFR) and len(t) <= 8
                   and (d, rule_batch(d)) in filt.index and filt.loc[(d, rule_batch(d)), "pass"])
    S["set_S_by_rule"] = ruleS
    if sorted(d for d, _ in SET_S) != ruleS:
        dev.append(f"set S by the rule gives {ruleS}, not the plan's list")
    for d, b in SET_S + SET_M + [FRUQ]:
        if rule_batch(d) != b:
            dev.append(f"batch rule for {d} gives {rule_batch(d)}, plan says {b}")
        if not filt.loc[(d, b), "pass"]:
            dev.append(f"{d} ({b}) fails the activity filter")
    log("set S by rule:", ruleS, "| deviations so far:", dev)

    # ---------------- generic single-drug or composite test on a panel
    def drug_panel(spec, minn, expo, extra_excl=(), mg63=False, universe=None):
        D = drugs_df(spec)
        cnt = D.notna().sum(axis=1)
        lines = [i for i in cnt.index[cnt >= minn] if i in expo.index and i not in lesion and i not in extra_excl and (mg63 or i != MG63)
                 and (universe is None or i in universe)]
        P = Panel(L, lines, expo.reindex(lines).astype(float))
        return P, P.mean(D)

    def test(P, y, label, kind, **kw):
        m = ~np.isnan(y)
        r = fit(y[m], P.x[m], P.lin[m])
        r_row = rec(label, kind, r, int(P.x[m].sum()), detected=cond_a(r), **kw)
        return r, r_row

    # ================================================================== STEP 0 (read before H1 or H2)
    log("\n================ STEP 0: assay checks ================")
    gate = {}
    G = {}
    for key, gene, drug in (("G1", "MET", "crizotinib"), ("G2", "ERBB2", "lapatinib"), ("G3", "BRAF", "plx-4720")):
        expo = Ebraf if gene == "BRAF" else amp(gene)
        P, U = drug_panel([(drug, "HTS002")], 1, expo)
        y = rank_normal(U.iloc[:, 0].values)
        r, _ = test(P, y, f"{key} {gene} with {drug} (HTS002)", "gate (full size)")
        G[key] = (P, y)
        gate[key] = cond_a(r)
        log(f"{key}: {P.n} units, {P.n1} exposed; d {r['d']:.2f} ({r['lo']:.2f} to {r['hi']:.2f}); detected {gate[key]}")
    P, U = drug_panel(MDM2I, 2, intact53)
    y = composite(U)
    r, _ = test(P, y, "G4 TP53 intact with MDM2-inhibitor composite (HTS002)", "gate (full size)")
    G["G4"] = (P, y)
    gate["G4"] = cond_a(r)
    log(f"G4: {P.n} units, {P.n1} exposed; d {r['d']:.2f} ({r['lo']:.2f} to {r['hi']:.2f}); detected {gate['G4']}")
    gate_pass = sum(gate.values()) >= 3
    S["gate"] = {**gate, "passes": gate_pass}
    log("PRISM gate passes:", gate_pass)

    # size of the group that carries the H1 verdict: computed from exposure and panel membership only (no outcome)
    PV, UV = drug_panel(SET_S, 3, E4)
    k_h1 = PV.n1
    S["verdict_panel"] = {"lines": len(PV.lines), "units": PV.n, "exposed": k_h1, "lineages": int(len(np.unique(PV.lin)))}
    log("verdict panel:", S["verdict_panel"])

    rng = np.random.default_rng(2601)
    det = {}
    for key in ("G1", "G2", "G3", "G4"):
        P, y = G[key]
        det[key] = detection_rate(y, P.x, P.lin, k_h1, rng)
        rec(f"{key} cut down to {k_h1}", "detection rate (upper limit)", {}, k_h1, detection_rate=det[key])
    med = float(np.median(list(det.values())))
    S["detection_rates_prism"] = {**det, "median": med}
    log("PRISM detection rates (upper limits):", det, "median", med)

    # RNAi gate
    d2 = L["d2"]
    d2g = d2.copy()
    d2g.columns = [c.split(" (")[0] for c in d2g.columns]
    d2g = d2g.loc[:, ~d2g.columns.duplicated()]

    def rnai_panel(gene_score, expo, extra_excl=(), universe=None):
        s = d2g[gene_score].dropna()
        lines = [i for i in s.index if i in expo.index and i not in lesion and i != MG63 and i not in extra_excl and (universe is None or i in universe)]
        P = Panel(L, lines, expo.reindex(lines).astype(float))
        return P, P.mean(d2g[[gene_score]]).iloc[:, 0].values

    rgate, RG = {}, {}
    for gene in ("ERBB2", "MET", "EGFR", "MDM2"):
        P, y = rnai_panel(gene, amp(gene))
        r, _ = test(P, y, f"RNAi gate {gene} amplified with {gene} dependency", "RNAi gate (full size)")
        RG[gene] = (P, y)
        rgate[gene] = cond_a(r)
        log(f"RNAi {gene}: {P.n} units, {P.n1} exposed; d {r['d']:.2f} ({r['lo']:.2f} to {r['hi']:.2f}); detected {rgate[gene]}")
    rgate_pass = sum(rgate.values()) >= 3
    S["rnai_gate"] = {**rgate, "passes": rgate_pass}

    PH2, yH2 = rnai_panel("PDGFRA", EP)
    k_h2 = PH2.n1
    S["h2_panel"] = {"lines": len(PH2.lines), "units": PH2.n, "exposed": k_h2}
    rng = np.random.default_rng(2602)
    rdet = {}
    for gene in ("ERBB2", "MET", "EGFR", "MDM2"):
        P, y = RG[gene]
        rdet[gene] = detection_rate(y, P.x, P.lin, k_h2, rng)
        rec(f"RNAi {gene} cut down to {k_h2}", "RNAi detection rate (upper limit)", {}, k_h2, detection_rate=rdet[gene])
    rmed = float(np.median(list(rdet.values())))
    S["detection_rates_rnai"] = {**rdet, "median": rmed}
    log("RNAi gate passes:", rgate_pass, "| RNAi detection rates (upper limits):", rdet, "median", rmed)

    # like-for-like controls
    rng = np.random.default_rng(2604)
    lfl = {}

    for key, gene, drug in (("G1", "MET", "crizotinib"), ("G2", "ERBB2", "lapatinib")):
        expo = amp(gene)
        excl = set(expo.index[expo & (cn[gene].reindex(expo.index) >= 4.1)])
        P, U = drug_panel([(drug, "HTS002")], 1, expo, extra_excl=excl)
        y = rank_normal(U.iloc[:, 0].values)
        r, _ = test(P, y, f"same level {key} {gene} (<4.1) with {drug}", "like-for-like (full)")
        if P.n1 > k_h1:
            rate = detection_rate(y, P.x, P.lin, k_h1, rng)
            lfl[f"same-level {key}"] = {"exposed": P.n1, "rate": rate}
        else:
            ok = supported_ac(y, P.x, P.lin)
            lfl[f"same-level {key}"] = {"exposed": P.n1, "read_once": bool(ok)}
        rec(f"same level {key} cut down", "like-for-like", {}, min(P.n1, k_h1), **{kk: vv for kk, vv in lfl[f"same-level {key}"].items() if kk != "exposed"})
    for gene in ("ERBB2", "MET", "EGFR", "MDM2"):
        expo = amp(gene)
        excl = set(expo.index[expo & (cn[gene].reindex(expo.index) >= 4.1)])
        P, y = rnai_panel(gene, expo, extra_excl=excl)
        r, _ = test(P, y, f"same level RNAi {gene} (<4.1)", "like-for-like RNAi (full)")
        if P.n1 > k_h2:
            lfl[f"same-level RNAi {gene}"] = {"exposed": P.n1, "rate": detection_rate(y, P.x, P.lin, k_h2, rng)}
        else:
            lfl[f"same-level RNAi {gene}"] = {"exposed": P.n1, "read_once": bool(supported_ac(y, P.x, P.lin))}
        rec(f"same level RNAi {gene} cut down", "like-for-like RNAi", {}, min(P.n1, k_h2), **{kk: vv for kk, vv in lfl[f"same-level RNAi {gene}"].items() if kk != "exposed"})
    rule_sets = {}
    for gene, need in (("MET", 5), ("ERBB2", 9), ("BRAF", 5)):
        comp = sorted(d for d, t in targets.items() if gene in t and len(t) <= 8 and d in set(pass_hts))
        rule_sets[gene] = comp
        expo = Ebraf if gene == "BRAF" else amp(gene)
        P, U = drug_panel([(d, "HTS002") for d in comp], need, expo)
        y = composite(U)
        r, _ = test(P, y, f"rule-built {gene} composite ({len(comp)} compounds)", "like-for-like (full)")
        rate = detection_rate(y, P.x, P.lin, k_h1, rng)
        lfl[f"rule-built {gene}"] = {"exposed": P.n1, "units": P.n, "compounds": len(comp), "rate": rate, "full_detected": cond_a(r)}
        rec(f"rule-built {gene} cut down to {k_h1}", "like-for-like", {}, k_h1, detection_rate=rate)
    S["rule_built_sets"] = rule_sets
    S["like_for_like"] = lfl
    log("like-for-like:", json.dumps(lfl, default=str))
    sl_met = lfl["same-level G1"]
    lfl_h1_warn = (sl_met.get("rate", 1.0 if sl_met.get("read_once") else 0.0) < 0.5) or (sum(lfl[f"rule-built {g}"]["rate"] >= 0.5 for g in ("MET", "ERBB2", "BRAF")) < 2)
    cut = [lfl[f"same-level RNAi {g}"] for g in ("ERBB2", "MET", "EGFR", "MDM2") if "rate" in lfl[f"same-level RNAi {g}"]]
    lfl_h2_warn = sum(c["rate"] >= 0.5 for c in cut) < 2
    S["like_for_like_warnings"] = {"H1": bool(lfl_h1_warn), "H2": bool(lfl_h2_warn), "rnai_cut_down": len(cut)}
    S["uninformative"] = {"H1_assay_failed": not gate_pass, "H2_assay_failed": not rgate_pass,
                          "H1_detection_median_below_50": med < 0.5, "H2_detection_median_below_50": rmed < 0.5}
    log("STEP 0 summary:", S["uninformative"], S["like_for_like_warnings"])
    if step0_only:
        json.dump(S, open(os.path.join(OUT, "step0.json"), "w"), indent=1, default=str)
        return

    # other positive controls (not part of the gate)
    for gene, drug, b in (("MET", "cabozantinib", "HTS002"), ("EGFR", "erlotinib", "HTS002")):
        P, U = drug_panel([(drug, b)], 1, amp(gene))
        r, _ = test(P, rank_normal(U.iloc[:, 0].values), f"other positive control {gene} with {drug} ({b})", "other positive control")
    mdm2_int = amp("MDM2")
    mdm2_int = mdm2_int[[i for i in mdm2_int.index if i in intact53.index and intact53[i]]]
    P, U = drug_panel([("idasanutlin", "MTS010")], 1, mdm2_int)
    test(P, rank_normal(U.iloc[:, 0].values), "other positive control MDM2 with idasanutlin (MTS010), TP53-intact lines", "other positive control")

    # ================================================================== H1
    log("\n================ H1 ================")
    yV = composite(UV)
    rH1 = fit(yV, PV.x, PV.lin)
    okc, worst_d, worst_hi = cond_c(yV, PV.x, PV.lin)
    # rule (b): random composites
    pool = sorted(d for d in pass_hts if not (targets.get(d, set()) & {"PDGFRA", "PDGFRB", "KIT"}) and d not in {m for m, _ in SET_M})
    S["random_pool"] = len(pool)
    R = PV.mean(drugs_df([(d, "HTS002") for d in pool]))
    RS = scores(R).values
    rng = np.random.default_rng(26)
    dr = np.empty(2000)
    for j in range(2000):
        cols = rng.choice(len(pool), size=6, replace=False)
        sub = RS[:, cols]
        c = np.nanmean(np.where(np.isnan(sub), np.nan, sub), axis=1)
        m = (~np.isnan(sub)).sum(axis=1) >= 3
        yy = rescale(c[m])
        dr[j] = fit(yy, PV.x[m], PV.lin[m])["d"]
    nb = int((dr <= rH1["d"]).sum())
    condb = nb < 100
    # with MG-63
    PW, UW = drug_panel(SET_S, 3, E4, mg63=True)
    yW = composite(UW)
    rW = fit(yW, PW.x, PW.lin)
    if not gate_pass:
        vH1 = "Assay failed"
    elif cond_a(rH1) and condb and okc:
        vH1 = "Supported"
    elif rH1["lo"] > D_MIN and rW["lo"] > D_MIN:
        vH1 = "Refuted"
    else:
        vH1 = "Inconclusive"
    why = []
    if cond_a(rH1) and not condb:
        why.append("not beyond what random drug sets show in these lines")
    if cond_a(rH1) and not okc:
        why.append("does not hold when one exposed line is left out")
    rec("H1 set S composite, without MG-63 (verdict)", "H1", rH1, PV.n1, verdict=vH1, cond_a=cond_a(rH1), random_at_or_below=nb,
        cond_b=condb, cond_c=okc, leave_one_out_worst_d=worst_d, leave_one_out_worst_hi80=worst_hi)
    rec("H1 set S composite, with MG-63", "H1 (beside)", rW, PW.n1)
    S["H1"] = {"verdict": vH1, "d": rH1["d"], "lo": rH1["lo"], "hi": rH1["hi"], "p": rH1["p"], "units": PV.n, "exposed": PV.n1,
               "cond_a": cond_a(rH1), "random_composites_at_or_below": nb, "random_d_percentiles": {q: float(np.percentile(dr, q)) for q in (5, 25, 50, 75, 95)},
               "cond_b": condb, "cond_c": okc, "loo_worst_d": worst_d, "loo_worst_hi80": worst_hi, "reasons": why,
               "with_MG63": {"d": rW["d"], "lo": rW["lo"], "hi": rW["hi"], "units": PW.n, "exposed": PW.n1}, "underpowered": PV.n1 < 10}
    log("H1:", json.dumps(S["H1"], default=float))

    # negative controls: other amplicons, same drugs
    excl4 = set(E4.index[E4]) | {MG63}
    univ4 = set(E4.index)
    neg = {}
    for gene in ("CCNE1", "KLF5", "NKX2-1"):
        P, U = drug_panel(SET_S, 3, amp(gene), extra_excl=excl4, universe=univ4)
        r, _ = test(P, composite(U), f"negative control: {gene} amplified with set S composite", "negative control (amplicon)")
        neg[gene] = cond_a(r)
    S["negative_amplicons_detected"] = neg

    # single drugs, with the reference distribution
    def ref_ds(P, batch, names):
        Rr = P.mean(drugs_df([(d, batch) for d in names]))
        out = {}
        for d in names:
            yv = rank_normal(Rr[f"{d}|{batch}"].values)
            m = ~np.isnan(yv)
            out[d] = fit(yv[m], P.x[m], P.lin[m])["d"]
        return pd.Series(out).dropna()

    refV = {"HTS002": ref_ds(PV, "HTS002", pass_hts), "MTS010": ref_ds(PV, "MTS010", pass_mts)}
    single = {}
    for d, b in SET_S:
        yv = rank_normal(UV[f"{d}|{b}"].values)
        m = ~np.isnan(yv)
        r = fit(yv[m], PV.x[m], PV.lin[m])
        others = refV[b].drop(d, errors="ignore")
        pct = float((others <= r["d"]).mean() * 100)
        rec(f"single drug {d} ({b}), verdict panel", "set S drug alone", r, int(PV.x[m].sum()), percentile_in_reference=pct, reference_n=len(others))
        single[d] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "percentile": pct, "exposed": int(PV.x[m].sum()), "units": int(m.sum())}
    S["set_S_single"] = single

    # ================================================================== H1 robustness
    log("\n---- H1 robustness")
    rob = {}

    def rob_row(label, P, y, adjust="lineage"):
        m = ~np.isnan(y)
        if adjust == "lineage":
            r = fit(y[m], P.x[m], P.lin[m])
        elif adjust == "none":
            r = fit(y[m], P.x[m], np.zeros(m.sum()))
        else:
            r = fit(y[m], P.x[m], P.dis[m])
        rec(f"H1 robustness: {label}", "H1 robustness", r, int(P.x[m].sum()))
        rob[label] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": int(m.sum()), "exposed": int(P.x[m].sum())}

    rob_row("raw AUC z-scores (cycle 10's scale)", PV, composite(UV, raw=True))
    rob["with MG-63"] = {"d": rW["d"], "lo": rW["lo"], "hi": rW["hi"], "units": PW.n, "exposed": PW.n1}
    P, U = drug_panel(SET_S, 3, E4, extra_excl={h1703})
    rob_row("without NCI-H1703", P, composite(U))
    on = set(model.index[(ex["PDGFRA"] >= RNA_ON) | (ex["KIT"] >= RNA_ON)])
    P, U = drug_panel(SET_S, 3, E4, universe=on)
    rob_row("only units with PDGFRA or KIT switched on", P, composite(U))
    P, U = drug_panel(SET_S, 3, exp4q12(rnamin=3.0))
    rob_row("RNA of at least 3", P, composite(U))
    P, U = drug_panel(SET_S, 3, exp4q12(cnmin=1.5))
    rob_row("copy number of at least 1.5", P, composite(U))
    P, U = drug_panel(SET_S, 3, exp4q12(need_rna=False))
    rob_row("amplified regardless of RNA", P, composite(U))
    # continuous PDGFRA copy number among units with PDGFRA switched on
    vu = pd.DataFrame({"y": yV, "lin": PV.lin}, index=PV.units)
    lc = PV.mean(pd.DataFrame({"l2": np.log2(cn["PDGFRA"].clip(lower=1e-3)), "rna": ex["PDGFRA"]}))
    sel = (lc["rna"] >= RNA_ON).values
    Pon = Panel(L, [i for i in PV.lines if PV.uid[i] in set(np.array(PV.units)[sel])], E4.reindex(PV.lines).astype(float))
    Uon = Pon.mean(drugs_df(SET_S))
    lc2 = Pon.mean(pd.DataFrame({"l2": np.log2(cn["PDGFRA"].clip(lower=1e-3))}))["l2"].values
    yon = composite(Uon)
    r = fit(yon, lc2, Pon.lin)
    rec("H1 robustness: PDGFRA copy number continuous (per doubling), units with PDGFRA switched on", "H1 robustness", r, None)
    rob["PDGFRA copy number continuous, per doubling"] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": Pon.n}
    P, U = drug_panel(SET_S[:4], 2, EP)
    rob_row("target-matched (PDGFRA-exposed; imatinib, crenolanib, CP-673451, quizartinib)", P, composite(U))
    P, U = drug_panel([SET_S[0], SET_S[1], SET_S[5]], 2, E4)
    rob_row("three tightly measured drugs (imatinib, crenolanib, pexidartinib)", P, composite(U))
    rob_row("no lineage adjustment", PV, yV, adjust="none")
    rob_row("adjusted for cancer type instead of lineage", PV, yV, adjust="disease")
    P, U = drug_panel(SET_S, 3, E4, universe=set(model.index[lineage != "Lung"]))
    rob_row("lung lines left out", P, composite(U))
    P, U = drug_panel(SET_S, 3, E4, universe=set(model.index[lineage != "CNS/Brain"]))
    rob_row("brain lines left out", P, composite(U))
    # permutation p-value
    rng = np.random.default_rng(2603)
    order = sorted(np.unique(PV.lin))
    idx = {l: np.where(PV.lin == l)[0] for l in order}
    dp = np.empty(10000)
    for j in range(10000):
        xp = PV.x.copy()
        for l in order:
            xp[idx[l]] = PV.x[idx[l]][rng.permutation(len(idx[l]))]
        dp[j] = fit(yV, xp, PV.lin)["d"]
    perm_two = (int((np.abs(dp) >= abs(rH1["d"]) - 1e-12).sum()) + 1) / 10001
    perm_one = (int((dp <= rH1["d"] + 1e-12).sum()) + 1) / 10001
    rob["permutation p (within lineage, 10,000)"] = {"two_sided": perm_two, "one_sided_more_sensitive": perm_one}
    rec("H1 robustness: permutation p within lineage", "H1 robustness", {"p": perm_two}, PV.n1, p_one_sided=perm_one)
    S["H1_robustness"] = rob
    for k_, v_ in rob.items():
        log(" ", k_, {kk: round(vv, 3) if isinstance(vv, float) else vv for kk, vv in v_.items()})

    # ================================================================== secondaries (Holm across six)
    log("\n---- secondaries")
    sec = []
    PM, UM = drug_panel(SET_M, 4, E4)
    yM = composite(UM)
    r1 = fit(yM, PM.x, PM.lin)
    sec.append((SECONDARY_NAMES[0], r1, PM.n, PM.n1))
    PMw, UMw = drug_panel(SET_M, 4, E4, mg63=True)
    r1w = fit(composite(UMw), PMw.x, PMw.lin)
    # 2 specificity contrast
    D6 = drugs_df(SET_S + [FRUQ])
    cnt = D6[[f"{d}|{b}" for d, b in SET_S]].notna().sum(axis=1)
    both = [i for i in cnt.index[(cnt >= 3) & D6[f"{FRUQ[0]}|{FRUQ[1]}"].notna()]]

    def spec_panel(mg63):
        lines = [i for i in both if i in E4.index and i not in lesion and (mg63 or i != MG63)]
        P = Panel(L, lines, E4.reindex(lines).astype(float))
        U = P.mean(D6)
        cs = composite(U[[f"{d}|{b}" for d, b in SET_S]])
        fq = rescale(rank_normal(U[f"{FRUQ[0]}|{FRUQ[1]}"].values))
        return P, cs, fq

    P2, cs2, fq2 = spec_panel(False)
    r2 = fit(cs2 - fq2, P2.x, P2.lin)
    sec.append((SECONDARY_NAMES[1], r2, P2.n, P2.n1))
    rfq = fit(fq2, P2.x, P2.lin)
    rcs = fit(cs2, P2.x, P2.lin)
    P2w, cs2w, fq2w = spec_panel(True)
    r2w = fit(cs2w - fq2w, P2w.x, P2w.lin)
    # tivozanib (HTS002), lines of the main panel with a tivozanib HTS002 value
    Dt = drugs_df(SET_S + [TIVO])
    cntt = Dt[[f"{d}|{b}" for d, b in SET_S]].notna().sum(axis=1)
    tl = [i for i in cntt.index[(cntt >= 3) & Dt[f"{TIVO[0]}|{TIVO[1]}"].notna()] if i in E4.index and i not in lesion and i != MG63]
    Pt = Panel(L, tl, E4.reindex(tl).astype(float))
    rtv = fit(rank_normal(Pt.mean(Dt)[f"{TIVO[0]}|{TIVO[1]}"].values), Pt.x, Pt.lin)
    # 3 PDGFRA-exposed only, verdict panel lines
    P3 = Panel(L, PV.lines, EP.reindex(PV.lines).astype(float))
    r3 = fit(composite(P3.mean(drugs_df(SET_S))), P3.x, P3.lin)
    sec.append((SECONDARY_NAMES[2], r3, P3.n, P3.n1))
    # 4 low dose
    lf = L["lfc"]
    lowv = {}
    dose_info = {}
    for d, b in SET_S:
        ids = set(ti.loc[(ti["name"] == d) & (ti["screen_id"] == b), "broad_id"])
        cols = [c for c in lf.columns if c.split("::")[0] in ids and c.split("::")[2] == b]
        doses = sorted({float(c.split("::")[1]) for c in cols})
        low6 = doses[:6]
        dose_info[d] = {"ids": len(ids), "doses": len(doses), "low6": [round(v, 5) for v in low6]}
        M = pd.DataFrame({dv: lf[[c for c in cols if float(c.split("::")[1]) == dv]].median(axis=1) for dv in low6})
        M = M.groupby(level=0).median()
        lowv[f"{d}|{b}"] = M.mean(axis=1).where(M.notna().sum(axis=1) >= 5)
    LD = pd.DataFrame(lowv)
    cntl = LD.notna().sum(axis=1)
    ll = [i for i in PV.lines if i in cntl.index and cntl[i] >= 3]
    P4 = Panel(L, ll, E4.reindex(ll).astype(float))
    r4 = fit(composite(P4.mean(LD)), P4.x, P4.lin)
    sec.append((SECONDARY_NAMES[3], r4, P4.n, P4.n1))
    S["low_dose_doses"] = dose_info
    # 5 GDSC
    gd = L["gdsc"]
    GD = pd.DataFrame({f"{nm}": gd.loc[(ds, did)] for ds, did, nm in GDSC_S})

    def gdsc_panel(mg63, expo=E4):
        c = GD.notna().sum(axis=1)
        lines = [i for i in c.index[c >= 2] if i in expo.index and i not in lesion and (mg63 or i != MG63)]
        P = Panel(L, lines, expo.reindex(lines).astype(float))
        return P, P.mean(GD)

    P5, U5 = gdsc_panel(False)
    y5 = composite(U5)
    r5 = fit(y5, P5.x, P5.lin)
    sec.append((SECONDARY_NAMES[4], r5, P5.n, P5.n1))
    P5w, U5w = gdsc_panel(True)
    y5w = composite(U5w)
    r5w = fit(y5w, P5w.x, P5w.lin)
    gd_exposed = sorted(line_name(i) for i in P5w.lines if E4.get(i, False))
    S["gdsc_exposed_lines"] = gd_exposed
    S["gdsc_only_exposed_lines"] = sorted(line_name(i) for i in P5w.lines if E4.get(i, False) and i not in set(PW.lines))

    # 6 both laboratories, one value per line
    def both_labs(mg63):
        Pp, yp, Pg, yg = (PV, yV, P5, y5) if not mg63 else (PW, yW, P5w, y5w)
        vp = pd.Series(yp, index=Pp.units).reindex(Pp.uid.values)
        vp.index = Pp.lines
        vg = pd.Series(yg, index=Pg.units).reindex(Pg.uid.values)
        vg.index = Pg.lines
        dfl = pd.DataFrame({"p": vp, "g": vg})
        val = dfl.mean(axis=1)
        mem = np.where(dfl["p"].notna() & dfl["g"].notna(), "both", np.where(dfl["p"].notna(), "PRISM", "GDSC"))
        lines = list(dfl.index)
        P = Panel(L, lines, E4.reindex(lines).astype(float))
        U = P.mean(pd.DataFrame({"v": val}))
        memu = pd.Series(mem, index=lines).groupby(P.uid.values).agg(lambda s: "both" if (s == "both").any() or len(set(s)) > 1 else s.iloc[0]).reindex(P.units)
        y = rescale(U["v"].values)
        Z = pd.get_dummies(pd.DataFrame({"lin": P.lin, "mem": memu.values}), columns=["lin", "mem"], drop_first=True).astype(float).values
        Z = np.column_stack([np.ones(P.n), Z])
        return fit_general(y, P.x, Z), P

    r6, P6 = both_labs(False)
    sec.append((SECONDARY_NAMES[5], r6, P6.n, P6.n1))
    r6w, P6w = both_labs(True)
    padj = holm([s[1]["p"] for s in sec])
    S["secondaries"] = {}
    for (nm, r, n, n1), pa in zip(sec, padj):
        rec(f"secondary {nm}", "secondary (Holm across six)", r, n1, p_holm=pa)
        S["secondaries"][nm] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "p": r["p"], "p_holm": pa, "units": n, "exposed": n1,
                                "significant_after_correction": bool(pa < 0.05)}
        log(f"  {nm}: {n} units, {n1} exposed; d {r['d']:.2f} ({r['lo']:.2f} to {r['hi']:.2f}); p {r['p']:.3f}; Holm {pa:.3f}")
    for lab, r, P_ in (("secondary 1 set M, with MG-63", r1w, PMw), ("secondary 2 specificity contrast, with MG-63", r2w, P2w),
                       ("secondary 5 GDSC, with MG-63", r5w, P5w), ("secondary 6 both laboratories, with MG-63", r6w, P6w)):
        rec(lab, "secondary (beside)", r, P_.n1)
    rec("fruquintinib alone, specificity panel", "comparator V", rfq, P2.n1, detected=cond_a(rfq))
    rec("set S composite rebuilt on the specificity panel", "comparator V (beside)", rcs, P2.n1)
    rec("tivozanib (HTS002), main panel lines with a value", "comparator (no reading)", rtv, Pt.n1)
    S["fruquintinib"] = {"d": rfq["d"], "lo": rfq["lo"], "hi": rfq["hi"], "detected": cond_a(rfq), "units": P2.n, "exposed": P2.n1}
    S["set_S_on_specificity_panel"] = {"d": rcs["d"], "lo": rcs["lo"], "hi": rcs["hi"]}
    S["tivozanib"] = {"d": rtv["d"], "lo": rtv["lo"], "hi": rtv["hi"], "units": Pt.n, "exposed": Pt.n1}
    S["with_MG63_secondaries"] = {"set M": [r1w["d"], r1w["lo"], r1w["hi"], PMw.n, PMw.n1], "contrast": [r2w["d"], r2w["lo"], r2w["hi"], P2w.n, P2w.n1],
                                  "GDSC": [r5w["d"], r5w["lo"], r5w["hi"], P5w.n, P5w.n1], "both labs": [r6w["d"], r6w["lo"], r6w["hi"], P6w.n, P6w.n1]}

    # set M drugs alone on the set M panel, with percentiles
    refM = {"HTS002": ref_ds(PM, "HTS002", pass_hts), "MTS010": ref_ds(PM, "MTS010", pass_mts)}
    singleM = {}
    for d, b in SET_M:
        yv = rank_normal(UM[f"{d}|{b}"].values)
        m = ~np.isnan(yv)
        r = fit(yv[m], PM.x[m], PM.lin[m])
        pct = float((refM[b].drop(d, errors="ignore") <= r["d"]).mean() * 100)
        rec(f"single drug {d} ({b}), set M panel", "set M drug alone", r, int(PM.x[m].sum()), percentile_in_reference=pct)
        singleM[d] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "percentile": pct}
    S["set_M_single"] = singleM
    ref_rows = []
    for pname, ref in (("verdict panel", refV), ("set M panel", refM)):
        for b, s in ref.items():
            ref_rows.append({"panel": pname, "batch": b, "compounds": len(s), **{f"p{q}": float(np.percentile(s, q)) for q in (1, 5, 10, 25, 50, 75, 90, 95, 99)}})
    pd.DataFrame(ref_rows).round(4).to_csv(os.path.join(OUT, "reference_percentiles.csv"), index=False)

    # in-pathway control lines (drug-matched), rank among all lines for that drug
    inpath = []

    def rank_of(series, line):
        s = series.dropna()
        if line not in s.index:
            return None
        return int((s < s[line]).sum() + 1), int(len(s))

    sk = model.index[model["StrippedCellLineName"] == "SKNO1"]
    kas = model.index[model["StrippedCellLineName"] == "KASUMI1"]
    for lid, nm in ((sk[0] if len(sk) else None, "SKNO-1"),):
        rk = rank_of(prism("pexidartinib", "MTS010"), lid) if lid else None
        inpath.append({"line": nm, "lesion": "KIT p.N822K", "drug": "pexidartinib (PRISM MTS010)", "rank": rk})
    for lid, nm, les in ((kas[0] if len(kas) else None, "Kasumi-1", "KIT p.N822K"), (EOL1, "EOL-1", "FIP1L1::PDGFRA")):
        for ds, did, dn in GDSC_S:
            rk = rank_of(gd.loc[(ds, did)], lid) if lid else None
            inpath.append({"line": nm, "lesion": les, "drug": f"{dn} (GDSC)", "rank": rk})
    ba = sorted(L["bcrabl"])
    for lid in ba:
        rk = rank_of(gd.loc[("GDSC1", 34)], lid)
        if rk:
            inpath.append({"line": line_name(lid), "lesion": "BCR::ABL1", "drug": "imatinib (GDSC)", "rank": rk})
    S["in_pathway_controls"] = inpath
    # pairs the plan lists as "not matched" (no response expected; not failures), and the KIT p.D816V/N note
    S["in_pathway_not_matched"] = {
        "pairs": ["BCR::ABL1 lines with pexidartinib", "EOL-1 with pexidartinib", "BCR::ABL1 lines with masitinib", "BCR::ABL1 lines with amuvatinib"],
        "note": "Not matched: no response expected, not failures. Lines with KIT p.D816V or p.D816N, which resist imatinib-type compounds, are in none of the screens (as the plan states)."}
    log("in-pathway:", inpath)

    # ================================================================== H2
    log("\n================ H2 ================")
    rH2 = fit(yH2, PH2.x, PH2.lin)
    okc2, wd2, wh2 = cond_c(yH2, PH2.x, PH2.lin)
    # rule (b): other genes
    cnt_lines = d2.notna().sum(axis=0)
    pool_genes = list(cnt_lines.index[cnt_lines >= 600])
    S["h2_gene_pool"] = len(pool_genes)
    dg = {}
    for gname in pool_genes:
        s = d2[gname].dropna()
        lines = [i for i in s.index if i in EP.index and i not in lesion and i != MG63]
        P = Panel(L, lines, EP.reindex(lines).astype(float))
        yv = P.mean(d2[[gname]]).iloc[:, 0].values
        dg[gname] = fit(yv, P.x, P.lin)["d"]
    dg = pd.Series(dg)
    pd_name = [g for g in pool_genes if g.split(" (")[0] == "PDGFRA"][0]
    others = dg.drop(pd_name)
    share = float((others <= rH2["d"]).mean())
    condb2 = share < 0.05
    if not rgate_pass:
        vH2 = "Assay failed"
    elif cond_a(rH2) and condb2 and okc2:
        vH2 = "Supported"
    elif rH2["lo"] > D_MIN:
        vH2 = "Refuted"
    else:
        vH2 = "Inconclusive"
    why2 = []
    if cond_a(rH2) and not condb2:
        why2.append("not beyond what random genes show in these lines")
    if cond_a(rH2) and not okc2:
        why2.append("does not hold when one exposed line is left out")
    needed = pd.Series(yH2, index=PH2.units)
    n_need_exp = int(((needed <= -0.5) & (PH2.x == 1)).sum())
    n_need_oth = int(((needed <= -0.5) & (PH2.x == 0)).sum())
    rec("H2 PDGFRA RNAi dependency, PDGFRA-exposed units", "H2", rH2, PH2.n1, verdict=vH2, cond_a=cond_a(rH2), share_other_genes_at_or_below=share,
        cond_b=condb2, cond_c=okc2, exposed_at_or_below_minus_0_5=n_need_exp, others_at_or_below_minus_0_5=n_need_oth)
    S["H2"] = {"verdict": vH2, "d": rH2["d"], "lo": rH2["lo"], "hi": rH2["hi"], "p": rH2["p"], "raw_difference": rH2["beta"], "units": PH2.n,
               "exposed": PH2.n1, "cond_a": cond_a(rH2), "share_other_genes_at_or_below": share, "other_genes": len(others),
               "cond_b": condb2, "cond_c": okc2, "loo_worst_d": wd2, "loo_worst_hi80": wh2, "reasons": why2,
               "exposed_at_or_below_-0.5": n_need_exp, "others_at_or_below_-0.5": n_need_oth, "underpowered": PH2.n1 < 10,
               "exposed_median_score": float(np.median(yH2[PH2.x == 1])), "others_median_score": float(np.median(yH2[PH2.x == 0]))}
    log("H2:", json.dumps(S["H2"], default=float))
    # H2 robustness
    rob2 = {}
    P, y = rnai_panel("PDGFRA", EP, extra_excl={h1703})
    r = fit(y, P.x, P.lin)
    rob2["without NCI-H1703"] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": P.n, "exposed": P.n1}
    P, y = rnai_panel("PDGFRA", EP, universe=set(model.index[ex["PDGFRA"] >= RNA_ON]))
    r = fit(y, P.x, P.lin)
    rob2["only units with PDGFRA switched on"] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": P.n, "exposed": P.n1}
    r = fit(rank_normal(yH2), PH2.x, PH2.lin)
    rob2["rank-based normal scores"] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": PH2.n, "exposed": PH2.n1}
    for k_, v_ in rob2.items():
        rec(f"H2 robustness: {k_}", "H2 robustness", {"n": v_["units"], **v_}, v_["exposed"])
    S["H2_robustness"] = rob2
    # neighbour genes
    nb_ = {}
    for gene in ("CHIC2", "GSX2", "LNX1"):
        P, y = rnai_panel(gene, EP)
        r, _ = test(P, y, f"negative control (H2): {gene} dependency, PDGFRA-exposed units" + (" (weak control)" if gene == "LNX1" else ""), "negative control (neighbour gene)")
        nb_[gene] = {"detected": cond_a(r), "d": r["d"], "lo": r["lo"], "hi": r["hi"], "units": P.n, "exposed": P.n1}
    S["neighbour_genes"] = nb_
    # GSX2 RNA: share of all DepMap lines with RNA of at least 1, and among the H2 exposed lines (aggregate counts only)
    gall = ex["GSX2"].dropna()
    h2_exp_lines = [i for i in PH2.lines if PH2.x[PH2.units.index(PH2.uid[i])] == 1]
    gexp = ex.loc[[i for i in h2_exp_lines if i in ex.index], "GSX2"].dropna()
    S["GSX2_rna"] = {"all_lines": int(len(gall)), "all_lines_share_at_least_1": float((gall >= RNA_ON).mean()),
                     "h2_exposed_lines": int(len(gexp)), "h2_exposed_lines_at_least_1": int((gexp >= RNA_ON).sum())}
    # RNAi reagent check: KIT rank among all genes in Kasumi-1 and SKNO-1
    reag = {}
    for lid, nm in ((kas[0] if len(kas) else None, "Kasumi-1"), (sk[0] if len(sk) else None, "SKNO-1")):
        if lid in d2.index:
            col = d2.loc[lid].dropna()
            kit = [c for c in col.index if c.split(" (")[0] == "KIT"]
            if kit:
                reag[nm] = {"KIT_score": float(col[kit[0]]), "rank": int((col < col[kit[0]]).sum() + 1), "of": int(len(col))}
    S["rnai_reagent_check_KIT"] = reag
    # KIT-exposed units alone (counts only)
    EK = exp4q12(genes=("KIT",))
    S["KIT_exposed_counts"] = {"drug_panel": int(sum(EK.get(i, False) for i in PV.units)), "rnai_KIT": int(sum(EK.get(i, False) for i in set(d2g["KIT"].dropna().index) - lesion))}
    # growth-factor RNA in the exposed lines (summary only)
    gf = {}
    exl = [i for i in E4.index[E4] if i not in lesion]
    for gname in ("PDGFA", "PDGFB", "PDGFC", "PDGFD", "KITLG"):
        v = ex.loc[exl, gname].dropna()
        allv = ex.loc[E4.index, gname].dropna()
        gf[gname] = {"exposed_lines": int(len(v)), "median": float(v.median()), "min": float(v.min()), "max": float(v.max()),
                     "share_at_least_1": float((v >= 1).mean()), "all_lines_median": float(allv.median())}
    S["growth_factor_rna_exposed"] = gf
    # Sanger CRISPR: ranks of PDGFRA, KIT and the neighbours in the exposed Sanger-screened lines
    S["sanger_crispr"] = sanger_ranks(L, EP, lesion)
    # DepMap CRISPR (seen before the plan)
    cr = L["crispr"]
    dmc = {}
    for gene in ("PDGFRA", "KIT", "CHIC2", "GSX2", "LNX1"):
        if gene in cr:
            s = cr[gene].dropna()
            lines = [i for i in s.index if i in EP.index and i not in lesion and i != MG63]
            P = Panel(L, lines, EP.reindex(lines).astype(float))
            yv = P.mean(cr[[gene]]).iloc[:, 0].values
            r = fit(yv, P.x, P.lin)
            rec(f"DepMap CRISPR {gene} dependency, PDGFRA-exposed units (seen before the plan)", "descriptive", r, P.n1)
            dmc[gene] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "raw_difference": r["beta"], "units": P.n, "exposed": P.n1}
    S["depmap_crispr"] = dmc
    # cycle 8's earlier RNAi result for KIT amplification with PDGFRA dependency (read after the plan was committed)
    try:
        h8 = pd.read_csv(os.path.join(ROOT, "data", "engine", "cycle08", "hits.csv"))
        sel8 = h8[(h8.astype(str).apply(lambda c: c.str.contains("KIT")).any(axis=1)) & (h8.astype(str).apply(lambda c: c.str.fullmatch("PDGFRA")).any(axis=1))]
        S["cycle08_KIT_amp_PDGFRA_dep"] = json.loads(sel8.to_json(orient="records"))
    except Exception as e:                                       # noqa: BLE001
        S["cycle08_KIT_amp_PDGFRA_dep"] = f"not read: {e}"
    # CCNE1 amplification with adavosertib in GDSC2 (cycle 10's definition: CCNE1 copy number >= 2; lines, raw AUC)
    ccne = (cn["CCNE1"] >= 2.0)[cn["CCNE1"].notna()]
    s = gd.loc[("GDSC2", 1179)]
    idx = [i for i in s.index if i in ccne.index]
    r = fit(s.loc[idx].values, ccne.loc[idx].astype(float).values, lineage.loc[idx].values)
    rec("outside the question: CCNE1 amplified with adavosertib (GDSC2), cycle 10's definition, lines", "outside the question", r, int(ccne.loc[idx].sum()))
    S["ccne1_adavosertib_gdsc2"] = {"d": r["d"], "lo": r["lo"], "hi": r["hi"], "lines": len(idx), "amplified": int(ccne.loc[idx].sum())}

    # ================================================================== osteosarcoma table
    text = (model["OncotreePrimaryDisease"].fillna("") + " " + model["OncotreeSubtype"].fillna("")).str.lower()
    osteo = model.index[text.str.contains("osteosarcoma")]
    rankP = pd.Series(yW, index=PW.units).rank(method="average")
    rankG = pd.Series(y5w, index=P5w.units).rank(method="average")
    screens = {"PRISM HTS002": set(a.loc[a["screen_id"] == "HTS002", "depmap_id"]), "PRISM MTS010": set(a.loc[a["screen_id"] == "MTS010", "depmap_id"]),
               "GDSC": set(gd.index.get_level_values(2)), "RNAi": set(d2.index), "Sanger CRISPR": set(S["sanger_crispr"].get("_lines", []))}
    ot = []
    for i in sorted(osteo, key=lambda j: str(model.loc[j, "CellLineName"])):
        row = {"line": model.loc[i, "CellLineName"], "depmap_id": i}
        for gname in ("PDGFRA", "KIT", "KDR", "VEGFA"):
            row[f"{gname}_copy_number"] = cn.loc[i, gname]
            row[f"{gname}_rna"] = ex.loc[i, gname]
        for gname in ("PDGFA", "PDGFB", "PDGFC", "PDGFD", "KITLG"):
            row[f"{gname}_rna"] = ex.loc[i, gname]
        row["meets_definition"] = bool(E4.get(i, False)) if i in E4.index else None
        row["screens"] = "; ".join(k_ for k_, v_ in screens.items() if i in v_)
        u = PW.uid.get(i) if i in PW.uid.index else None
        row["PRISM_set_S_composite_rank_one_line_exploratory"] = f"{int(rankP[u])} of {PW.n} (1 = most sensitive)" if u is not None else ""
        u = P5w.uid.get(i) if i in P5w.uid.index else None
        row["GDSC_set_S_composite_rank_one_line_exploratory"] = f"{int(rankG[u])} of {P5w.n} (1 = most sensitive)" if u is not None else ""
        ot.append(row)
    S["sanger_crispr"].pop("_lines", None)
    pd.DataFrame(ot).round(3).to_csv(os.path.join(OUT, "osteosarcoma_lines.csv"), index=False)
    S["osteosarcoma_lines"] = {"n": len(ot), "meeting_definition": [r_["line"] for r_ in ot if r_["meets_definition"]]}

    # ================================================================== write
    S["deviations_found_by_script"] = dev
    S["gdsc_lines_mapped"] = L["gdsc_lines"]
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(OUT, "results.csv"), index=False, float_format="%.4f")
    json.dump(S, open(os.path.join(OUT, "summary.json"), "w"), indent=1, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else (bool(o) if isinstance(o, np.bool_) else str(o)))
    figure(S, os.path.join(FIG, "engine26_kinase_cells.svg"))
    log("written:", OUT)


def sanger_ranks(L, EP, lesion):
    model = L["model"]
    zpath = os.path.join(RAW, "Project_Score2_fitness_scores_Sanger_v2_Broad_21Q2_20240111.zip")
    member = "Project_Score_fitness_scores_Sanger_v2_Broad_21Q2_20240111/Project_score_combined_Sanger_v2_Broad_21Q2_fitness_scores_fold_change_values_20240111.tsv"
    sid = L["sid"]
    out = {}
    with zipfile.ZipFile(zpath) as z, z.open(member) as f:
        head = [next(f).decode().rstrip("\n").split("\t") for _ in range(4)]
        lab = {h[0]: h for h in head}
        mid, src, qc = lab["model_id"], lab["source"], lab["qc_pass"]
        cols = [j for j in range(1, len(mid)) if src[j] == "Sanger" and str(qc[j]).strip().lower() in ("true", "1")]
        mapped = {j: sid.get(mid[j]) for j in cols}
        lines = {j: m for j, m in mapped.items() if m is not None and m in EP.index and m not in lesion}
        exp_cols = [j for j, m in lines.items() if EP[m]]
        genes, vals = [], []
        for raw in f:
            p = raw.decode().rstrip("\n").split("\t")
            if p[0] in ("symbol", ""):
                continue
            genes.append(p[0])
            vals.append([float(p[j]) if p[j] not in ("", "NA", "nan") else np.nan for j in exp_cols])
    V = pd.DataFrame(vals, index=genes, columns=[lines[j] for j in exp_cols])
    out["sanger_screened_lines_with_exposure"] = len(set(lines.values()))
    out["_lines"] = sorted(set(lines.values()))
    for c in V.columns:
        col = V[c].dropna()
        out[model.loc[c, "CellLineName"]] = {g: {"rank": int((col < col[g]).sum() + 1), "of": int(len(col)), "fold_change": float(col[g])}
                                             for g in ("PDGFRA", "KIT", "CHIC2", "GSX2", "LNX1") if g in col.index}
    return out


# ====================================================================== figure
def figure(S, path):
    def row(label, d, lo, hi, colour):
        return (label, d, lo, hi, colour)

    grey, blue, gold, green = "#6a7384", "#1c5cab", "#9a6b00", "#2e7d4f"
    R = []
    nm = {"G1": "Gate G1: MET gain, crizotinib", "G2": "Gate G2: ERBB2 gain, lapatinib", "G3": "Gate G3: BRAF V600E, PLX-4720", "G4": "Gate G4: intact TP53, MDM2 blockers"}
    res = pd.read_csv(os.path.join(OUT, "results.csv"))
    for k, lab in nm.items():
        r = res[res["analysis"].str.startswith(k + " ")].iloc[0]
        R.append(row(lab + f" (n={int(r['exposed_units'])})", r["d"], r["lo95"], r["hi95"], grey))
    h = S["H1"]
    R.append(row(f"H1: set S compounds, 4q12 gain (n={h['exposed']})", h["d"], h["lo"], h["hi"], blue))
    w = h["with_MG63"]
    R.append(row(f"H1 with MG-63 (n={w['exposed']})", w["d"], w["lo"], w["hi"], blue))
    for nm_, lab in ((SECONDARY_NAMES[0], "Osteosarcoma-trial pills (set M)"), (SECONDARY_NAMES[4], "Second laboratory (GDSC)"), (SECONDARY_NAMES[3], "Set S at 1 uM and below")):
        s = S["secondaries"][nm_]
        R.append(row(f"{lab} (n={s['exposed']})", s["d"], s["lo"], s["hi"], gold))
    s2 = S["secondaries"][SECONDARY_NAMES[1]]
    R.append(row(f"Specificity: set S minus fruquintinib (n={s2['exposed']})", s2["d"], s2["lo"], s2["hi"], gold))
    h2 = S["H2"]
    R.append(row(f"H2: PDGFRA RNAi score, PDGFRA gain (n={h2['exposed']})", h2["d"], h2["lo"], h2["hi"], green))
    W, top, rh, left = 900, 50, 30, 360
    H = top + rh * len(R) + 84
    lo_, hi_ = -2.5, 1.0
    X = lambda v: left + (min(max(v, lo_), hi_) - lo_) / (hi_ - lo_) * (W - left - 40)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="system-ui, sans-serif" font-size="13" role="img" '
         f'aria-label="Lineage-adjusted difference between cell lines with and without the gene change, in standard deviations">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="24" font-weight="600" fill="#1d2430">Lines with the change minus lines without (per SD of the lineage-adjusted outcome, 95% CI)</text>']
    for v in (-2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1):
        s.append(f'<line x1="{X(v):.1f}" y1="{top - 8}" x2="{X(v):.1f}" y2="{H - 74}" stroke="{"#525b6b" if v == 0 else "#e2e5ea"}"/>')
        s.append(f'<text x="{X(v):.1f}" y="{H - 58}" text-anchor="middle" fill="#525b6b" font-size="12">{v:g}</text>')
    s.append(f'<line x1="{X(-0.2):.1f}" y1="{top - 8}" x2="{X(-0.2):.1f}" y2="{H - 74}" stroke="#b0b6c0" stroke-dasharray="4 3"/>')
    for i, (label, d, lo, hi, colour) in enumerate(R):
        y = top + rh * i + rh / 2
        s.append(f'<text x="16" y="{y + 4:.1f}" fill="#1d2430">{label}</text>')
        if not np.isnan(d):
            s.append(f'<line x1="{X(lo):.1f}" y1="{y:.1f}" x2="{X(hi):.1f}" y2="{y:.1f}" stroke="{colour}" stroke-width="2"/>')
            s.append(f'<circle cx="{X(d):.1f}" cy="{y:.1f}" r="5" fill="{colour}"/>')
    s.append(f'<text x="{W / 2:.0f}" y="{H - 34}" text-anchor="middle" fill="#525b6b" font-size="12">'
             f'Left of zero: more sensitive (drug rows) or lower RNAi score (H2). Dashed: -0.2. n = units with the change.</text>')
    s.append(f'<text x="{W / 2:.0f}" y="{H - 14}" text-anchor="middle" fill="#525b6b" font-size="12">'
             f'Cancer cell lines in a dish, mostly not osteosarcoma; the nine lines with the 4q12 gain are mostly lung and brain. No patient was studied.</text>')
    s.append("</svg>")
    open(path, "w").write("\n".join(s))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "fetch":
        subprocess.run([sys.executable, "-I", os.path.join(HERE, "engine_cycle26_fetch.py")] + sys.argv[2:], check=True)
    else:
        main(step0_only=len(sys.argv) > 1 and sys.argv[1] == "step0")
