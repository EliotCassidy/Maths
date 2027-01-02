"""Exact check of the theorem on one extra base. Follows its proof. Uses solve, signed, points, rand from ../prime/prime.py."""
import itertools, random, sys
from collections import Counter
from fractions import Fraction as F
from math import gcd
from multiprocessing import Pool
sys.path.insert(0,"../prime")
from prime import solve, signed, points, rand

dot=lambda a,b: sum(p*q for p,q in zip(a,b))
def facets(V):
    """primitive facet forms on Z^N, nonnegative on V"""
    n=len(V[0])-1; H=set()
    for I in itertools.combinations(V,n):
        h=[(-1)**j*signed([[v[k] for k in range(n+1) if k!=j] for v in I]) for j in range(n+1)]; g=gcd(*h)
        if not g: continue
        h=tuple(a//g for a in h); s=[dot(h,v) for v in V]
        if min(s)>=0: H.add(h)
        if max(s)<=0: H.add(tuple(-a for a in h))
    return sorted(H)
def follow(V,H,x,v):
    """data of the proof: (facet, height h, saturated simplex T with x-lam*v in it, height-one points, lam)"""
    lam=min(dot(g,x)/F(dot(g,v)) for g in H if dot(g,v)); y=tuple(a-lam*b for a,b in zip(x,v))
    g=next(g for g in H if dot(g,v) and dot(g,y)==0); W=[w for w in V if dot(g,w)==0]; U=[w for w in V if dot(g,w)==1]
    assert U, "no point of height one"
    for T in itertools.combinations(W,len(x)-1):
        r=solve(T+(U[0],),y)
        if r and r[1]==1 and min(r[0])>=0: return g,dot(g,v),T,U,lam,r[0][:-1]
    raise AssertionError("facet not covered")
def job(a):
    name,M,n,X,m=a; V=points(M,n); H=facets(V); rng=random.Random(str(M)); out=Counter()
    for x in X or [rand(V,rng) for _ in range(m)]:
        out["points"]+=1; direct=False
        for v in V:
            g,h,T,U,lam,mu=follow(V,H,x,v); s=T+(v,); r=solve(s,x); assert r[1]==h and min(r[0])>=0; out["chains"]+=1; out["height",h]+=1; direct|=h==1
            for u in U:
                assert solve(T+(u,),x)[1]==1      # T,u is a basis of the lattice, so at most N+1 points generate it
                if h==1 or u==v: continue
                a=solve(s,u)[0]; assert a[-1]==F(1,h)
                j=min((i for i in range(len(s)) if a[i]>0),key=lambda i:r[0][i]/a[i]); q=solve(s[:j]+s[j+1:]+(u,),x); assert min(q[0])>=0 and q[1]==a[j]*h
                direct|=q[1]==1; out["leaving index",q[1]]+=1
        out["points covered directly"]+=direct
    return out
def deep(V,w):
    """a demand far from the walls as a sum of at most N+1 points"""
    N=len(w); H=facets(V); best=None
    for v in V:
        g,h,T,U,lam,mu=follow(V,H,tuple(map(F,w)),v); s=T+(v,)
        for u in U:
            for c in range(h):
                r=solve(s,tuple(a-c*b for a,b in zip(w,u)))[0]
                if min(r)>=0 and all(t.denominator==1 for t in r):
                    m=Counter({p:int(t) for p,t in zip(s,r) if t}); m[u]+=c; m={p:t for p,t in m.items() if t}
                    assert tuple(sum(t*p[i] for p,t in m.items()) for i in range(N))==tuple(w); best=min(best or 99,len(m))
    return best
if __name__=="__main__":
    C=list(map(int,open("../prime/c10p.txt").read().split())); S=[list(map(int,l.split())) for l in open("../prime/sbo5.txt")]
    S=[M for M in S if 9<=len(M)<=13][::12]; bad=tuple(F(a,10) for a in (6,5,4,4,4))+(F(1),)
    A=[("C10P, uncovered point",C,5,[bad],0),("C10P, random points",C,5,None,8)]+[("SBO",M,5,None,2) for M in S]
    with Pool(4) as P: R=P.map(job,A,chunksize=1)
    tot={}
    for a,r in zip(A,R): tot.setdefault(a[0],Counter()).update(r)
    print("SBO polytopes",len(S))
    for k,c in tot.items(): print(k,dict(sorted(c.items(),key=str)))
    V=points(C,5); print("C10P, demands near 1000 times the uncovered point, number of bases:",sorted(Counter(deep(V,(600+a,500+b,400+c,400,400,1000)) for a in range(-2,3) for b in range(-2,3) for c in range(-1,2)).items()))
