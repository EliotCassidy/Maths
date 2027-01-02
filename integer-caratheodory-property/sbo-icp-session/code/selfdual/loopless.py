"""At failures of any coordinate: is there a feasible v without loops with sum |p-v| <= 2, or any v with sum <= 1?"""
import sys,time,numpy as np
import split as dm; from split import *
rng=dm.rng; n=ns[0]; t0=time.time(); c=dict(fail=0,near=0); pts=0; out=[]
while time.time()-t0<secs:
    M,F=rand(n)
    if len(F)<n+2: continue
    S=set(F); ll=[v for v in F if not any(v^(1<<i) in S for i in range(n))]
    if not ll: continue
    V,f=support(F,n)
    if np.linalg.matrix_rank(V-V[0])<n or not idp2(V,f,n): continue
    for _ in range(12):
        v=rng.choice(ll); w=np.array([rng.random()**4 for _ in F]); w/=w.sum(); p=w@V; pts+=1
        for e in range(n):
            if not .001<p[e]<.999 or split(V,n,p,e,20)[0] or split(V,n,p,e,200)[0]: continue
            dist=lambda u:sum(abs(p[i]-(u>>i&1)) for i in range(n)); c['fail']+=1
            k=min(dist(u) for u in ll)<=2+1e-9; c['near']+=k
            if not k: out.append((n,F,p.round(5).tolist(),e,round(min(map(dist,ll)),3)))
print(n,'points',pts,c,out[:2])
