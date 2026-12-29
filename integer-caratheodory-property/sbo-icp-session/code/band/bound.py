#!/usr/bin/env python3
"""EXACT, abstract model for Lemma 39 and the distance bounds of Lemma 40.
Variables: FA(a), FB(b) forbidden traces, BL(a) traces that are blocked on A. A small complete DPLL
decides whether the constraints used in the proofs can hold. 'open' = they can, 'closed' = contradiction."""
import sys
from itertools import combinations, product
sys.setrecursionlimit(10**5)
def dpll(clauses):
    def go(cl, ass):
        while True:
            unit=None; new=[]
            for c in cl:
                if any(l in ass for l in c): continue
                c=tuple(l for l in c if -l not in ass)
                if not c: return False
                if len(c)==1 and unit is None: unit=c[0]
                new.append(c)
            cl=new
            if unit is None: break
            ass=ass|{unit}
        if not cl: return True
        l=min(cl,key=len)[0]
        return go(cl,ass|{l}) or go(cl,ass|{-l})
    return go([tuple(c) for c in clauses], frozenset())
class Model:
    """P pure A units, Q pure B units, halves I x J (free pairing). Traces are sets of leaving/entering points."""
    def __init__(s): s.v={}; s.c=[]
    def var(s,*k): return s.v.setdefault(k,len(s.v)+1)
def trace(pure,I,J): return frozenset([('p',x) for x in pure]+[('i',x) for x in I]+[('j',x) for x in J])
def adjacent(s,t):
    """Exchange distance one between v+s and v+t."""
    d=s^t
    if len(d)==1: return next(iter(d))[0]=='p'
    return len(d)==2 and sorted(k for k,_ in d) in (['i','i'],['j','j'],['i','j']) and (sorted(k for k,_ in d)!=['i','j'] or len(s)!=len(t))
def structure(m,A,B,parity=False,cubes=()):
    for x,y in combinations(A,2):
        if adjacent(x,y): m.c.append((-m.var('FA',x),-m.var('FA',y)))
    for x,y in combinations(B,2):
        if adjacent(x,y): m.c.append((-m.var('FB',x),-m.var('FB',y)))
    for cube in cubes: m.c.append(tuple(-m.var('FA',t) for t in cube))
def subsets(n): return [c for k in range(n+1) for c in combinations(range(n),k)]
def beta(kind,P,I,J,z=None,start=0):
    """States: any pure A units and at most one joint unit (its cost at B is at most one).
    kind 'even': a permitted trace must be a complement of a critical row (pairwise not adjacent, start is one).
    kind 'odd' : it must meet K in 0 or 2 points; z marks the unit or half that enters the point outside K.
    kind 'H'   : all pure units and all j enter H, start = |v n H|; three or more points are impossible, two need BL."""
    m=Model(); states=[]
    for p in subsets(P):
        states.append((trace(p,(),()),trace((),(),()),p,None))
        for i,j in product(range(I),range(J)): states.append((trace(p,(i,),(j,)),trace((),(i,),(j,)),p,j))
    A={s[0] for s in states}; B={s[1] for s in states}; cubes=[]
    if kind!='H':
        for tri in combinations(range(P),3): cubes.append([trace((x,),(),()) for x in tri]+[trace(tri,(),())])
        for two in combinations(range(P),2):
            for i,j in product(range(I),range(J)): cubes.append([trace((two[0],),(),()),trace((two[1],),(),()),trace((),(i,),(j,)),trace(two,(i,),(j,))])
    structure(m,A,B,cubes=cubes)
    empty=trace((),(),()); m.c+=[(-m.var('FA',empty),),(-m.var('FB',empty),)]
    if kind!='odd':
        for x,y in combinations(A,2):
            if adjacent(x,y): m.c.append((-m.var('BL',x),-m.var('BL',y)))
    if kind=='even': m.c.append((m.var('BL',empty),))
    for a,b,p,j in states:
        n=len(p)+(j is not None)
        if kind=='odd': n-=(z is not None and ((z[0]=='p' and z[1] in p) or (z[0]=='j' and z[1]==j))); free=n in (0,2); bl=False
        elif kind=='even': free=False; bl=True
        else: n+=start; free=n<=1; bl=n==2
        if free: continue
        m.c.append((m.var('FA',a),m.var('FB',b))+((m.var('BL',a),) if bl else ()))
    return dpll(m.c)
def near(P,Q,k,lp,li,lj,gamma,room):
    """Lemma 39. u is the start (f_L = b-2), the end t has distance >= 3 on A. room = b-1-f_L(u) = 1."""
    m=Model(); states=[]
    for p in subsets(P):
        for q in subsets(Q):
            for r in range(k+1):
                for I in combinations(range(k),r):
                    for J in combinations(range(k),r):
                        l=sum(lp[x] for x in q)+sum(li[x] for x in I)-sum(lj[x] for x in J)
                        states.append((trace(p,I,J),trace(tuple(q),I,J),p,q,I,J,l))
    end=next(s for s in states if len(s[2])==P and len(s[3])==Q and len(s[4])==k)
    if end[6]>room or P+k<3: return None
    structure(m,{s[0] for s in states},{s[1] for s in states})
    for t in (states[0],end): m.c+=[(-m.var('FA',t[0]),),(-m.var('FB',t[1]),)]
    part,x=gamma
    for s in states:
        if x in s[2+part] and s[6]<=room and len(s[2])+len(s[4])<=2: m.c.append((m.var('FA',s[0]),m.var('FB',s[1])))
    return dpll(m.c)
if sys.argv[1]=='beta':
    want={'even':{'closed':[(3,0,0),(0,1,3),(0,3,1),(2,1,2),(2,2,1)],'open':[(2,0,0),(2,1,1),(1,2,2),(0,2,2)]}}
    ok=True
    def show(name,res,exp):
        global ok; r='open' if res else 'closed'; ok&=(r==exp); print(f"{name}: {r}{'' if r==exp else '   UNEXPECTED'}")
    for exp,L in want['even'].items():
        for t in L: show(f"even P,I,J={t}",beta('even',*t),exp)
    for t,z,exp in [((3,0,0),None,'closed'),((2,0,0),('p',1),'closed'),((0,3,1),None,'closed'),((2,2,1),None,'closed'),((2,1,1),None,'open'),((1,2,2),None,'open'),((1,2,2),('j',1),'closed')]:
        show(f"odd P,I,J={t} z={z}",beta('odd',*t,z=z),exp)
    for st,t,exp in [(2,(2,0,0),'closed'),(1,(3,0,0),'closed'),(2,(1,1,2),'closed'),(1,(2,1,2),'closed'),(2,(0,1,3),'closed'),(1,(1,1,3),'closed'),(1,(0,1,4),'closed'),(2,(1,1,1),'open'),(1,(0,1,3),'open')]:
        show(f"H start={st} P,I,J={t}",beta('H',*t,start=st),exp)
    print('ALL AS EXPECTED' if ok else 'FAILED')
elif sys.argv[1]=='numbers':
    from fractions import Fraction as F
    grid=[F(i,600) for i in range(1,200)]
    def G(r,c,a,xs): return all((a-2)*(1-s-X)+2*X-(c-a+2)*s>=0 for s in grid for X in (0,xs*s))
    tests={'section 4, part 1':(7,lambda r:all((r-1)*(1-s)>=4-s for s in grid)),
           'section 4, part 2':(8,lambda r:all((r-2)*(1-s)+1>=5-s for s in grid)),
           '(O), and (E) with j = 0':(7,lambda r:G(r,r-1,r-3,1)),
           '(E) with H':(7,lambda r:G(r,r-2,r-3,2)),
           '(E) with some j = 1':(9,lambda r:G(r,r-1,r-4,1))}
    for name,(r0,t) in tests.items():
        assert all(t(r) for r in range(r0,61)); print(f"{name}: holds for r = {r0}..60, just below: {'holds' if t(r0-1) else 'fails'}")
else:
    n=c=0
    from itertools import combinations_with_replacement as cwr
    for P,Q,k in product(range(4),range(3),range(4)):
        if k==3 and P+Q>2: continue
        for lp in cwr((-1,0,1),Q):
            for li in cwr((0,1),k):
                for lj in cwr((0,1),k):
                    for g in [(0,x) for x in range(min(P,1))]+[(1,x) for x in range(Q)]+[(2,x) for x in range(k)]+[(3,x) for x in range(k)]:
                        r=near(P,Q,k,lp,li,lj,g,1)
                        if r is not None: n+=1; c+=r
    print(f"Lemma 39: patterns {n}, open {c}")
