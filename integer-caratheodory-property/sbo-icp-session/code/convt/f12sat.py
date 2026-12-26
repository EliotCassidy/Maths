"""p=w/64 of F12 lies in a saturated simplex: exact certificate (random vertices of the fibre through LP, then exact solve + unimodularity)."""
import io,contextlib,random
with contextlib.redirect_stdout(io.StringIO()): import f12
from icheck import unimod,solve
import numpy as np
from scipy.optimize import linprog
Q=f12.Q; n=12; A=np.array([[b>>e&1 for b in Q] for e in range(n)]+[[1]*len(Q)],float); b=np.array(f12.W+[64],float); rnd=np.random.default_rng(1); good=0; tot=set()
for _ in range(400):
    r=linprog(rnd.normal(size=len(Q)),A_eq=A,b_eq=b,bounds=(0,None),method='highs-ds')
    if r.status: continue
    cols=tuple(Q[i] for i in range(len(Q)) if r.x[i]>1e-7)
    if cols in tot: continue
    tot.add(cols); s=solve(cols,f12.W,n)
    if s and min(s)>=0 and unimod(cols,n):
        good+=1
        if good==1: print('simplex',[[e for e in range(n) if c>>e&1] for c in cols],'weights/64',[str(x) for x in s])
print('distinct vertices of the fibre',len(tot),'saturated',good)
