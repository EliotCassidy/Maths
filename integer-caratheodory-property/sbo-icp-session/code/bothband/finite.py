#!/usr/bin/env python3
"""EXACT checks of the finite claims behind Lemmas 43 and 44 and the step with two bases (Lemma 42).
Every claim is decided by a complete search, except 'polygon', which tests exact random instances."""
import sys, random
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr, product
sys.setrecursionlimit(10**6)

def solve(clauses):
    """Complete DPLL. Returns True if satisfiable."""
    def go(cl, true):
        while True:
            unit=None; new=[]
            for c in cl:
                if any(l in true for l in c): continue
                c=tuple(l for l in c if -l not in true)
                if not c: return False
                if len(c)==1 and unit is None: unit=c[0]
                new.append(c)
            cl=new
            if unit is None: break
            true=true|{unit}
        if not cl: return True
        l=min(cl,key=len)[0]
        return go(cl,true|{l}) or go(cl,true|{-l})
    return go([tuple(c) for c in clauses],frozenset())

def cube(p):
    V=range(1<<p); E=[(v,v|1<<i) for v in V for i in range(p) if not v>>i&1]
    alt=[]
    for d in combinations(range(p),3):
        for v in V:
            if any(v>>i&1 for i in d): continue
            q=[v|sum(1<<d[t] for t in range(3) if m>>t&1) for m in range(8)]
            for par in (0,1): alt.append([q[m] for m in range(8) if bin(m).count('1')%2==par])
    return V,E,alt

def even_cube(p, removes, adds, h):
    """n = 2r. Unit i removes a point of H if removes[i], adds one if adds[i]; h = points of H at the start.
    A trace is blocked if it has at most one point in H or is a complement of a row (BL).
    Can all traces of the cube be forbidden or blocked?"""
    V,E,alt=cube(p); f=lambda v:v+1; b=lambda v:v+1+(1<<p)
    eta=lambda v:h+sum((adds[i]-removes[i]) for i in range(p) if v>>i&1)
    c=[(-f(u),-f(v)) for u,v in E]+[(-b(u),-b(v)) for u,v in E]+[tuple(-f(v) for v in a) for a in alt]
    c+=[(f(v),b(v)) for v in V if eta(v)>=2]
    return solve(c)

def odd_cube(p, star):
    """n = 2r+1. Every trace is forbidden or blocked. Traces in 'star' belong to the one row with large epsilon.
    Suppose no two adjacent other permitted traces have different rows. A row holds pairwise adjacent traces,
    so each permitted trace has at most one permitted neighbour outside star. Possible?"""
    V,E,alt=cube(p); f=lambda v:v+1
    c=[(-f(u),-f(v)) for u,v in E]+[tuple(-f(v) for v in a) for a in alt]+[(-f(v),) for v in star]
    for v in V:
        if v in star: continue
        nb=[v^1<<i for i in range(p) if v^1<<i not in star]
        c+=[(f(v),f(x),f(y)) for x,y in combinations(nb,2)]
    return solve(c)

def line_max():
    """Permitted states on a line, both nodes with n = 2r+1. A state has a row on A, on B or on both (0 = none).
    A row holds at most two states. At most one row on each node is large. Two states conflict if they share a row
    or both contain a large row (then the step may be impossible); a large and a small state may conflict as well.
    Largest number of states, all pairs in conflict."""
    best=0
    def conflict(x,y):
        if (x[0] and x[0]==y[0]) or (x[1] and x[1]==y[1]): return True
        return 1 in x or 1 in y          # row 1 is the large one on its node
    def go(S,ka,kb):
        nonlocal best; best=max(best,len(S))
        for a in range(ka+2):
            for b in range(kb+2):
                if not (a or b): continue
                if a and sum(s[0]==a for s in S)==2 or b and sum(s[1]==b for s in S)==2: continue
                s=(a,b)
                if S and s<S[-1]: continue
                if all(conflict(s,t) for t in S): go(S+[s],max(ka,a),max(kb,b))
    go([],1,1); return best

def polygon(trials):
    """Lemma 42: the polygon has a point of total s, and no partner row with heights hv > hw, hw <= 1 cuts it
    when both axis endpoints satisfy the row."""
    R=random.Random(1); bad=0
    for _ in range(trials):
        s=F(R.randint(1,50),100); q=lambda:F(R.randint(1,99),100)*s
        Sv=[R.randint(3,12) for _ in range(R.randint(1,2))]; Sw=[R.randint(3,12) for _ in range(R.randint(1,2))]
        mv=q(); ev=[mv]+[min(mv,q()) for _ in Sv[1:]]; mw=(s-mv)*F(R.randint(1,100),100); ew=[mw]+[min(mw,q()) for _ in Sw[1:]]
        rows=[(c,c-1,c*s-e) for c,e in zip(Sv,ev)]+[(c-1,c,c*s-e) for c,e in zip(Sw,ew)]
        ok=lambda a,b:a>=0 and b>=0 and a+b<=s and all(x*a+y*b<=z for x,y,z in rows)
        bad+=not ok(s-mv,mv)
        full=rows+[(1,1,s),(1,0,None),(0,1,None)]; lines=[(x,y,z if z is not None else 0) for x,y,z in full]
        pts=[]
        for (a,b,c),(d,e,f) in combinations(lines,2):
            D=a*e-b*d
            if D:
                P=((c*e-b*f)/F(D),(a*f-c*d)/F(D))
                if ok(*P): pts.append(P)
        lv=max(a for a,b in pts if b==0); lw=max(b for a,b in pts if a==0)
        for hv,hw in [(1,0),(2,0),(2,1),(5,1),(9,0)]:
            for (x,y,l) in ((hv,hw,lv),(hw,hv,lw)):
                bad+=any(x*a+y*b>hv*l for a,b in pts)
    return bad

ok=True
def claim(text,value,expected):
    global ok; ok&=value==expected; print(f"{text}: {value}{'' if value==expected else '   EXPECTED '+str(expected)}",flush=True)
which=sys.argv[1]
if which=='even':
    for p in (5,4,3):
        n=c=0
        for t in cwr(((0,0),(0,1),(1,0),(1,1)),p):
            rem=[a for a,_ in t]; add=[b for _,b in t]
            # points outside H that enter are missing from the trace, and |A - H| = r, so there are at most h of them
            for h in range(max(sum(rem),p-sum(add)),p+3): n+=1; c+=even_cube(p,rem,add,h)
        claim(f"even cube, p={p}, {n} patterns, all states forbidden or blocked is possible in",c if p==5 else c>0,0 if p==5 else True)
elif which=='odd':
    for p in (4,3):
        c=sum(odd_cube(p,s) for s in [set(),{0},{0,1}])
        claim(f"odd cube, p={p}, no usable adjacent pair is possible in",c if p==4 else c>0,0 if p==4 else True)
    claim("odd cube, p=3 without large row",odd_cube(3,set()),False)
elif which=='line': claim("line, largest number of permitted states",line_max(),6)
elif which=='polygon': claim("polygon, failures in 20000 instances",polygon(20000),0)
print('OK' if ok else 'FAILED')
