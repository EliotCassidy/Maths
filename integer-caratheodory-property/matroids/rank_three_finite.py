"""Exact finite checks used in rank_three.md, (4j) and 5.5. Requires z3-solver.

Weights and the degree k are rational unknowns, m is normalized to 1, so there is no degree bound.
Run `python3 rank_three_finite.py` for everything (several processes, well under a minute).

omission(shape, K, t, ...): star side M1 on 8 elements, 0,1 in the class p and the pairs 23, 45, 67 of single classes.
T2 is a star, T3 a star with the transversal 246. K is the omitted class, t the number of critical lines of M2.
Suffixes of t: s = strong line, require two points on it. w = strong line, require one point. n = control without
conclusion. x = the two-base bound s_C+s_H>=2m fails for every usable base (see 5.5).
"""
import itertools as I
import time
from concurrent.futures import ProcessPoolExecutor
from z3 import *
_e=list(I.combinations(range(4),2)); _tri=[[_e.index(x) for x in I.combinations(t,2)] for t in I.combinations(range(4),3)]
K4=set(frozenset(frozenset(p[x] for x in t) for t in _tri) for p in I.permutations(range(6)))
S6=list(I.combinations
        (range(6),3))
def omission(shape,K,t,strong,nogoal=False,tmo=50000,mix=False,weak=False):
    # elements 0,1 in p ; pairs (2,3),(4,5),(6,7) single classes a,a2 | b,b2 | o,o2. K = omitted class (pair of elements)
    n=8; s=SolverFor('QF_LRA'); s.set('timeout',tmo)
    w=[Real(f'w{i}') for i in range(n)]; k=Real('k'); s.add(k>=3); s.add([x>=1 for x in w]); s.add(Sum(w)==3*k)
    side1=1 if K==(0,1) else 2                       # which side K is a class of
    pr=[(2,3),(4,5),(6,7)]
    cls=[0,0,1,2,3,4,5,6]
    s.add(w[0]+w[1]<=k-1); s.add([w[i]<=k-1 for i in range(2,8)])
    lines1=[(0,1)+q for q in pr]
    if shape=='T3': lines1.append((2,4,6))
    for L in lines1: s.add(Sum([w[i] for i in L])>2*k-2, Sum([w[i] for i in L])<2*k)
    s.add(w[K[0]]+w[K[1]]==k-1)
    # transversals of side 1: at most two, complementary (two sharing a point would give M(K4))
    tr=[q for q in I.product(*pr)]; T={q:Bool('t%d%d%d'%q) for q in tr}
    for q,r in I.combinations(tr,2):
        if set(q)&set(r): s.add(Or(Not(T[q]),Not(T[r])))
    if shape=='T3': s.add(T[(2,4,6)])
    # side 2
    P={q:Bool('p%d%d'%q) for q in I.combinations(range(n),2)}; par=lambda i,j:P[min(i,j),max(i,j)]
    D={q:Bool('d%d%d%d'%q) for q in I.combinations(range(n),3)}; dep=lambda *a:D[tuple(sorted(a))]
    for q in I.combinations(range(n),3):
        a,b,c=q; s.add(Implies(And(par(a,b),par(b,c)),par(a,c)),Implies(And(par(a,b),par(a,c)),par(b,c)),Implies(And(par(a,c),par(b,c)),par(a,b)))
        s.add(Implies(Or(par(a,b),par(a,c),par(b,c)),dep(a,b,c)))
    for i,j in I.combinations(range(n),2):
        o=[x for x in range(n) if x not in(i,j)]
        for x,y in I.combinations(o,2): s.add(Implies(And(Not(par(i,j)),dep(i,j,x),dep(i,j,y)),And(dep(i,x,y),dep(j,x,y))))
        s.add(Implies(Not(par(i,j)),w[i]+w[j]+Sum([If(dep(i,j,x),w[x],0) for x in o])<2*k))
    for i in range(n): s.add(w[i]+Sum([If(par(i,j),w[j],0) for j in range(n) if j!=i])<=k-1)
    s.add(Not(par(0,1)))                              # no pair parallel in both
    for six in I.combinations(range(n),6):
        np=And([Not(par(a,b)) for a,b in I.combinations(six,2)])
        for L in K4:
            o=next(q for q in S6 if frozenset(q) not in L)
            s.add(Not(And([np,Not(dep(*[six[x] for x in o]))]+[dep(*[six[x] for x in q]) for q in L])))
    if side1==2: s.add(par(*K)); s.add([Not(par(K[0],j)) for j in range(n) if j not in K])
    M=[[Bool(f'm{l}_{i}') for i in range(n)] for l in range(t)]
    for l in range(t):
        W=Sum([If(M[l][i],w[i],0) for i in range(n)]); s.add(W>2*k-(1 if strong else 2),W<2*k)
        if t==1 and not strong: s.add(W<=2*k-1)
        for i,j in I.combinations(range(n),2):
            s.add(Implies(par(i,j),M[l][i]==M[l][j]))
            for x in range(n):
                if x not in(i,j): s.add(Implies(And(M[l][i],M[l][j],Not(par(i,j))),M[l][x]==dep(i,j,x)))
    for l,r in I.combinations(range(t),2):   # nongammoid: two critical lines leave at least two classes outside
        s.add(Or([And(Not(M[l][i]),Not(M[r][i]),Not(M[l][j]),Not(M[r][j]),Not(par(i,j))) for i,j in I.combinations(range(n),2)]))
    for l,r in I.combinations(range(t),2): s.add(Or([Xor(M[l][i],M[r][i]) for i in range(n)]))
    if not nogoal:
        for q in I.combinations([i for i in range(n) if i not in K],3):
            if len({cls[i] for i in q})<3 or any(not set(q)&set(L) for L in lines1): continue
            if any(set(q)<=set(L) for L in lines1[:3]): continue
            c1=T[q] if q in T else False
            if (0 in q or 1 in q) and any(set(q)-{0,1}==set(x) for x in pr): continue
            if strong and not weak: hit=[AtLeast(*[M[0][i] for i in q],2)]
            else: hit=[Or([M[l][i] for i in q]) for l in range(t)]
            s.add(Not(And([Not(c1) if not isinstance(c1,bool) else True,Not(dep(*q))]+hit)))
    if mix:
        C=[M[0][i] for i in range(n)]; sC=2*k-Sum([If(C[i],w[i],0) for i in range(n)]); ex=[]
        for q in I.combinations([i for i in range(n) if i not in K],3):
            miss=[h for h in range(3) if not set(q)&set(lines1[h])]
            if len({cls[i] for i in q})<3 or any(set(q)<=set(L) for L in lines1[:3]): continue
            c1=Not(T[q]) if q in T else BoolVal(True)
            R=And(c1,Not(dep(*q)),AtLeast(*[C[i] for i in q],2)); ex.append(R)
            if len(miss)==0: s.add(Not(R))
            if len(miss)==1: s.add(Implies(R,sC+2*k-Sum([w[i] for i in lines1[miss[0]]])<2))
            assert len(miss)<=1
        s.add(Or(ex))                                  # fractional feasibility supplies an eligible base with two points on C
    r=s.check(); return r,(s.model() if r==sat else None)
def e33():
    # e=z on both sides; triangle shape on both sides. enumerate all assignments with 8 or 9 elements
    cnt=surv=0; bad=[]
    for N in (8,9):
        for sx in I.product(range(1,N),repeat=3):
            if sum(sx)!=N-4 or max(sx)>5: continue
            c1=['y0','y1','y2']+[f'X{i}' for i in range(3) for _ in range(sx[i])]; E=len(c1)
            for ys in I.permutations(range(E),3):
                rest=[i for i in range(E) if i not in ys]
                for xs in I.product(range(3),repeat=len(rest)):
                    if len(set(xs))<3: continue
                    c2=[None]*E
                    for j,i in enumerate(ys): c2[i]=f'y{j}'
                    for i,x in zip(rest,xs): c2[i]=f'X{x}'
                    if len(set(zip(c1,c2)))<E: continue      # no pair parallel in both
                    for col1 in range(-1,3):
                        for col2 in range(-1,3):
                            def ok(a,b,col):
                                if a[0]=='X' and b[0]=='X': return a!=b
                                if a[0]!=b[0]: return a[1]==b[1] and int(a[1])!=col
                                return False
                            cnt+=1
                            if any(ok(c1[i],c1[j],col1) and ok(c2[i],c2[j],col2) for i,j in I.combinations(range(E),2)): continue
                            surv+=1; key=(tuple(c1),tuple(c2)); bad.append(key)
    bad=sorted(set(bad)); feas=0; ex=None
    for c1,c2 in bad:
        s=SolverFor('QF_LRA'); w=[Real(f'w{i}') for i in range(len(c1))]; k=Real('k'); s.add(k>=3,Sum(w)+1==3*k); s.add([x>=1 for x in w])
        for c in (c1,c2):
            g=lambda f:Sum([w[i] for i in range(len(c)) if f(c[i])]+[RealVal(0)])
            for i in range(3):
                s.add(g(lambda q:q==f'X{i}')<=k-1); L=g(lambda q:(q[0]=='X' and q[1]!=str(i)) or q==f'y{i}'); s.add(L>2*k-2,L<2*k)
        if s.check()!=unsat: feas+=1; ex=ex or (c1,c2,s.model())
    return f'two triangles: {cnt} assignments, {surv} without a good pair ({len(bad)} up to collinear indices), LP-feasible {feas}',feas==0


def sbo_check():
    """On every labelled simple rank-three matroid on six points: SBO iff not M(K4)."""
    cand=[q for r in (3,4,5) for q in I.combinations(range(6),r)]; out=[]
    def grow(cur):
        out.append(tuple(cur))
        for q in cand:
            if (not cur or q>cur[-1]) and all(len(set(q)&set(c))<=1 for c in cur): grow(cur+[q])
    grow([]); n=bad=0
    for L in out:
        B={frozenset(t) for t in I.combinations(range(6),3) if not any(set(t)<=set(l) for l in L)}
        if not B: continue
        n+=1
        k4=len(L)==4 and all(len(l)==3 for l in L) and all(sum(x in l for l in L)==2 for x in range(6))
        def exch(X,Y):
            a=sorted(X-Y)
            return any(all((X-{a[i] for i in J})|{p[i] for i in J} in B for r in range(len(a)+1) for J in I.combinations(range(len(a)),r)) for p in I.permutations(sorted(Y-X)))
        bad+=all(exch(X,Y) for X,Y in I.combinations(B,2))==k4
    return f'six-point rank-three matroids {n}, exceptions to "SBO iff not M(K4)" {bad}',bad==0

def job(a):
    if a=='sbo': return sbo_check()
    if a=='e33': return e33()
    shape,Ks,t=a.split('/'); K=(int(Ks[0]),int(Ks[1])); x=t[1:]
    r,_=omission(shape,K,int(t[0]),x in('s','w','x'),x in('n','x'),mix=x=='x',weak=x=='w')
    return f'{a} {r}',(r==sat) if x=='n' else (r==unsat)

JOBS=['e33','sbo']+[f'T2/01/{t}' for t in ('0','1','1w','1x','2','3','4','1n','2n','3n')]
JOBS+=[f'T2/{K}/{t}' for K in ('02','23','24') for t in ('0','1','1s','2','3','4')]+['T2/02/1n','T2/24/1n']
JOBS+=[f'T3/{K}/{t}' for K in ('02','03','23','24','25','35') for t in ('0','1','1s','2','3','4')]

if __name__=='__main__':
    ok=True
    with ProcessPoolExecutor(6) as ex:
        for text,good in ex.map(job,JOBS): print(text if good else 'UNEXPECTED '+text,flush=True); ok&=good
    print('all checks as claimed' if ok else 'FAILED'); raise SystemExit(not ok)
