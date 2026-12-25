"""Supports of minimal common mod-l flows of all bad split joins; compare with the broken-quadrilateral flats."""
import sys, itertools
from collections import Counter
from examples import ALL
from anat import *
from allbad import ss_joins
ex=sys.argv[1]; P1=set(map(int,sys.argv[2].split(','))); P2=set(map(int,sys.argv[3].split(',')))
n,B1,B2,names=ALL[ex](); C,V=common(B1,B2,n); Q=Poly(V); Q.face_lattice(); r1=rank_fn(B1,n); r2=rank_fn(B2,n)
def minsupp(K,l):
    # all nonzero combos of kernel basis (small dims) -> minimal supports
    best=None
    for coef in itertools.product(range(l),repeat=len(K)):
        if not any(coef): continue
        y={}
        for c,b in zip(coef,K):
            for f,v in b.items(): y[f]=(y.get(f,0)+c*v)%l
        s=frozenset(f for f,v in y.items() if v)
        if best is None or len(s)<len(best): best=s
    return best
cnt=Counter(); supps=Counter()
for e in range(n):
    if len({v[e] for v in V})<2: continue
    for G0,G1,ix in ss_joins(Q,e):
        if ix==1: continue
        comps,ker=anatomy(n,B1,B2,C,e,[C[i] for i in G0],[C[i] for i in G1],r1,r2)
        for l,K in ker.items():
            if not K: continue
            s=minsupp(K,l)
            cnt[(l,len(s),s<=P1,s<=P2,s<=(P1|P2),s<=(P1&P2))]+=1; supps[(e,l,tuple(sorted(s)))]+=1
for k,v in sorted(cnt.items()): print('(l,|supp|, in P1, in P2, in P1uP2, in P1nP2)',k,v)
print('distinct supports',len({k[2] for k in supps}), sorted(Counter(k[2] for k in supps).items(),key=lambda t:-t[1])[:12])
