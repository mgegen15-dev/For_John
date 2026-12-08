"""Engine cycle 23 power check, written before any copy-number value was compared with response.
Two cohorts as in the plan: Leiden n=30 (13 poor), Munich n=36 (18 poor); 66 patients, 31 poor.
Predictor per SD, standardised within each cohort; logistic model with a cohort term (Newton-Raphson, Wald 95% CI).
Power = share of 4000 seeded runs (seed 23) in which the whole 95% CI is above 1 ("Supported").
Scenarios: normal predictor; skewed predictor (log-normal, standardised: a tail of deep losses);
'flat arrays': a share of arrays carries no tumour signal (their measured value is noise unrelated to truth);
sensitivity set without the 11 Leiden patients also in GSE21257 (Leiden 19 with 8 poor)."""
import math
import numpy as np
from scipy import stats
rng = np.random.default_rng(23)

def fit(x, c, y):
    X = np.column_stack([np.ones(len(x)), c, x]); b = np.zeros(3)
    for _ in range(60):
        p = 1 / (1 + np.exp(-X @ b)); H = X.T @ (X * (p * (1 - p))[:, None])
        try:
            st = np.linalg.solve(H, X.T @ (y - p))
        except np.linalg.LinAlgError:
            return None
        b += st
        if np.max(np.abs(st)) < 1e-8:
            break
        if np.max(np.abs(b)) > 30:
            return None
    try:
        se = math.sqrt(np.linalg.inv(H)[2, 2])
    except np.linalg.LinAlgError:
        return None
    return b[2], se

def zs(v):
    return (v - v.mean()) / v.std(ddof=1)

def sim(OR, cohorts=((30, 13), (36, 18)), R=4000, skew=False, flat=0.0):
    hit = 0; refuted = 0; done = 0
    for _ in range(R):
        xs, cs, ys = [], [], []
        for k, (n, ev) in enumerate(cohorts):
            x = rng.standard_normal(n)
            if skew:
                x = zs(np.exp(0.8 * x))
            a = math.log(ev / (n - ev))
            y = (rng.random(n) < 1 / (1 + np.exp(-(a + math.log(OR) * x)))).astype(float)
            xm = x.copy()
            if flat > 0 and k == 1:
                m = rng.random(n) < flat
                xm[m] = rng.standard_normal(m.sum()) * 0.3
            xs.append(zs(xm)); cs.append(np.full(n, k)); ys.append(y)
        r = fit(np.concatenate(xs), np.concatenate(cs).astype(float), np.concatenate(ys))
        if r is None:
            continue
        done += 1
        b, se = r
        if b - 1.96 * se > 0:
            hit += 1
        if math.exp(b + 1.96 * se) < 1.5:
            refuted += 1
    return hit / R, refuted / R

print("True OR per SD | Supported: normal | skewed | half of Munich arrays flat | without GSE21257 overlap (55 pts) | Refuted if no effect")
for OR in (1.0, 1.29, 1.5, 1.75, 2.0, 2.56):
    a = sim(OR); b = sim(OR, skew=True); c = sim(OR, flat=0.5); d = sim(OR, cohorts=((19, 8), (36, 18)))
    print(f"{OR:>5} | {a[0]:.2f} | {b[0]:.2f} | {c[0]:.2f} | {d[0]:.2f} | refuted {a[1]:.2f}")
