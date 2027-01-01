"""Exact check of the certificates of search.py. Shares no code with it. Every exchange is recomputed in rational
arithmetic, and a second solver must find the clauses unsatisfiable."""
import sys,json
from fractions import Fraction as Fr
from itertools import combinations,permutations
from pysat.solvers import Glucose4
from exact import solve,diagonal,level
def check(c):
    n,r,h=c["n"],c["r"],c["hyp"]; assert h in("sbo","split"); E=range(n); R=[sum(1<<e for e in s) for s in combinations(E,r)]; pos={m:i for i,m in enumerate(R)}; N=len(R)
    v=lambda s,m:1+s*N+pos[m]; S=Glucose4(); row=lambda m:[1]+[m>>e&1 for e in range(1,n)]; hot=lambda m:[m>>e&1 for e in E]
    for s in (0,1):
        for X in R:
            for Y in R:
                if bin(X&~Y).count("1")>1:
                    for y in E:
                        if Y&~X&1<<y: S.add_clause([-v(s,X),-v(s,Y)]+[v(s,X^1<<z|1<<y) for z in E if X&~Y&1<<z])
    B=c["B"]; x=[Fr(t) for t in c["x"]]; assert min(x)>0 and len(x)==n; t0=level([row(b) for b in B],x); assert t0>0
    for b in B: S.add_clause([v(0,b)]); S.add_clause([v(1,b)])
    p=[sum(x[i]*(B[i]>>e&1) for i in range(n)) for e in E]
    for rep,new in c["exchanges"]:
        assert len(rep)==len(new)<=3; T=list(B)
        for i,m in zip(rep,new): T[i]=m
        y=solve([hot(m) for m in T],p); assert y is not None and min(y)>0 and level([row(m) for m in T],y)<t0
        S.add_clause([-v(s,m) for s in (0,1) for m in new])
    if h=="sbo":
        # strongly base orderable matroids have no M(K4) minor: no contraction and restriction has the four triangles as its only nonbases
        ed=list(combinations(range(4),2)); tri=[[i for i,e in enumerate(ed) if u not in e] for u in range(4)]; T=list(combinations(range(6),3))
        forms={frozenset(frozenset(p[i] for i in t) for t in tri) for p in permutations(range(6))}
        for J in combinations(E,r-3):
            for Q in combinations([e for e in E if e not in J],6):
                m=[(frozenset(t),sum(1<<e for e in J)|sum(1<<Q[i] for i in t)) for t in T]
                for F in forms:
                    for s in (0,1): S.add_clause([v(s,q) if t in F else -v(s,q) for t,q in m])
        for a,b,Z in c["lemmas"]:
            Z=set(Z); A=[e for e in E if (a&~b)>>e&1]
            def avoid(k,cur,left):       # a bijection none of whose exchanges lies in Z
                if k==len(A): return True
                return any(not Z&{t^1<<A[k]|1<<y for t in cur} and avoid(k+1,cur+[t^1<<A[k]|1<<y for t in cur],left-{y}) for y in left)
            assert not avoid(0,[a],{e for e in E if (b&~a)>>e&1})
            for s in (0,1): S.add_clause([-v(s,a),-v(s,b)]+[v(s,z) for z in Z])
    top=2*N+1
    for g,lam in c["split"]:
        assert h=="split" and g[-1]==2; g=g[:-1]; y=solve([hot(m) for m in lam],g); assert y is not None and min(y)>=0 and sum(y)==2; aux=[]
        for a in R:
            o=[g[e]-(a>>e&1) for e in E]
            if set(o)<={0,1}:
                b=sum(1<<e for e in E if o[e]); top+=1; aux.append(top)
                for s in (0,1): S.add_clause([-top,v(s,a)]); S.add_clause([-top,v(s,b)])
        S.add_clause([-v(s,m) for s in (0,1) for m in lam]+aux)
    assert S.solve() is False; S.delete(); return len(c["exchanges"]),len(c["split"])
if __name__=="__main__":
    for f in sys.argv[1:]:
        o=[check(json.loads(l)) for l in open(f)]; print("checked",len(o),"targets; exchanges",sum(a for a,_ in o),"split conditions",sum(b for _,b in o))
