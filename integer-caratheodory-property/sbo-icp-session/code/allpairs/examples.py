#!/usr/bin/env python3
"""Exact checks of the two examples in the report, from the definitions."""
from fractions import Fraction as Fr
from itertools import combinations,permutations
from heapq import heappush,heappop
def rank_ok(B,n):
    F=frozenset(range(n)); rk={frozenset(S):max(len(b&frozenset(S)) for b in B) for k in range(n+1) for S in combinations(range(n),k)}
    for S in rk:
        for e in F-S:
            assert rk[S]<=rk[S|{e}]<=rk[S]+1
            for f in F-S-{e}: assert rk[S|{e}]+rk[S|{f}]>=rk[S|{e,f}]+rk[S]
    r=rk[F]; assert {S for S in rk if len(S)==r and rk[S]==r}==B
    return rk
def strong(B,A,C):
    a=sorted(A-C); d=len(a)
    for p in permutations(sorted(C-A)):
        ok=True
        for m in range(1<<d):
            out={a[i] for i in range(d) if m>>i&1}; inn={p[i] for i in range(d) if m>>i&1}
            if (A-out)|inn not in B or (C-inn)|out not in B: ok=False; break
        if ok: return True
    return False
def sbo(B): return all(strong(B,A,C) for A,C in combinations(B,2))
def k4minors(B,n):
    K=list(combinations(range(4),2)); tri=[{i for i,e in enumerate(K) if v not in e} for v in range(4)]
    G={frozenset(c) for c in combinations(range(6),3) if set(c) not in tri}; forms={frozenset(frozenset(p[i] for i in b) for b in G) for p in permutations(range(6))}
    r=len(next(iter(B))); k=0
    for J in combinations(range(n),r-3):
        for Q in combinations([e for e in range(n) if e not in J],6):
            k+=frozenset(frozenset(Q.index(e) for e in b-set(J)) for b in B if set(J)<=b and b-set(J)<=set(Q)) in forms
    return k
# 1. no M(K4) minor, yet the intersection with a partition matroid fails IDP at degree two
n=8; un=lambda m:frozenset(i for i in range(n) if m>>i&1)
NB=["0125","0126","0156","0235","0245","0247","0256","0257","0346","0457","1236","1246","1247","1256","1267","1357","1467","2347","2457","2467"]
M={frozenset(c) for c in combinations(range(8),4)}-{frozenset(map(int,s)) for s in NB}
rk=rank_ok(M,8); P=[(0,1),(2,3),(4,5),(6,7)]; par={b for b in M if all(len(b&set(p))==1 for p in P)}
comp=[b for b in M if 0 in b and frozenset(range(8))-b in M]
# the all-halves point: explicit convex combination of common bases, each coordinate 1/2
hit=None
for k in (4,6,8):
    for T in combinations(sorted(par,key=sorted),k):
        if all(2*sum(e in b for b in T)==k for e in range(8)): hit=T; break
    if hit: break
assert hit and not [b for b in comp if b in par]
print("example 1: bases",len(M),"M(K4) minors",k4minors(M,8),"SBO",sbo(M),"complementary base pairs",len(comp),"in the intersection 0; (1,...,1) is half the sum of",len(hit),"common bases",[''.join(map(str,sorted(b))) for b in hit])
# 2. strongly base orderable pair where no single pivot lowers the index
def inv(cols):
    m=len(cols); A=[[Fr(cols[j][i]) for j in range(m)]+[Fr(i==j) for j in range(m)] for i in range(m)]; det=Fr(1)
    for c in range(m):
        p=next(i for i in range(c,m) if A[i][c]!=0)
        if p!=c: A[p],A[c]=A[c],A[p]; det=-det
        q=A[c][c]; det*=q; A[c]=[t/q for t in A[c]]
        for i in range(m):
            if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[s-f*t for s,t in zip(A[i],A[c])]
    return [row[m:] for row in A],abs(det)
import json,os
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"nopivot.json")))
M1={un(m) for m in D["M1"]}; M2={un(m) for m in D["M2"]}; rank_ok(M1,8); rank_ok(M2,8); assert sbo(M1) and sbo(M2)
Q=sorted(M1&M2,key=sorted); vec=lambda b:[1 if e in b else 0 for e in range(8)]; B=[un(m) for m in D["B"]]; assert all(b in Q for b in B)
x=[Fr(str(t)) for t in D["x"]]; p=[sum(x[i] for i in range(8) if e in B[i]) for e in range(8)]
def nbrs(T):
    W,det=inv([vec(b) for b in T]); y=[sum(W[i][e]*p[e] for e in range(8)) for i in range(8)]; assert min(y)>0
    for b in Q:
        if b in T: continue
        c=[sum(W[i][e] for e in b) for i in range(8)]; t,i=min((y[i]/c[i],i) for i in range(8) if c[i]>0)
        yield det*c[i]/4, tuple(b if j==i else T[j] for j in range(8))
T=tuple(B); d0=inv([vec(b) for b in T])[1]/4; best=min(d for d,_ in nbrs(T)); assert d0==D["index"] and best>=d0
seen={frozenset(T):0}; level=[T]; steps=0; done=None
while done is None:
    steps+=1; nxt=[]
    for U in level:
        for d,W in nbrs(U):
            if d==1: done=W; break
            if frozenset(W) not in seen: seen[frozenset(W)]=steps; nxt.append(W)
        if done: break
    level=nxt
print("example 2: both SBO; common bases",len(Q),"index",d0,"best index after one pivot",best,"fewest pivots to a unimodular simplex",steps)
# 3. strongly base orderable pair where no exchange of at most two vertices lowers the index
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"notwo.json")))
M1={un(m) for m in D["M1"]}; M2={un(m) for m in D["M2"]}; rank_ok(M1,8); rank_ok(M2,8); assert sbo(M1) and sbo(M2)
Q=sorted(M1&M2,key=sorted); B=[un(m) for m in D["B"]]; assert all(b in Q for b in B)
x=[Fr(str(t)) for t in D["x"]]; W,d0=inv([vec(b) for b in B]); d0/=4; assert d0==D["index"]
N=[b for b in Q if b not in B]; col=[[sum(W[i][e] for e in b) for i in range(8)] for b in N]
def exchange(k):        # all simplices containing x with k new vertices: least index, by exact elimination on k rows
    best=None
    for R in combinations(range(8),k):
        keep=[i for i in range(8) if i not in R]
        for T in combinations(range(len(N)),k):
            A=[[col[t][i] for t in T]+[x[i]] for i in R]; det=Fr(1); ok=True
            for c in range(k):
                p=next((i for i in range(c,k) if A[i][c]!=0),None)
                if p is None: ok=False; break
                if p!=c: A[p],A[c]=A[c],A[p]; det=-det
                q=A[c][c]; det*=q; A[c]=[t/q for t in A[c]]
                for i in range(k):
                    if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[s-f*t for s,t in zip(A[i],A[c])]
            if not ok or abs(det)>=1 and best is not None: continue
            s=[A[i][k] for i in range(k)]
            if min(s)<=0 or any(x[i]-sum(s[j]*col[T[j]][i] for j in range(k))<=0 for i in keep): continue
            if best is None or abs(det)*d0<best: best=abs(det)*d0
            if best==1: return best
    return best
e1,e2=exchange(1),exchange(2); k=3
while exchange(k)>=d0: k+=1
print("example 3: both SBO; common bases",len(Q),"index",d0,"least index after exchanging one vertex",e1,"two vertices",e2,"; fewest exchanges that lower it",k)
