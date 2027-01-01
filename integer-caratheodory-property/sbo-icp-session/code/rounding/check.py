"""Exact check of rounding certificates, sharing no code with make.py or search.cpp. Arguments: shard, shards."""
import sys,json
from fractions import Fraction as Q
from itertools import permutations
def strong(B,n):     # basis exchange and strong base orderability
    S=set(B); E=range(n)
    for a in B:
        for b in B:
            P=[e for e in E if (a&~b)>>e&1]; R=[e for e in E if (b&~a)>>e&1]
            if not all(any(a^1<<p^1<<q in S for q in R) for p in P): return False
            if a<b and len(P)>1:
                for s in permutations(R):
                    w=[1<<p|1<<q for p,q in zip(P,s)]; c=[a]
                    for t in w:
                        d=[u^t for u in c]
                        if any(u not in S for u in d): break
                        c+=d
                    else: break
                else: return False
    return True
def saturated(V):    # Smith form by integer elimination has only ones
    A=[r[:] for r in V]
    while A:
        while 1:
            c=[(abs(t),i,j) for i,r in enumerate(A) for j,t in enumerate(r) if t]
            if not c: return False
            _,i,j=min(c); p=A[i][j]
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
def unit_exits(M,C,x,n,r):   # number of common bases whose first exit has a constraint at distance one
    X=[sum(x[e] for e in range(n) if S>>e&1) for S in range(1<<n)]; con=[]
    for S in range(1,(1<<n)-1):
        for B in M: con.append((S,max((b&S).bit_count() for b in B)))
    con=[(S,q) for S,q in sorted(set(con)) if any((v&S).bit_count()<q for v in C)]; m=0   # equations of the polytope are dropped
    for v in C:
        best=min([(x[e],1) if v>>e&1 else (1-x[e],1) for e in range(n)]+[((q-X[S])/g,g) for S,q in con for g in [q-(v&S).bit_count()] if g>0]); m+=best[1]==1
    return m,all(X[S]<q for S,q in con) and all(0<t<1 for t in x)
def joint(M,L,x,n,r):
    for F in L: assert all(S&T in (0,S,T) for S in F for T in F)
    F=[1<<e for e in range(n)]+L[0]+L[1]; X={S:sum(x[e] for e in range(n) if S>>e&1) for S in F}
    N=[b for b in range(1<<n) if b.bit_count()==r and all(abs((b&S).bit_count()-X[S])<1 for S in F)]
    return bool(N) and set(N)<=M[0]&M[1],len(N)
if __name__=="__main__":
    i,k=int(sys.argv[1]),int(sys.argv[2]); seen=set(); c=w=0; pairs=set(); size=[]
    for d in [json.loads(l) for l in open("certificates.jsonl")][i::k]:
        n,r=d["n"],d["r"]; x=[Q(t) for t in d["x"]]; assert sum(x)==r
        M=[{b for b in range(1<<n) if b.bit_count()==r}-set(N) for N in d["non"]]
        for B in M:
            if frozenset(B) not in seen: assert strong(sorted(B),n); seen.add(frozenset(B))
        C=sorted(M[0]&M[1]); u,inside=unit_exits(M,C,x,n,r); assert inside; w+=u==0
        ok,m=joint(M,d["L"],x,n,r); assert ok; size.append(m)
        W=[(b,Q(t)) for b,t in d["simplex"]]; assert all(t>0 and b in C for b,t in W) and sum(t for _,t in W)==1
        assert all(x[e]==sum(t for b,t in W if b>>e&1) for e in range(n)) and saturated([[b>>e&1 for e in range(n)]+[1] for b,_ in W])
        c+=1; pairs.add(str(d["non"]))
    print("shard",i,"points",c,"pairs",len(pairs),"strongly base orderable matroids",len(seen),"points without a unit exit",w,"largest number of joint roundings",max(size))
