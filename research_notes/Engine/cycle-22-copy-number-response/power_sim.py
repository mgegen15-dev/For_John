"""Engine cycle 22 power check, written before any outcome was compared with copy number.
Simulates n=50 tumours, about 21 poor responders, one predictor per SD, unadjusted logistic model (Newton-Raphson, Wald CI).
Power = share of 4000 seeded runs (seed 22) where the lower CI bound is above 1, at alpha 0.05/3 (98.33% CI) and 0.05 (95% CI).
"Skewed" uses a log-normal predictor, standardised, to mimic a few high-level amplifications."""
import numpy as np, math
from scipy import stats
rng=np.random.default_rng(22)
def fit(x,y):
    X=np.column_stack([np.ones(len(x)),x]); b=np.zeros(2)
    for _ in range(50):
        p=1/(1+np.exp(-X@b)); H=X.T@(X*(p*(1-p))[:,None])
        try: st=np.linalg.solve(H,X.T@(y-p))
        except np.linalg.LinAlgError: return None
        b+=st
        if np.max(np.abs(st))<1e-8: break
    se=math.sqrt(np.linalg.inv(H)[1,1]); return b[1],se
def sim(OR,alpha,n=50,ev=21,R=4000,skew=False):
    z=stats.norm.ppf(1-alpha/2); hit=0; lo95=0
    for _ in range(R):
        x=rng.standard_normal(n)
        if skew: x=np.exp(0.8*x); x=(x-x.mean())/x.std(ddof=1)
        # choose intercept so ~ev events expected; then condition on exactly ev events by sampling w/o replacement weighted? approximate: bernoulli
        a=math.log(ev/(n-ev)); p=1/(1+np.exp(-(a+math.log(OR)*x))); y=(rng.random(n)<p).astype(float)
        x=(x-x.mean())/x.std(ddof=1)
        r=fit(x,y)
        if r is None: continue
        b,se=r
        if b-z*se>0: hit+=1
    return hit/R
for OR in (1.3, 1.58, 2.0, 2.5, 2.8, 3.0, 3.2):
    print(OR, "power a=0.0167:", sim(OR,0.05/3), " a=0.05:", sim(OR,0.05), " skewed a=0.0167:", sim(OR,0.05/3,skew=True))
