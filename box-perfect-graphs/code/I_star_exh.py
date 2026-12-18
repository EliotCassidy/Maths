"""Exhaustive check of (*) for |Q| = |D| (basis + one), M_d in {{1,2},{1,2,3}}, n<=7, with/without hyperplane cond."""
import sys, itertools
import numpy as np
from collections import Counter
from I_star import check
n=int(sys.argv[1]); cnt=Counter()
seen=set()
for d in itertools.product([1,-1,2,-2,3,-3],repeat=n):
    mags=set(abs(x) for x in d)
    if mags not in ({1,2},{1,2,3}): continue
    key=tuple(sorted(d)); 
    if key in seen: continue
    seen.add(key)
    # also identify d with -d
    if tuple(sorted(-x for x in d)) in seen and tuple(sorted(-x for x in d))!=key: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
    if len(allv)<n: continue
    A=np.array(allv,dtype=float)
    if np.linalg.matrix_rank(A)<n-1: continue
    for T in itertools.combinations(range(len(allv)),n):
        V=A[list(T)]
        if np.linalg.matrix_rank(V)<n-1: continue
        sol=np.linalg.lstsq(V,np.ones(n),rcond=None)
        hyp=bool(np.linalg.norm(V@sol[0]-1)<1e-8)
        cnt['tested',hyp]+=1
        if check(n,d,[allv[i] for i in T]) is None:
            cnt['fail',hyp]+=1
            if cnt['fail',hyp]<=3: print("FAIL hyp",hyp,d,[[k for k in range(n) if allv[i][k]] for i in T],flush=True)
print(n,dict(cnt))
