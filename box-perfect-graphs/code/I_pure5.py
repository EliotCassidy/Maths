import sys, random, itertools
import numpy as np
from I_pure3 import *
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); w=int(sys.argv[3])
tested=found=0
for it in range(N):
    n=rng.randint(w+2,9); m=rng.randint(n-2,n+3)
    allsets=list(itertools.combinations(range(n),w))
    T=rng.sample(allsets,min(m,len(allsets)))
    m=len(T)
    vecs=np.array([[1 if v in K else 0 for v in range(n)] for K in T])
    if np.linalg.matrix_rank(vecs)==m: continue
    if not bad(vecs,range(m)): continue
    tested+=1
    f=has_bad_proper_face(vecs,tuple(range(m)))
    if f is None:
        found+=1; print("COUNTEREX",n,T,flush=True)
print("tested",tested,"found",found)
