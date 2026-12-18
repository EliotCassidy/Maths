"""(P_D) weight<=3 with only FACETS required regular: non-simplex => some facet non-regular?"""
import sys, random, itertools
import numpy as np
from collections import Counter
from I_pure3 import facets, bad
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
cnt=Counter()
for it in range(N):
    n=rng.randint(4,9)
    d=[rng.choice([1,1,2,3,-1,-1,-2,-3,4,-4,5]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
    if len(allv)<n: continue
    for rep in range(10):
        m=rng.randint(n,min(len(allv),n+5))
        T=rng.sample(allv,m); V=np.array(T)
        if np.linalg.matrix_rank(V)<n-1: continue
        sol=np.linalg.lstsq(V.astype(float),np.ones(m),rcond=None)
        if np.linalg.norm(V@sol[0]-1)>1e-8: continue
        cnt['tested']+=1
        fs=facets(tuple(range(m)),V)
        if not any(bad(V,f) for f in fs):
            cnt['allfacetsgood']+=1
            print("ALLFACETSGOOD d=",d,[[k for k in range(n) if v[k]] for v in T])
print(cnt)
