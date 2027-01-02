"""Exact checks of the slab theorem and of the three refuted rules. Standard library only."""
import itertools, random, sys
from fractions import Fraction as F
from multiprocessing import Pool
sys.path.insert(0,"../prime")
from prime import solve, points, rand, indices
from extra import facets, dot

def least(V,H,x):
    """least ratio g(x)/g(v) and the pairs that attain it"""
    R=[(dot(g,x)/F(dot(g,v)),g,v) for g in H for v in V if dot(g,v)]; lam=min(r[0] for r in R); return lam,[(g,v) for l,g,v in R if l==lam]
def good(V,g,v,lam,x):
    """for each saturated simplex tau of the facet that holds x-lam*v: does some point of height one give index one?"""
    h=dot(g,v); y=tuple(a-lam*b for a,b in zip(x,v)); W=[w for w in V if dot(g,w)==0]; U=[w for w in V if dot(g,w)==1]; out=[]
    for T in itertools.combinations(W,len(x)-1):
        r=solve(T+(U[0],),y)
        if not r or r[1]!=1 or min(r[0])<0: continue
        s=T+(v,); c=solve(s,x)[0]; ok=h==1
        for u in U:
            a=solve(s,u)[0]; j=min((i for i in range(len(s)) if a[i]>0),key=lambda i:c[i]/a[i]); q=solve(s[:j]+s[j+1:]+(u,),x); assert min(q[0])>=0; ok|=q[1]==1
        out.append(ok)
    assert out; return out
def job(a):
    M,n,seed=a; V=points(M,n); H=facets(V); rng=random.Random(seed); big=0
    for _ in range(4):
        x=rand(V,rng); lam,P=least(V,H,x)
        for g,v in P:
            h=dot(g,v); assert h==max(dot(g,w) for w in V); big+=h>1
            for w in V:
                assert all(dot(f,x)-lam*dot(f,w)>=0 for f in H)       # x minus lam times any base stays in the cone
                if dot(g,w)==h: assert dot(g,tuple(p-lam*q for p,q in zip(x,w)))==0 and (g,w) in P
    return 4,big
def dec(s): return tuple(F(t) for t in s.split())
if __name__=="__main__":
    S=[list(map(int,l.split())) for l in open("../prime/sbo5.txt")]; A=[(M,5,i) for i,M in enumerate(S) if len(M)<=14][::6]
    with Pool(4) as P: R=P.map(job,A)
    print("slab theorem: polytopes",len(A),"points",sum(r[0] for r in R),"least pairs with height above one",sum(r[1] for r in R))
    M=[0,1,5,7,10,11,15,17,19,20,21,23,27,30]; assert M in S; V=points(M,5); H=facets(V)
    x=dec("0.594394 0.729042 0.789591 0.481873 0.708403 1"); lam,P=least(V,H,x)
    for g,v in P: print("least pair: base",sum(b<<i for i,b in enumerate(v[:5])),"height",dot(g,v),"good simplices",sum(good(V,g,v,lam,x)),"of",len(good(V,g,v,lam,x)))
    print("the point is in a unimodular simplex:",indices(V,x)[0][1]>0)
    x=dec("0.942549 0.951130 0.954528 0.056468 0.950579 1"); v=V[0]; lam=min(dot(g,x)/F(dot(g,v)) for g in H if dot(g,v)); g=next(g for g in H if dot(g,v) and dot(g,x)==lam*dot(g,v)); q=good(V,g,v,lam,x)
    print("second point, base 0: height",dot(g,v),"good simplices",sum(q),"of",len(q),"| in a unimodular simplex:",indices(V,x)[0][1]>0)
    V=points(list(map(int,open("../prime/c10p.txt").read().split())),5); H=facets(V); x=tuple(F(a,10) for a in (6,5,4,4,4))+(F(1),); lam,P=least(V,H,x)
    print("CONTROL C10P: least ratio",lam,"pairs",len(P),"heights",sorted({dot(g,v) for g,v in P}),"good simplices",sum(sum(good(V,g,v,lam,x)) for g,v in P))
