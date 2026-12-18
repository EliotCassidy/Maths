"""(P_D): d full-support integer vector, not +-1 multiple.  Q = conv of a set of 0/1 vectors in d^perp spanning
d^perp (affine hull not through 0).  Counterexample = Q not a simplex and every proper face of Q spans a regular
subspace."""
import sys, random, itertools
import numpy as np
from I_pure3 import has_bad_proper_face, bad
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); wmax=int(sys.argv[3])
tested=found=0
for it in range(N):
    n=rng.randint(4,7)
    d=[rng.choice([1,1,2,3,-1,-1,-2,-3]) for _ in range(n)]
    if len(set(abs(x) for x in d))==1: continue
    allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=wmax and sum(a*b for a,b in zip(v,d))==0]
    if len(allv)<n: continue
    r=n-1
    for rep in range(20):
        m=rng.randint(r+1,min(len(allv),r+4))
        T=rng.sample(allv,m)
        vecs=np.array(T)
        if np.linalg.matrix_rank(vecs)<r: continue
        # affine hull not through 0: exists x with x.v=1 for all v
        sol=np.linalg.lstsq(vecs.astype(float),np.ones(m),rcond=None)
        if np.linalg.norm(vecs@sol[0]-1)>1e-8: continue
        # convex position automatic for 0/1
        tested+=1
        if has_bad_proper_face(vecs,tuple(range(m))) is None:
            found+=1; print("PD_COUNTEREX d=",d,"Q=",T,flush=True)
print("tested",tested,"found",found)
