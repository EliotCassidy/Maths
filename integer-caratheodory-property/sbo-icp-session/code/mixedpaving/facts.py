#!/usr/bin/env python3
"""Checks for mixedpaving_REPORT.md.
 sat    : EXACT. Facts (C), (D), (E) on a paving node, one variable per r-set, complete search.
 count  : EXACT. The case distinction and the constants of Lemma 50, and the averages of section 4."""
import sys
from itertools import combinations
from fractions import Fraction as F
sys.setrecursionlimit(10**6)
def solve(n,clauses):
    """DPLL with occurrence lists. A literal is +-(v+1)."""
    occ={}
    for c in clauses:
        for l in c: occ.setdefault(l,[]).append(c)
    val={}
    def assign(l,trail):
        q=[l]
        while q:
            l=q.pop()
            if val.get(abs(l)) is not None:
                if val[abs(l)]!=(l>0): return False
                continue
            val[abs(l)]=l>0; trail.append(abs(l))
            for c in occ.get(-l,()):
                un=[m for m in c if abs(m) not in val]
                if any(val.get(abs(m))==(m>0) for m in c if abs(m) in val): continue
                if not un: return False
                if len(un)==1: q.append(un[0])
        return True
    def go():
        best=None
        for c in clauses:
            if any(val.get(abs(m))==(m>0) for m in c if abs(m) in val): continue
            un=[m for m in c if abs(m) not in val]
            if best is None or len(un)<len(best): best=un
        if best is None: return True
        for l in (best[0],-best[0]):
            t=[]
            if assign(l,t) and go(): return True
            for v in t: del val[v]
        return False
    for c in clauses:
        if len(c)==1 and not assign(c[0],[]): return False
    return go()
def paving(points,r):
    """Variable = forbidden r-set. An (r+1)-set with two forbidden r-sets has only forbidden ones."""
    ix={frozenset(c):i+1 for i,c in enumerate(combinations(range(points),r))}; cl=[]
    for X in combinations(range(points),r+1):
        S=[ix[frozenset(X)-{e}] for e in X]
        for a,b in combinations(S,2):
            for c in S:
                if c not in (a,b): cl.append((-a,-b,c))
    return ix,cl
ok=True
def say(text,value,expected):
    global ok; ok&=value==expected; print(f"{text}: {'possible' if value else 'impossible'}{'' if value==expected else '   UNEXPECTED'}",flush=True)
if sys.argv[1]=='sat':
    # (C) w allowed, c new: two of the sets w+c-a forbidden
    for r in (3,4,5):
        ix,cl=paving(r+1,r); w=frozenset(range(r)); X=frozenset(range(r+1))
        say(f"(C) r={r}, two forbidden",solve(len(ix),cl+[(-ix[w],),(ix[X-{0}],),(ix[X-{1}],)]),False)
    # (D) w allowed, w-y1+z1 allowed: two forbidden sets w-y1+z1+z2-y
    for r in (3,4,5):
        ix,cl=paving(r+2,r); w=frozenset(range(r)); X=w-{0}|{r,r+1}
        for y,yy in combinations(sorted(w-{0}),2):
            say(f"(D) r={r} y={y},{yy}, two forbidden",solve(len(ix),cl+[(-ix[w],),(-ix[w-{0}|{r}],),(ix[X-{y}],),(ix[X-{yy}],)]),False)
    # (E) disjoint exchanges e_t -> d_t from an allowed w
    def ex_test(m,sets):
        ix,cl=paving(2*m,m); w=frozenset(range(m)); ex=lambda S:w-set(S)|{m+t for t in S}
        return solve(len(ix),cl+[(-ix[w],)]+[(ix[ex(p)],) for p in sets])
    say("(E) three exchanges, all pairs and the triple forbidden",ex_test(3,[*combinations(range(3),2),(0,1,2)]),False)
    say("(E) the same with a fourth pair of points fixed on each side",ex_test(4,[*combinations(range(3),2),(0,1,2)]),False)
    say("(E) control: four exchanges, only all pairs forbidden",ex_test(4,combinations(range(4),2)),True)
else:
    # Lemma 50(2): K halves of each kind. y0,y1 removing halves of cost 0,1; z0,z1 adding ones of cost 0,-1; q pure units of cost -1.
    def largest(c0):
        best=0
        for K in range(1,60):
            open_=False
            for y0 in range(K+1):
                for z1 in range(K+1):
                    for q in range(0,3):                       # q >= 3 gives room
                        if y0>=8 and K>=5 or z1>=5 and K>=8: continue
                        if (K-y0)-z1-q<=c0+2: open_=True       # total cost at most c0+2
            if open_: best=K
        return best
    for c0 in range(1,9):
        K=largest(c0); D=4+K+1; need=next(M for M in range(1,400) if all((1-2*s/(2+c0))*(m-D)>=s*m for m in range(M,M+200) for s in (F(1,2),F(1,3),F(1,10))))
        print(f"c0={c0}: at most {K} halves, D={D}, contradiction from height {need}")
        ok&=K==15+c0
        if c0==4: ok&=(K,D,need)==(19,24,60)
print('OK' if ok else 'FAILED')
