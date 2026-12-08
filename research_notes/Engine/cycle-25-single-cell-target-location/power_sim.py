"""Engine cycle 25: power stated before looking. Simulation only; no data are read.

For each number of measurable patients, true mean log2 ratio and between-patient spread, the share of 20,000 simulated
cycles that end in each verdict class under the pre-registered rule (c25stats.pooled and c25stats.verdict_class).
Within-patient standard errors are drawn between 0.2 and 0.8 log2 units.
This is the best case: every control passes, the ambient-floor conditions hold and no patient is lost.
Each row has its own random seed, [2525, patients, 100 x SD, 10 x mean + 100], so a row does not depend on the others.
Usage: python3 power_sim.py <folder holding c25stats.py>
"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else "pipeline")
import c25stats as S

REPS = 20000
classes = ["mainly tumour cells", "mainly stromal fibroblasts", "both", "undetermined"]
print("n | true mean | between-patient SD | " + " | ".join(classes))
for n in (8, 9, 10, 12, 16, 20, 24):
    for tau in (0.75, 1.5):
        for mu in (-1.5, 0.0, 0.5, 1.0, 1.5, 2.0, 3.0):
            rng = np.random.default_rng([2525, n, int(round(100 * tau)), int(round(10 * mu)) + 100])
            out = dict.fromkeys(classes, 0)
            for _ in range(REPS):
                se = rng.uniform(0.2, 0.8, n)
                y = mu + rng.normal(0, tau, n) + rng.normal(0, se)
                out[S.verdict_class(S.pooled(y, se ** 2))] += 1
            print(f"{n} | {mu:+.1f} | {tau} | " + " | ".join(f"{100 * out[c] / REPS:.0f}%" for c in classes), flush=True)
