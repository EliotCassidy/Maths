"""For (P_D) weight<=3 non-simplex instances: which simple faces are bad?
 type U : sets avoiding a coordinate set U (|U|<=2)
 type S : sets met by a partial transversal S (|S cap K|<=1 for all K), |S|<=3
"""
import sys, random, itertools
import numpy as np
from collections import Counter
from I_pure3 import has_bad_proper_face, bad
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
cnt=Counter()
for it in range(N):
    n=rng.randint(4,8)
    d=[rng.choice([1,1,2,3,-1,-1,-2,-3]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
    if len(allv)<n: continue
    r=n-1
    for rep in range(10):
        m=rng.randint(r+1,min(len(allv),r+4))
        T=rng.sample(allv,m); vecs=np.array(T)
        if np.linalg.matrix_rank(vecs)<r: continue
        sol=np.linalg.lstsq(vecs.astype(float),np.ones(m),rcond=None)
        if np.linalg.norm(vecs@sol[0]-1)>1e-8: continue
        cnt['tested']+=1
        sets=[frozenset(k for k in range(n) if v[k]) for v in T]
        okU=False
        for s in (1,):
            for U in itertools.combinations(range(n),s):
                A=[i for i in range(m) if not (sets[i]&set(U))]
                if 0<len(A)<m and bad(vecs,A): okU=True;break
            if okU: break
        okS=False
        for s in (1,2,3):
            for S in itertools.combinations(range(n),s):
                if any(len(sets[i]&set(S))>1 for i in range(m)): continue
                A=[i for i in range(m) if sets[i]&set(S)]
                if 0<len(A)<m and bad(vecs,A): okS=True;break
            if okS: break
        cnt[('U' if okU else '-')+('S' if okS else '-')]+=1
        if not okU and not okS and cnt['shown']<4:
            cnt['shown']+=1; print("neither: d=",d,[sorted(s) for s in sets])
print(cnt)
