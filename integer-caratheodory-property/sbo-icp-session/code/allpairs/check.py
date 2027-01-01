#!/usr/bin/env python3
"""Exact independent check of the certificates of pairs.py (shares no code with it).
Each recorded clause is validated in integer/rational arithmetic, then a different SAT solver with
the dual form of basis exchange must return UNSAT."""
import sys,json
from fractions import Fraction as Fr
from itertools import combinations,permutations
from pysat.solvers import Glucose4
def solve(cols,rhs):
    n=len(rhs); A=[[Fr(cols[j][i]) for j in range(len(cols))]+[Fr(rhs[i])] for i in range(n)]; det=Fr(1); row=0; m=len(cols)
    for c in range(m):
        p=next((i for i in range(row,n) if A[i][c]!=0),None)
        if p is None: return None,0
        if p!=row: A[p],A[row]=A[row],A[p]; det=-det
        q=A[row][c]; det*=q; A[row]=[t/q for t in A[row]]
        for i in range(n):
            if i!=row and A[i][c]!=0: f=A[i][c]; A[i]=[s-f*t for s,t in zip(A[i],A[row])]
        row+=1
    if any(A[i][m]!=0 for i in range(row,n)): return None,0
    return [A[i][m] for i in range(m)],abs(det)
def check(c):
    n,r,h=c["n"],c["r"],c["hyp"]; E=range(n); R=[frozenset(s) for s in combinations(E,r)]
    un=lambda m:frozenset(i for i in E if m>>i&1); vec=lambda s:[1 if e in s else 0 for e in E]
    num={}; new=lambda k:num.setdefault(k,len(num)+1); S=Glucose4()
    for s in (1,2):
        for X in R:
            new((s,X))
    for s in (1,2):       # exchange: for X,Y bases and y in Y-X some x in X-Y with X-x+y a base
        for X in R:
            for Y in R:
                if len(X-Y)>1:
                    for y in Y-X: S.add_clause([-new((s,X)),-new((s,Y))]+[new((s,(X-{z})|{y})) for z in X-Y])
    B=[un(m) for m in c["B"]]; x=[Fr(t) for t in c["x"]]; assert all(t>0 for t in x) and len(set(B))==n
    _,d=solve([vec(b) for b in B],[0]*n); assert d>r
    p=[sum(x[i] for i in range(n) if e in B[i]) for e in E]
    for b in B: S.add_clause([new((1,b))]); S.add_clause([new((2,b))])
    for q in c["simplices"]:
        q=[un(m) for m in q]; assert len(set(q))==n
        y,d=solve([vec(b) for b in q],p); assert d==r and min(y)>0      # determinant r <=> index one in the lattice r | sum
        S.add_clause([-new((s,b)) for s in (1,2) for b in q])
    if h in("sbo","k4"):   # an M(K4) minor contradicts SBO; M(K4) generated here as a graph
        ed=list(combinations(range(4),2)); tri=[frozenset(i for i,e in enumerate(ed) if v not in e) for v in range(4)]
        forms={frozenset(frozenset(p[i] for i in t) for t in tri) for p in permutations(range(6))}; T=[frozenset(t) for t in combinations(range(6),3)]
        for J in combinations(E,r-3):
            for Q in combinations([e for e in E if e not in J],6):
                v=[(t,frozenset(J)|{Q[i] for i in t}) for t in T]
                for F in forms:
                    for s in (1,2): S.add_clause([new((s,w)) if t in F else -new((s,w)) for t,w in v])
    if h=="sbo":
        for a,b,Z in c["lemmas"]:     # every bijection A-B -> B-A uses a set of Z, so some set of Z is a base
            A,Bb,Z=un(a),un(b),{un(z) for z in Z}; lo=sorted(A-Bb)
            def avoid(k,cur,left):
                if k==len(lo): return True
                for y in left:
                    nx=[(t-{lo[k]})|{y} for t in cur]
                    if not any(t in Z for t in nx) and avoid(k+1,cur+nx,left-{y}): return True
                return False
            assert not avoid(0,[A],Bb-A)
            for s in (1,2): S.add_clause([-new((s,A)),-new((s,Bb))]+[new((s,z)) for z in Z])
    for g,lam in c["split"]:
        assert h=="split" and g[-1]==2; lam=[un(m) for m in lam]; g=g[:-1]
        y,_=solve([vec(b) for b in lam],g); assert y is not None and min(y)>=0 and sum(y)==2
        aux=[]
        for X in R:
            o=[g[e]-(e in X) for e in E]
            if all(t in(0,1) for t in o):
                Y=frozenset(e for e in E if o[e]); a=new(("a",len(num))); aux.append(a)
                for s in (1,2): S.add_clause([-a,new((s,X))]); S.add_clause([-a,new((s,Y))])
        S.add_clause([-new((s,b)) for s in (1,2) for b in lam]+aux)
    assert S.solve() is False; S.delete()
if __name__=="__main__":
    for f in sys.argv[1:]:
        k=0; cnt=[0,0]
        for line in open(f):
            c=json.loads(line); check(c); k+=1; cnt[0]+=len(c["simplices"]); cnt[1]+=len(c["split"])
        print("checked",k,"targets; simplices",cnt[0],"split conditions",cnt[1])
