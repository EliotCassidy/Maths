"""Exact check of the points where no two bases cross the gap wall. Each line: nodes, gluing, D, w, simplex with weights."""
import sys,random
from fractions import Fraction as F
from common import common
from wall import index,solve,support
for l in open(sys.argv[1]):
    t=l.split(); k=int(t[1]); names=t[2:2+k]; i=2+k; n=int(t[i]); var=[(int(t[i+1+2*j]),int(t[i+2+2*j])) for j in range(n)]; i+=1+2*n; D,w=int(t[i]),int(t[i+1]); m=n//2
    b=[tuple(int(t[i+2+2*j])>>e&1 for e in range(m))+(1,) for j in range(D)]; la=[int(t[i+3+2*j]) for j in range(D)]
    V=[v+(1,) for v in common(names,var,m)]; H=[solve(b,v) for v in V]; neg=[h[w] for h in H if h[w]<0]
    rel=[[c[w]*x-a[w]*y for x,y in zip(a,c)] for a in H if a[w]<0 for c in H if c[w]>0]; good=0; tie=0
    for r in rel:
        P=[j for j in range(D) if j!=w and r[j]>0]; mx=max(F(r[j],la[j]) for j in P); T=[j for j in P if F(r[j],la[j])==mx]; good+=any(r[j]==1 for j in T); tie+=len(T)>1
    y=[sum(la[j]*b[j][e] for j in range(D) if j!=w) for e in range(m+1)]; A=y[-1]; y=[F(x,A) for x in y]; rng=random.Random(1); hit=0
    for _ in range(3000):
        q=support(V,y,rng)
        if q and len(q)==D and index([V[z] for z in q])==1: hit=1; break
    print(names,'D',D,'index',index(b),'gap',max(neg),'relations',len(rel),'good',good,'ties',tie,'interior',hit)
