"""Pure (P): T family of 2/3-subsets of [n] with chi(K) on a positive affine hyperplane.
If span(T) is non-regular and P=conv(T) not a simplex, is some proper face of P non-regular?
Face lattice via qhull (facets), recursively."""
import sys, random, itertools
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from k4f_lib import equimodular

def affine_coords(V):
    V=np.asarray(V,dtype=float)
    c=V.mean(0); D=V-c
    U,s,Wt=np.linalg.svd(D)
    r=int((s>1e-9).sum())
    return D@Wt[:r].T, r

def facets(idx, vecs):
    """facets of conv(vecs[idx]) as tuples of indices"""
    pts,r=affine_coords(vecs[list(idx)])
    if r==0: return []
    if r==1:
        # segment: endpoints
        o=np.argsort(pts[:,0]); return [(idx[o[0]],),(idx[o[-1]],)]
    if len(idx)==r+1:
        return [tuple(j for j in idx if j!=i) for i in idx]
    h=ConvexHull(pts)
    out=set()
    for eq in h.equations:
        vals=pts@eq[:-1]+eq[-1]
        out.add(tuple(idx[i] for i in range(len(idx)) if abs(vals[i])<1e-7))
    return list(out)

def bad(vecs,A):
    return len(A)>0 and not equimodular([list(vecs[i]) for i in A])

def has_bad_proper_face(vecs, top):
    seen=set(); stack=[top]
    while stack:
        f=stack.pop()
        for g in facets(f,vecs):
            if g in seen: continue
            seen.add(g)
            if bad(vecs,g): return g
            if len(g)>1: stack.append(g)
    return None

def positive_sol(vecs):
    m,n=vecs.shape
    res=linprog(c=[0]*n,A_eq=vecs,b_eq=[1]*m,bounds=[(1e-3,None)]*n,method='highs')
    return res.status==0

def gen(rng):
    k=rng.choice([3,3,5,5,7]); n=rng.randint(k+1,min(k+6,10))
    others=list(range(k,n))
    T=[]
    for i in range(k):
        K=[i,(i+1)%k]
        if others and rng.random()<0.75: K.append(rng.choice(others))
        T.append(tuple(sorted(K)))
    allsets=[s for kk in (2,3) for s in itertools.combinations(range(n),kk)]
    T+=rng.sample(allsets,rng.randint(1,6))
    T=list(dict.fromkeys(T))
    if any(set(a)<set(b) for a in T for b in T): return None
    return n,T

if __name__=="__main__":
    rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
    tested=0; found=0
    for it in range(N):
        g=gen(rng)
        if g is None: continue
        n,T=g; m=len(T)
        vecs=np.array([[1 if v in K else 0 for v in range(n)] for K in T])
        if np.linalg.matrix_rank(vecs)==m: continue
        if not positive_sol(vecs): continue
        if not bad(vecs,range(m)): continue
        tested+=1
        if has_bad_proper_face(vecs,tuple(range(m))) is None:
            found+=1; print("PURE_COUNTEREX",n,T,flush=True)
    print("tested",tested,"found",found)
