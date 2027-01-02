"""Exact check of the lifting theorem. Follows its proof at random points. Standard library only."""
import itertools, random
from fractions import Fraction as F
from multiprocessing import Pool
from prime import solve, points, rand

def upward(S,n):
    """(i,1) if X in S implies X+i in S, (i,0) if it implies X-i in S"""
    return [(i,b) for i in range(n) for b in (1,0) if all((X|1<<i if b else X&~(1<<i)) in S for X in S) and len({X>>i&1 for X in S})==2]
def job(a):
    M,n=a; up=upward(set(M),n)
    if not up: return 0,0,0
    i,b=up[0]; M=[X if b else X^1<<i for X in M]; V=points(M,n); S=set(V); rng=random.Random(str(M)); pr=lambda v:v[:i]+v[i+1:]; shadow=sorted({pr(v) for v in V}); low={}
    for v in V: low[pr(v)]=min(low.get(pr(v),1),v[i])
    U=[T for T in itertools.combinations(shadow,n) if (r:=solve(T,T[0])) and r[1]==1]; ok=0
    for _ in range(4):
        x=rand(V,rng); best=None
        for T in U:
            al=solve(T,pr(x))[0]
            if min(al)<0: continue
            h=sum(c*low[v] for c,v in zip(al,T))
            if best is None or h<best[0]: best=(h,T,al)
        h,T,al=best; w=[v[:i]+(low[v],)+v[i:] for v in T]; gap=x[i]-h; assert gap>=0
        for j in range(n):
            if w[j][i]: continue
            u=w[j][:i]+(1,)+w[j][i+1:]; assert u in S
            if gap<=al[j]:
                r=solve(w+[u],x); assert r and r[1]==1 and min(r[0])>=0; ok+=1; break
            w[j]=u; gap-=al[j]
    return 1,4,ok
if __name__=="__main__":
    for name,f,n in (("delta-matroids","../selfdual/hunt/t4.txt",4),("transversal matroids against pairs","transversal5.txt",5)):
        L=[l.split() for l in open(f)]; A=[([S for S in range(1<<n) if int(l[0])>>S&1] if len(l)==1 else list(map(int,l)),n) for l in L]
        with Pool(4) as P: R=P.map(job,A,chunksize=2)
        print(name,"rank",n,"| polytopes",len(A),"| with a monotone pair",sum(r[0] for r in R),"| points",sum(r[1] for r in R),"| unimodular simplex found by the proof",sum(r[2] for r in R))
    L=[list(map(int,l.split())) for l in open("transversal6.txt")]; print("transversal matroids rank 6 | polytopes",len(L),"| with a monotone pair",sum(bool(upward(set(M),6)) for M in L))
