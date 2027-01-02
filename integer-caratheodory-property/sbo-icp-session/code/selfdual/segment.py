"""B x [0,1], split at the extra coordinate with weight t: does B=D4 always have a saturated two-part split?"""
import sys,time,numpy as np
import split as dm; from split import *
rng=dm.rng
D4=[0,3,5,6,7,9,10,11,12,13,14]; F=D4+[S|16 for S in D4]; V,_=support(F,5); W=np.array([[S>>i&1 for i in range(4)] for S in D4])
t0=time.time(); st={}; ex=[]; best=None
while time.time()-t0<secs:
    if best and rng.random()<.7:
        p,t=best; p=np.clip(p+np.array([rng.gauss(0,.05) for _ in range(4)]),.01,.99); t=min(.98,max(.02,t+rng.gauss(0,.05)))
        if (SG[4]@p>(SG[4]@W.T).max(1)-1e-3).any(): continue
    else:
        w=np.array([rng.random()**4 for _ in D4]); p=(w/w.sum())@W; t=rng.uniform(.1,.9)
    r,i=split(V,5,np.append(p,t),4,30); st[r is None]=st.get(r is None,0)+1
    if r is None:
        r,i=split(V,5,np.append(p,t),4,300)
        if r is None: best=(p,t); ex.append((p.round(3).tolist(),round(t,3),sorted(set(i))))
print('two-part split of D4: fails?',st,len(ex),ex[:3],ex[-2:])
