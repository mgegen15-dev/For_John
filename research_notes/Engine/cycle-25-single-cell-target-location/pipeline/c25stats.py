"""Engine cycle 25: the pooled effect, the ambient floor, the verdict classes and the control rules, exactly as
pre-registered. numpy / scipy only. Nothing here reads data; every function works on numbers handed to it."""
import numpy as np
from scipy import stats

ALPHA_PRIMARY = 0.025          # Bonferroni for two primary genes: 97.5% intervals
ALPHA_DESCRIPTIVE = 0.05       # descriptive genes: 95% intervals, uncorrected
MAINLY, DIRECTION_SHARE, MIN_PATIENTS = 1.0, 0.75, 8
FLOOR_LEVEL, FLOOR_FACTOR, FLOOR_P = 0.95, 2.0, 0.01          # ambient floor
C5_WITHIN, C5_MIN_GENES, C5_MEDIAN_WITHIN = 1.0, 8, 0.5         # negative control C5 (11 housekeeping genes)
C6_MIN_READS, C6_MIN_EXPECTED, C6_MIN_GENES = 100, 20.0, 200    # dynamic-range control C6: which genes, how many
C6_HIGH, C6_LOW, C6_SHARE = 2.0, -2.0, 0.75                     # C6: 99th percentile >= +2, 1st percentile <= -2

# Other limits of the pre-registration. The analysis script (written after the plan is committed) takes them from here.
SEED = 25
MIN_CELLS, MIN_CELLS_ENDOTHELIAL, MIN_READS = 50, 20, 10        # a compartment counts with 50 cells (20 endothelial); 10 reads
BOOTSTRAPS, THIN_READS = 500, 1000                              # within-patient variance; secondary analysis 5
C2_MEDIAN_BELOW = 0.02                                          # C2: median held-out share called malignant below 2%
C3_SHARE = 2.0 / 3.0                                            # C3: G > 0 in at least two-thirds of libraries
C3B_MAX_B, C3B_SHARE = 0.25, 0.80                               # C3b: b <= 0.25; in at least 80% of primary-set libraries
C4_HOLDS, C4_EXCLUDE, C4_SHARE = 0.10, 0.25, 0.75               # C4: ratio <= 0.10 holds; > 0.25 excludes; 75% of patients
C4_MIN_IMMUNE, C4_MIN_ENDOTHELIAL = 50, 20
LEAD2_MEAN, LEAD2_HI, LEAD2_FLOOR_LOW = -3.0, -1.0, 0.25        # pre-set reading for KDR (secondary analysis 2)
OTHER_COMPARISONS = {"mural": 1, "endothelial": 2, "myeloid": 3, "osteoclast": 4, "lymphoid": 5,
                     "fibroblast+mural": 6, "fibroblast+muscle": 7}


def rng_for(i, j, *extra):
    """The random generator of the statistics stage. i: row of the patient's first library in c25lib.SAMPLES;
    j: the gene's row in that library's gene list. Bootstrap of malignant cells against stromal fibroblasts: rng_for(i, j).
    Thinning of secondary analysis 5: rng_for(i, j, 5). Malignant cells against another compartment c:
    rng_for(i, j, 100 + OTHER_COMPARISONS[c])."""
    return np.random.default_rng([SEED, int(i), int(j)] + [int(x) for x in extra])


def log2_ratio(k_a, n_a, k_b, n_b):
    """log2 of (reads of the gene per read in compartment a) over (the same in compartment b), 0.5 added to each gene count."""
    return np.log2((k_a + 0.5) / n_a) - np.log2((k_b + 0.5) / n_b)


def poisson_var(k_a, k_b):
    """Approximate variance of the log2 ratio from counting noise alone."""
    return (1.0 / (k_a + 0.5) + 1.0 / (k_b + 0.5)) / np.log(2) ** 2


def pooled(y, v, alpha=ALPHA_PRIMARY):
    """Random-effects mean of per-patient values y with within-patient variances v.
    Between-patient variance: DerSimonian-Laird. Interval: Hartung-Knapp with t on k-1 degrees of freedom,
    never narrower than the ordinary random-effects interval's variance (truncated form)."""
    y, v = np.asarray(y, float), np.asarray(v, float)
    k = len(y)
    w = 1.0 / v
    mu_f = (w * y).sum() / w.sum()
    q = (w * (y - mu_f) ** 2).sum()
    c = w.sum() - (w ** 2).sum() / w.sum()
    tau2 = max(0.0, (q - (k - 1)) / c) if c > 0 else 0.0
    ws = 1.0 / (v + tau2)
    mu = (ws * y).sum() / ws.sum()
    var_hk = (ws * (y - mu) ** 2).sum() / ((k - 1) * ws.sum())
    var = max(var_hk, 1.0 / ws.sum())
    half = stats.t.ppf(1 - alpha / 2, k - 1) * np.sqrt(var)
    return dict(k=k, mean=float(mu), lo=float(mu - half), hi=float(mu + half), tau=float(np.sqrt(tau2)),
                share_positive=float((y > 0).mean()), share_negative=float((y < 0).mean()))


# ---- ambient floor ----------------------------------------------------------------------------------------------

def poisson_upper(k, level=FLOOR_LEVEL):
    """Upper one-sided Poisson limit for an observed count k: half the `level` quantile of the chi-squared
    distribution with 2(k + 1) degrees of freedom (2.996 for k = 0 at 95%)."""
    return float(stats.chi2.ppf(level, 2 * (float(k) + 1)) / 2)


def contamination_share(floor_counts, n_comp, floor_file_shares):
    """rho for one compartment of one library. floor_counts: reads of each floor gene in the compartment;
    n_comp: all reads in the compartment; floor_file_shares: each floor gene's share of all reads in the whole file.
    rho_f = (upper Poisson limit of the count / n_comp) / file share. rho = the LARGER of the available values, capped
    at 1. A floor gene with no read in the whole file gives no value; if none is available, rho = 1."""
    vals = [(poisson_upper(k) / n_comp) / s for k, s in zip(floor_counts, floor_file_shares) if s > 0]
    return float(min(1.0, max(vals))) if vals else 1.0


def ambient_expected(rho, n_comp, gene_file_share):
    """lambda: the ambient-expected count of a gene in one compartment of one library. For a patient with more than
    one library, lambda is computed per library and summed."""
    return float(rho * n_comp * gene_file_share)


def above_floor(k, lam):
    """A gene is above the ambient floor in a compartment if k >= 2 * lambda and P(X >= k | Poisson(lambda)) < 0.01."""
    return bool(k >= FLOOR_FACTOR * lam and stats.poisson.sf(k - 1, lam) < FLOOR_P)


# ---- classes and verdicts ---------------------------------------------------------------------------------------

def verdict_class(p, floor_mal=1.0, floor_fib=1.0, floor_both=1.0, c6_pass=True):
    """The four classes of the pre-registration, from the output of pooled().
    floor_mal, floor_fib, floor_both: share of measurable patients with the gene above the ambient floor in malignant
    cells, in stromal fibroblasts, and in both. c6_pass: the dynamic-range control; if it fails no gene is classed
    "both". The defaults describe the best case (used only by the power simulation)."""
    if p["k"] < MIN_PATIENTS:
        return "undetermined"
    if p["mean"] >= MAINLY and p["lo"] > 0 and p["share_positive"] >= DIRECTION_SHARE and floor_mal >= DIRECTION_SHARE:
        return "mainly tumour cells"
    if p["mean"] <= -MAINLY and p["hi"] < 0 and p["share_negative"] >= DIRECTION_SHARE and floor_fib >= DIRECTION_SHARE:
        return "mainly stromal fibroblasts"
    if p["lo"] > -MAINLY and p["hi"] < MAINLY and floor_both >= DIRECTION_SHARE and c6_pass:
        return "both"
    return "undetermined"


def hypothesis_verdict(cls, uninformative, c5_pass, c7_pass):
    """Supported / Refuted / Inconclusive for a primary gene. cls: its class (None if the cycle is uninformative).
    A failed C5 or an uninformative cycle caps the verdict at Inconclusive. "both" counts as Refuted only if the
    positive control C7 passed."""
    if uninformative or not c5_pass:
        return "Inconclusive"
    if cls == "mainly tumour cells":
        return "Supported"
    if cls == "mainly stromal fibroblasts":
        return "Refuted"
    if cls == "both":
        return "Refuted" if c7_pass else "Inconclusive"
    return "Inconclusive"


# ---- control rules ----------------------------------------------------------------------------------------------

def c5_passes(pooled_means):
    """Negative control C5: at least 8 of the 11 pooled means within +-1, and their median within +-0.5."""
    m = np.asarray(pooled_means, float)
    return bool((np.abs(m) <= C5_WITHIN).sum() >= C5_MIN_GENES and abs(float(np.median(m))) <= C5_MEDIAN_WITHIN)


def c6_gene_mask(k_mal, k_fib, n_mal, n_fib):
    """Genes that enter the dynamic-range control C6 for one patient: at least 100 reads in the two compartments
    together, and at least 20 reads expected in each compartment if the gene had the same share of reads in both
    (so that counting noise alone cannot give a 4-fold ratio). The caller removes the panel and floor genes."""
    tot = np.asarray(k_mal, float) + np.asarray(k_fib, float)
    small = min(n_mal, n_fib) / float(n_mal + n_fib)
    return (tot >= C6_MIN_READS) & (tot * small >= C6_MIN_EXPECTED)


def c6_patient(l_values):
    """C6 for one patient: (number of genes, 1st, 50th and 99th percentile of L, evaluable, holds).
    Evaluable with at least 200 genes. Holds if the 99th percentile is +2 or higher and the 1st is -2 or lower."""
    v = np.asarray(l_values, float)
    if len(v) < C6_MIN_GENES:
        return len(v), None, None, None, False, False
    p1, p50, p99 = (float(x) for x in np.percentile(v, [1, 50, 99]))
    return len(v), p1, p50, p99, True, bool(p99 >= C6_HIGH and p1 <= C6_LOW)


def c6_passes(holds, evaluable):
    """C6 passes if it holds in at least 75% of the evaluable patients, and at least 8 patients are evaluable."""
    holds, evaluable = np.asarray(holds, bool), np.asarray(evaluable, bool)
    n = int(evaluable.sum())
    return bool(n >= MIN_PATIENTS and (holds & evaluable).sum() >= C6_SHARE * n)
