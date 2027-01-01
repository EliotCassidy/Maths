"""Two exchanges are not enough for the bad level or for the integrated log index. Exact."""
import json,os
from fractions import Fraction as Fr
from itertools import combinations,permutations
from exact import solve,diagonal,level
D=json.load(open("two.json")); n=8; E=range(n); B=D["B"]; x=[Fr(str(t)) for t in D["x"]]
def strong(M,a,b):
    A=[e for e in E if (a&~b)>>e&1]; C=[e for e in E if (b&~a)>>e&1]
    for p in permutations(C):
        if all(a^sum(1<<A[i]|1<<p[i] for i in range(len(A)) if m>>i&1) in M and b^sum(1<<A[i]|1<<p[i] for i in range(len(A)) if m>>i&1) in M for m in range(1<<len(A))): return True
    return False
for M in (set(D["M1"]),set(D["M2"])):
    for a in M:
        for b in M:
            for e in E:
                if (a&~b)>>e&1: assert any((b&~a)>>f&1 and a^1<<e|1<<f in M for f in E)
    assert all(strong(M,a,b) for a,b in combinations(M,2))
Q=[m for m in D["M1"] if m in D["M2"]]; assert set(B)<=set(Q); N=[q for q in Q if q not in B]; hot=lambda m:[m>>e&1 for e in E]; row=lambda m:[1]+hot(m)[1:]
cf={q:solve([hot(b) for b in B],hot(q)) for q in N}
def phi(rows,w):     # integer exponents: compare products of powers d_i^(w_i * 10^4)
    o=sorted(range(n),key=lambda i:-w[i]); d=diagonal([rows[i] for i in o]); return d and [(d[i],w[o[i]]) for i in range(n) if d[i]>1]
from decimal import Decimal as De,getcontext
getcontext().prec=60; val=lambda l:sum(De(t.numerator)/De(t.denominator)*De(d).ln() for d,t in l)
t0=level([row(b) for b in B],x); p0=val(phi([row(b) for b in B],x)); out=[]
for k in (1,2,3):
    bt=bp=None; cnt=0
    for R in combinations(E,k):
        for T in combinations(N,k):
            t=solve([[cf[q][i] for i in R] for q in T],[x[i] for i in R])
            if t is None: continue
            assert k==3 or not (min(t)==0 and all(x[i]-sum(t[j]*cf[T[j]][i] for j in range(k))>=0 for i in E if i not in R))
            if min(t)<0: continue
            w=[x[i]-sum(t[j]*cf[T[j]][i] for j in range(k)) for i in E]; V=list(B)
            rest=[w[i] for i in E if i not in R]; assert k==3 or min(rest)!=0
            if min(rest)<=0: continue
            for j,i in enumerate(R): V[i]=T[j]; w[i]=t[j]
            rows=[row(m) for m in V]; l=level(rows,w); q=val(phi(rows,w)); cnt+=1; bt=l if bt is None else min(bt,l); bp=q if bp is None else min(bp,q)
        if k==3 and bt==0: break
    out.append((bt,bp)); print(k,"exchanges: least bad level",bt,"least integrated log index",round(bp,9),"" if k==3 else "over %d simplices"%cnt)
print("start: index",D["index"],"bad level",t0,"integrated log index",round(p0,9),"; both matroids strongly base orderable, common bases",len(Q))
assert min(out[0][0],out[1][0])>=t0 and min(out[0][1],out[1][1])>=p0-De("1e-50") and out[2][0]==0
