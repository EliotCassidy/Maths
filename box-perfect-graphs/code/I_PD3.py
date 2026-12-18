"""Test (P_D''): non-simplicial weight<=3 instance => exists u with rank(F_u)=|D|-2 and d|_{D-u} bad."""
import sys, random, itertools
import numpy as np
from collections import Counter
from I_pure3 import bad
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
cnt=Counter()
for it in range(N):
    n=rng.randint(4,9)
    d=[rng.choice([1,1,2,3,-1,-1,-2,-3,4,-4]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
    if len(allv)<n: continue
    r=n-1
    for rep in range(10):
        m=rng.randint(r+1,min(len(allv),r+5))
        T=rng.sample(allv,m); vecs=np.array(T)
        if np.linalg.matrix_rank(vecs)<r: continue
        sol=np.linalg.lstsq(vecs.astype(float),np.ones(m),rcond=None)
        if np.linalg.norm(vecs@sol[0]-1)>1e-8: continue
        cnt['tested']+=1
        good=None
        for u in range(n):
            A=[i for i in range(m) if T[i][u]==0]
            if not A: continue
            du=[d[k] for k in range(n) if k!=u]
            if len(set(abs(x) for x in du))==1: continue
            if np.linalg.matrix_rank(vecs[A])==n-2: good=u;break
        if good is None:
            cnt['fail']+=1
            if cnt['fail']<=5: print("FAIL d=",d,[[k for k in range(n) if v[k]] for v in T])
print(cnt)
