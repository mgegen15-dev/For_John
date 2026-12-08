"""Cycle 24 power, stated before looking. No data are read.
One standard-normal measure, re-standardised within each simulated sample (as the plan does), unadjusted logistic model
by maximum likelihood (Newton), Wald 95% interval, cycle 15's verdict rule. Firth fallback on non-convergence/separation.
Also: the pre-specified meta-analysis with cycle 15's three MYC cohort estimates (results.csv), fixed effect."""
import math
import numpy as np

RUNS, SEED = 4000, 20261208
C15 = [(1.319, 0.720, 2.418), (1.866, 0.788, 4.421), (1.856, 0.870, 3.956)]   # data/engine/cycle15/results.csv, MYC RNA
c15 = [(math.log(o), (math.log(h) - math.log(l)) / 3.92) for o, l, h in C15]


def fit(x, y, firth=False):
    X = np.column_stack([np.ones_like(x), x]); b = np.zeros(2)
    for _ in range(200):
        p = 1 / (1 + np.exp(-X @ b)); W = p * (1 - p)
        H = X.T @ (X * W[:, None])
        try:
            Hi = np.linalg.inv(H)
        except np.linalg.LinAlgError:
            return None
        U = X.T @ (y - p)
        if firth:
            h = np.einsum("ij,jk,ik->i", X * W[:, None] ** 0.5, Hi, X * W[:, None] ** 0.5)
            U = X.T @ (y - p + h * (0.5 - p))
        step = Hi @ U
        b = b + np.clip(step, -5, 5)
        if np.max(np.abs(step)) < 1e-9:
            break
    else:
        return None
    if abs(b[1]) > 15:
        return None
    return b[1], math.sqrt(Hi[1, 1])


def one(n, poor, OR, rng):
    rate = poor / n
    a = math.log(rate / (1 - rate))
    while True:
        x = rng.standard_normal(n)
        y = (rng.random(n) < 1 / (1 + np.exp(-(a + math.log(OR) * x)))).astype(float)
        if 0 < y.sum() < n:
            break
    x = (x - x.mean()) / x.std(ddof=1)
    r = fit(x, y) or fit(x, y, firth=True)
    return r


def run(n, poor):
    print(f"\nn = {n}, expected poor responders = {poor}")
    print("true OR/SD | Supported | Refuted | Inconclusive | point estimate > 1 | median SE | meta lower limit > 1")
    for OR in (1.0, 1.3, 1.58, 2.0, 2.5, 3.2):
        rng = np.random.default_rng(SEED)
        sup = ref = gt1 = meta = 0; ses = []
        for _ in range(RUNS):
            b, se = one(n, poor, OR, rng)
            lo, hi = math.exp(b - 1.96 * se), math.exp(b + 1.96 * se)
            sup += (b > 0 and lo > 1); ref += hi < 1.5; gt1 += b > 0; ses.append(se)
            bs = [c[0] for c in c15] + [b]; ss = [c[1] for c in c15] + [se]
            w = [1 / s ** 2 for s in ss]; bf = sum(wi * bi for wi, bi in zip(w, bs)) / sum(w)
            meta += bf - 1.96 / math.sqrt(sum(w)) > 0
        print(f"{OR:>9} | {sup/RUNS:9.1%} | {ref/RUNS:7.1%} | {1-(sup+ref)/RUNS:12.1%} | {gt1/RUNS:18.1%} | {np.median(ses):9.3f} | {meta/RUNS:6.1%}")


run(18, 10)
run(21, 12)
# Threshold: the new-cohort odds ratio below which the fixed-effect meta-analysis interval would reach 1, at SE 0.50
w15 = sum(1 / s ** 2 for _, s in c15); b15 = sum(b / s ** 2 for b, s in c15) / w15
for se in (0.45, 0.50, 0.55):
    w = 1 / se ** 2; W = w15 + w
    thr = (1.96 * math.sqrt(W) - w15 * b15) / w
    print(f"\nSE {se}: cycle 15 weight {w15 / W:.0%}; meta lower limit stays above 1 unless the new OR is below {math.exp(thr):.2f}")
print(f"cycle 15 fixed effect from the three rounded cohort rows: OR {math.exp(b15):.3f}, SE {1/math.sqrt(w15):.4f}")
