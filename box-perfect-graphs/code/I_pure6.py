"""General integer vectors with constant coordinate sum (so they lie on a positive hyperplane)."""
import sys, random, itertools
import numpy as np
from I_pure3 import *
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); s=int(sys.argv[3]); emax=int(sys.argv[4])
tested=found=0
for it in range(N):
    n=rng.randint(3,7); m=rng.randint(n-1,n+3)
    T=set()
    for _ in range(m*5):
        v=[0]*n; left=s
        while left>0:
            i=rng.randrange(n)
            if v[i]<emax: v[i]+=1; left-=1
        T.add(tuple(v))
        if len(T)>=m: break
    T=list(T); m=len(T)
    vecs=np.array(T)
    # convex position check: each vector a vertex of conv (skip otherwise)
    if np.linalg.matrix_rank(vecs)==m: continue
    if not bad(vecs,range(m)): continue
    # vertices only
    from scipy.optimize import linprog
    ok=True
    for i in range(m):
        others=[j for j in range(m) if j!=i]
        r=linprog(c=[0]*len(others),A_eq=np.vstack([vecs[others].T,np.ones(len(others))]),b_eq=list(vecs[i])+[1],bounds=[(0,None)]*len(others),method='highs')
        if r.status==0: ok=False;break
    if not ok: continue
    tested+=1
    f=has_bad_proper_face(vecs,tuple(range(m)))
    if f is None:
        found+=1; print("COUNTEREX",T,flush=True)
print("tested",tested,"found",found)
