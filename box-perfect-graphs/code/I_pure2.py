import sys, random, itertools
import numpy as np
from I_pure import *
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
found=0; tested=0
for it in range(N):
    k=random.choice([3,3,5]); n=random.randint(k+2,8)
    X=list(range(k)); others=list(range(k,n))
    T=[]
    for i in range(k):
        K=[i,(i+1)%k]
        if random.random()<0.75: K.append(random.choice(others))
        T.append(tuple(sorted(K)))
    allsets=[s for kk in (2,3) for s in itertools.combinations(range(n),kk)]
    T+= random.sample(allsets,random.randint(1,4))
    T=list(dict.fromkeys(T))
    if any(set(a)<set(b) for a in T for b in T): continue
    m=len(T)
    vecs=np.array([[1 if v in K else 0 for v in range(n)] for K in T])
    if np.linalg.matrix_rank(vecs)==m: continue
    if not positive_sol(vecs): continue
    if not bad(vecs,range(m)): continue
    tested+=1
    F=faces(vecs)
    if all(not bad(vecs,A) for A in F):
        found+=1
        print("PURE_COUNTEREX n=%d"%n, T, "rank",np.linalg.matrix_rank(vecs),flush=True)
print("tested",tested,"found",found)
