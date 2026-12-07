# Outcome-blind QC: reads only the data table and platform positions; never reads sample titles/descriptions.
import gzip, sys, numpy as np
mat, plat = sys.argv[1], sys.argv[2]
pos = {}
inrows=False;hdr=None
for line in open(plat,errors="replace"):
    if line.startswith("!platform_table_begin"): inrows=True; continue
    if line.startswith("!platform_table_end"): break
    if not inrows: continue
    f=line.rstrip("\n").split("\t")
    if hdr is None: hdr=f; continue
    r=dict(zip(hdr,f))
    if r["CONTROL_TYPE"]!="FALSE" or ":" not in r["CHROMOSOMAL_LOCATION"]: continue
    c,se=r["CHROMOSOMAL_LOCATION"].split(":"); s,e=map(int,se.split("-"))
    pos[r["ID"]]=(c,(s+e)//2)
ids=[];vals=[];cols=None;inside=False
with gzip.open(mat,"rt") as fh:
    for line in fh:
        if line.startswith("!series_matrix_table_begin"): inside=True; continue
        if line.startswith("!series_matrix_table_end"): break
        if not inside: continue
        f=line.rstrip("\n").split("\t")
        if cols is None: cols=[x.strip('"') for x in f[1:]]; continue
        ids.append(f[0].strip('"')); vals.append([float(x) if x not in ("","null","NA") else np.nan for x in f[1:]])
X=np.array(vals); print("matrix", X.shape, "NaN", int(np.isnan(X).sum()))
inpos=[i for i in ids if i in pos]; print("rows with hg19 position", len(inpos), "missing", [i for i in ids if i not in pos][:10])
chrom=np.array([pos.get(i,("NA",0))[0] for i in ids]); bp=np.array([pos.get(i,("NA",0))[1] for i in ids])
auto=np.isin(chrom,[f"chr{k}" for k in range(1,23)])
print("autosomal probes", auto.sum(), "X", (chrom=="chrX").sum(), "Y", (chrom=="chrY").sum())
med=np.nanmedian(X[auto],axis=0); mean=np.nanmean(X[auto],axis=0)
print("sample autosomal median: min %.3f median %.3f max %.3f" % (med.min(), np.median(med), med.max()))
print("sample autosomal mean:   min %.3f median %.3f max %.3f" % (mean.min(), np.median(mean), mean.max()))
# DLRS on autosomes, ordered by chrom/pos
dl=[]
order=np.lexsort((bp,chrom))
for j in range(X.shape[1]):
    d=[]
    for c in np.unique(chrom[auto]):
        m=order[chrom[order]==c]; v=X[m,j]; v=v[~np.isnan(v)]; d.extend(np.diff(v))
    d=np.array(d); q75,q25=np.percentile(d,[75,25]); dl.append((q75-q25)/1.349/np.sqrt(2))
dl=np.array(dl)
print("DLRS: min %.3f median %.3f max %.3f; >0.30: %d; >0.20: %d" % (dl.min(), np.median(dl), dl.max(), (dl>0.3).sum(), (dl>0.2).sum()))
Xc=X-med
W={"MYC":("chr8",128748315,128753680),"CCNE1":("chr19",30302805,30315224),"9p21 (CDKN2A-MTAP)":("chr9",21802635,21995323),"CDKN2A":("chr9",21967751,21995323),"MTAP":("chr9",21802635,21941114)}
for g,(c,s,e) in W.items():
    for fl in (500000,100000):
        m=(chrom==c)&(bp>=s-fl)&(bp<=e+fl)
        v=np.nanmedian(Xc[m],axis=0)
        print(f"{g} +/-{fl//1000}kb probes={m.sum()} median {np.median(v):.3f} SD {np.std(v,ddof=1):.3f} min {v.min():.3f} max {v.max():.3f} | >=1.0: {(v>=1).sum()} >=0.585: {(v>=0.585).sum()} < -0.621: {(v< -0.621).sum()} <= -1: {(v<=-1).sum()}")
np.save(sys.argv[3], dl)
