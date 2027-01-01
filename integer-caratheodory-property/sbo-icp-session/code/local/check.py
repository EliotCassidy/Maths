"""Exact check of the peeling theorem, sharing no code with peel.py. Reads certificates on standard input."""
import sys,json
from fractions import Fraction as Q
from math import gcd
from collections import Counter
def saturated(V):   # Smith normal form has only ones: integer elimination with both row and column operations
    A=[r[:] for r in V]
    while A:
        if not any(any(r) for r in A): return False
        while 1:
            i,j=min(((i,j) for i,r in enumerate(A) for j,t in enumerate(r) if t),key=lambda p:abs(A[p[0]][p[1]])); p=A[i][j]
            for k in range(len(A)):
                if k!=i: q=A[k][j]//p; A[k]=[s-q*t for s,t in zip(A[k],A[i])]
            for l in range(len(A[0])):
                if l!=j:
                    q=A[i][l]//p
                    for r in A: r[l]-=q*r[j]
            if sum(map(bool,A[i]))==1 and sum(bool(r[j]) for r in A)==1: break
        if abs(p)!=1: return False
        A=[[t for l,t in enumerate(r) if l!=j] for k,r in enumerate(A) if k!=i]
    return True
def exchange(B):    # symmetric basis exchange
    S=set(B)
    for a in B:
        for b in B:
            for e in range(12):
                if (a&~b)>>e&1 and not any((b&~a)>>f&1 and a^(1<<e)^(1<<f) in S for f in range(12)): return False
    return True
def splits(w,v,C):  # is kv+(u-v) a sum of common bases, where w is the set on which u and v differ?
    return w==0 or any(splits(w^(q^v),v,C) for q in C if q!=v and (q^v)&~w==0)
def main():
    c=Counter(); size=Counter()
    for line in sys.stdin:
        d=json.loads(line); n=d["n"]; v=d["v"]; x=[Q(t) for t in d["x"]]; B1,B2=set(d["B1"]),set(d["B2"]); W=[(w,Q(t)) for w,t in d["W"]]
        assert exchange(d["B1"]) and exchange(d["B2"]) and v in B1&B2
        rest=1-sum(t for _,t in W); assert rest>=0 and all(t>0 for _,t in W)
        U=[v^w for w,_ in W]; assert all(bin(u).count("1")==bin(v).count("1") for u in U)
        for e in range(n): assert x[e]==rest*(v>>e&1)+sum(t for u,(_,t) in zip(U,W) if u>>e&1)
        assert saturated([[u>>e&1 for e in range(n)]+[1] for u in [v]+U])
        ok=True
        for u,(w,_) in zip(U,W):
            k=bin(w).count("1")//2; size[k]+=1
            if u in B1&B2: continue
            ok=False; assert k>=3; c["sets that are not common bases, %d exchanges"%k]+=1
            if k==3: assert not splits(w,v,B1&B2); c["three exchanges without splitting"]+=1
        c["points"]+=1; c["covered by common bases"]+=ok
    print(dict(sorted(c.items())),"exchanges used",dict(sorted(size.items())))
main()
