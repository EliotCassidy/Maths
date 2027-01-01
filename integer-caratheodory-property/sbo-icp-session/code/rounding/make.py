"""Turn the output of search.cpp into exact certificates. Not a verifier."""
import sys,json
from fractions import Fraction as Q
from itertools import combinations
from math import floor,ceil
def simplex(L,x,n,r):    # peel vertices of the polytope floor<=y(S)<=ceil for S in L and single elements
    F=sorted({*[1<<e for e in range(n)],*L}); X=lambda S,z:sum(z[e] for e in range(n) if S>>e&1)
    lo={S:floor(X(S,x)) for S in F}; hi={S:ceil(X(S,x)) for S in F}; R=[sum(1<<i for i in c) for c in combinations(range(n),r)]; out=[]; z=x[:]; left=Q(1)
    R=[u for u in R if all(lo[S]<=(u&S).bit_count()<=hi[S] for S in F)]
    while left:
        v={S:X(S,z) for S in F}; R=[u for u in R if all((v[S]>left*lo[S] or (u&S).bit_count()==lo[S]) and (v[S]<left*hi[S] or (u&S).bit_count()==hi[S]) for S in F)]
        u=R[0]; t=left
        for S in F:
            c=(u&S).bit_count()
            if c>lo[S]: t=min(t,v[S]-lo[S]*left)
            if c<hi[S]: t=min(t,hi[S]*left-v[S])
        out.append((u,t)); left-=t; z=[z[e]-t*(u>>e&1) for e in range(n)]
    return out
if __name__=="__main__":
    for line in sys.stdin:
        if line.count(";")!=6: continue
        h,A,B,x,F,G,_=line.split(";"); n,r=map(int,h.split()); A,B,F,G=(list(map(int,t.split())) for t in (A,B,F,G))
        x=[Q(round(float(t)*10**6),10**6) for t in x.split()]; x[-1]=r-sum(x[:-1])
        print(json.dumps(dict(n=n,r=r,non=[A,B],x=[str(t) for t in x],L=[F,G],simplex=[[u,str(t)] for u,t in simplex(F+G,x,n,r)])))
