"""Anneal a point to make as many coordinates as possible fail. args: seed secs mode"""
import sys,time,numpy as np
import split as dm; from split import *
rng=dm.rng; mode=sys.argv[3]
D4=[0,3,5,6,7,9,10,11,12,13,14]
def isdelta(F):
    F=set(F)
    return all(any(X^(1<<x)^(1<<y if y!=x else 0) in F for y in range(8) if (X^Y)>>y&1) for X in F for Y in F for x in range(8) if (X^Y)>>x&1)
def family():
    if mode=='4': return 4,D4
    while True:
        n=int(mode); 
        # symmetric set families by size, or extensions with D4 as a minor
        if rng.random()<.4:
            ok={0,2,3}|{s for s in range(4,n+1) if rng.random()<.6}; F=[S for S in range(1<<n) if bin(S).count('1') in ok]
        else:
            M,F=rand(n); tw=rng.randrange(1<<n)
            if 0 not in F or any(1<<i in F for i in range(n)): continue
        if isdelta(F): return n,F
def score(V,n,p):
    bad=0; sh=0
    for e in range(n):
        t,i=split(V,n,p,e,25); bad+=t is None; sh+=(len(i) if t else 40)
    return bad,sh
t0=time.time(); best=(0,0); pts=0; fams=0; hist={}
secsx=float(sys.argv[2])
while time.time()-t0<secsx:
    n,F=family(); V,f=support(F,n)
    if np.linalg.matrix_rank(V-V[0])<n or not idp2(V,f,n): continue
    fams+=1; w=np.array([rng.random()**3 for _ in F]); w/=w.sum(); s=score(V,n,w@V); pts+=1
    for it in range(60):
        u=w.copy(); k=rng.randrange(len(F)); u[k]=abs(u[k]+rng.gauss(0,.12)); j=rng.randrange(len(F)); u[j]*=rng.random(); u/=u.sum()
        p=u@V
        if min(p.min(),1-p.max())<1e-4: continue
        r=score(V,n,p); pts+=1; hist[r[0]]=hist.get(r[0],0)+1
        if r>=s or rng.random()<.03: w,s=u,r
        if s>best: best=s; arg=(n,F,(w@V).round(6).tolist())
        if s[0]==n: print('ALL FAIL',n,F,(w@V).tolist(),flush=True); break
        if time.time()-t0>secsx: break
print('mode',mode,'families',fams,'points',pts,'failing coordinates histogram',dict(sorted(hist.items())),'best',best,arg if best[0] else '')
