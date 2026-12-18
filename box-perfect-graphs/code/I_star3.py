import sys, random, itertools
import numpy as np
from collections import Counter
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
cnt=Counter(); shown=0
def works(n,d,T,u):
    V=np.array(T)
    du=[d[k] for k in range(n) if k!=u]
    if len(set(abs(x) for x in du))==1: return False
    A=[i for i in range(len(T)) if T[i][u]==0]
    return bool(A) and np.linalg.matrix_rank(V[A])==n-2
for it in range(N):
    a,b=rng.choice([(1,1),(1,2),(1,3),(2,3)])
    mags=[a,b,a+b]; n=rng.randint(4,9)
    d=[rng.choice(mags)*rng.choice([1,-1]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(x*y for x,y in zip(v,d))==0]
    if len(allv)<n: continue
    for rep in range(10):
        m=rng.randint(n,min(len(allv),n+4)); T=rng.sample(allv,m)
        if np.linalg.matrix_rank(np.array(T))<n-1: continue
        deg=[sum(v[k] for v in T) for k in range(n)]
        W=[u for u in range(n) if works(n,d,T,u)]
        cnt['tested']+=1
        if any(deg[u]==1 for u in W): cnt['deg1']+=1; continue
        mx=max(abs(x) for x in d)
        cnt['maxmag_works' if any(abs(d[u])==mx for u in W) else 'maxmag_no']+=1
        cnt['mindeg_works' if any(deg[u]==min(deg) for u in W) else 'mindeg_no']+=1
        if shown<6:
            shown+=1; print("d",d,"Q",[[k for k in range(n) if v[k]] for v in T],"deg",deg,"works",W)
print(cnt)
