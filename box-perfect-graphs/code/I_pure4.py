"""(P) without the weight<=3 restriction: random 0/1 vectors (weights 2..5) on a positive hyperplane."""
import sys, random, itertools
import numpy as np
from I_pure3 import *
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); wmax=int(sys.argv[3])
tested=found=0
for it in range(N):
    n=rng.randint(4,8); m=rng.randint(n-1,n+3)
    T=list(dict.fromkeys(tuple(sorted(rng.sample(range(n),rng.randint(2,min(wmax,n-1))))) for _ in range(m)))
    if any(set(a)<set(b) for a in T for b in T): continue
    m=len(T)
    vecs=np.array([[1 if v in K else 0 for v in range(n)] for K in T])
    if np.linalg.matrix_rank(vecs)==m: continue
    if not positive_sol(vecs): continue
    if not bad(vecs,range(m)): continue
    tested+=1
    f=has_bad_proper_face(vecs,tuple(range(m)))
    if f is None:
        found+=1; print("COUNTEREX",n,T,flush=True)
print("tested",tested,"found",found)
