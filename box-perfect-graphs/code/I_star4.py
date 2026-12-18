import sys, random, itertools
import numpy as np
from collections import Counter
from I_star import check
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
cnt=Counter()
for it in range(N):
    mags=rng.choice([[1,2,4],[1,3,5],[2,3,4],[1,2,5],[1,4,5],[2,3,5],[1,2,3,4],[1,2,3,5]])

    n=rng.randint(4,10)
    d=[rng.choice(mags)*rng.choice([1,-1]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(x*y for x,y in zip(v,d))==0]
    if len(allv)<n: continue
    for rep in range(15):
        m=rng.randint(n,min(len(allv),n+5))
        T=rng.sample(allv,m)
        V=np.array(T)
        if np.linalg.matrix_rank(V)<n-1: continue
        sol=np.linalg.lstsq(V.astype(float),np.ones(m),rcond=None)
        hyp=np.linalg.norm(V@sol[0]-1)<1e-8
        cnt['tested',hyp]+=1
        if check(n,d,T) is None:
            cnt['fail',hyp]+=1
            if cnt['fail',hyp]<=4: print("FAIL hyp=%s"%hyp,d,[[k for k in range(n) if v[k]] for v in T])
print(cnt)
