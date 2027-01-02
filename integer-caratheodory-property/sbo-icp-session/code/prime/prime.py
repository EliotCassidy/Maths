"""Exact checks of the cover by simplices of index prime to p. Standard library only; shares no code with binary.cpp."""
import itertools, random
from collections import Counter
from fractions import Fraction as F

def solve(T,x):
    """coordinates of x in the rows of T and the determinant, or None"""
    n=len(T); M=[[F(T[j][i]) for j in range(n)]+[F(x[i])] for i in range(n)]; d=F(1)
    for c in range(n):
        q=next((i for i in range(c,n) if M[i][c]),None)
        if q is None: return None
        if q!=c: M[c],M[q]=M[q],M[c]; d=-d
        d*=M[c][c]; M[c]=[a/M[c][c] for a in M[c]]
        for i in range(n):
            if i!=c and M[i][c]: f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return [r[n] for r in M],abs(int(d))
def indices(V,x):
    """indices of all simplices of points of V that contain x, and whether x is on a proper face of one"""
    out=Counter(); tie=False
    for T in itertools.combinations(V,len(x)):
        r=solve(T,x)
        if r and min(r[0])>=0: out[r[1]]+=1; tie|=min(r[0])==0
    return out,tie
def idp(V,top):
    """decomposition in degrees 2..top for a full-dimensional 0/1 polytope, by facets"""
    n=len(V[0])-1; H=set()
    for I in itertools.combinations(V,n):
        h=[]
        for j in range(n+1):
            r=solve([tuple(v[:j]+v[j+1:]) for v in I],(0,)*n); m=[[v[k] for k in range(n+1) if k!=j] for v in I]; h.append((-1)**j*(signed(m)))
        if any(h):
            s=[sum(a*b for a,b in zip(h,v)) for v in V]
            if min(s)>=0: H.add(tuple(h))
            if max(s)<=0: H.add(tuple(-a for a in h))
    S=set(V)
    for k in range(2,top+1):
        S={tuple(a+b for a,b in zip(s,v)) for s in S for v in V}
        for q in itertools.product(range(k+1),repeat=n):
            q=q+(k,)
            if q not in S and all(sum(a*b for a,b in zip(h,q))>=0 for h in H): return False
    return True
def signed(M):
    M=[[F(a) for a in r] for r in M]; d=F(1); n=len(M)
    for c in range(n):
        q=next((i for i in range(c,n) if M[i][c]),None)
        if q is None: return 0
        if q!=c: M[c],M[q]=M[q],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            if M[i][c]: f=M[i][c]/M[c][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return int(d)
def points(masks,n): return [tuple(m>>i&1 for i in range(n))+(1,) for m in masks]
def rand(V,rng):
    w=[F(rng.randint(1,10**5)**2) for _ in V]; s=sum(w); return tuple(sum(a*v[i] for a,v in zip(w,V))/s for i in range(len(V[0])))
if __name__=="__main__":
    rng=random.Random(3); done=0; fail=0; ones=0
    while done<60:
        V=points(rng.sample(range(16),rng.randint(8,13)),4)
        if all(solve(T,V[0]) is None for T in itertools.combinations(V,5)) or not idp(V,3): continue
        done+=1
        for _ in range(3):
            I,_t=indices(V,rand(V,rng)); fail+=any(all(d%p==0 for d in I) for p in (2,3,5)); ones+=1 in I
    print("random 0/1 polytopes of dimension four with decomposition",done,"| points",3*done,"| no simplex of index prime to 2, 3 or 5:",fail,"| with index one:",ones)
    V=points((0,4,7,9,10,15,18,19,21,25),5); w=(6,5,4,4,4,10); I,t=indices(V,tuple(F(a,10) for a in w)); print("C10P at w/10, all simplices:",dict(sorted(I.items())),"| on a proper face:",t)
    c=0
    while c<3:
        r=[F(a,10)+F(rng.randint(-200,200),100000) for a in w[:5]]+[F(1)]; I,t=indices(V,tuple(r))
        if not t and I: c+=1; print("C10P near it, generic point:",dict(sorted(I.items())))
    V=points((0,3,5,6),3); print("M(K4) tetrahedron at its centre:",dict(indices(V,(F(1,2),)*3+(F(1),))[0]),"| decomposition:",idp(V,2))
