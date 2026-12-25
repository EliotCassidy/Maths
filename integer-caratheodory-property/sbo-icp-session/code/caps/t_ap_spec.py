"""Exhaustive abstract check of Lemmas A''' and B''' for a spec (sparse paving x partition with capacities).
A''': M2-bases w,u (w&u=0), x != x' with |x^x'|>=4, w,u not in {x,x'}, p in int prod Delta, s_x,s_x'>0,
      x captures w (|w-x|>=3), x' captures u.  Infeasible for all configs => Lemma A''' for every code.
B''': x0 != x (|x0^x|>=4), w = x0-f+g, u&w=0, u not in {x0,x}, 0 < s_x0 <= s_x, x captures w and u.
x (resp. x0) is fixed WLOG: Aut(prod of hypersimplices) = prod of symmetric groups (and permutations of equal
blocks) acts transitively on M2-bases, and every condition is invariant.  usage: t_ap_spec.py spec"""
import sys, time
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
inst = Inst(spec, []); B = inst.M2B; n = inst.n; P = zvars(inst)
t0 = time.time()
def capt(v, x):
    d = pc(v & ~x); sx = zslack(P, x, inst)
    return z3.And([sx < (d - 1) * t for t in zterms(P, v, inst)])
S = z3.Solver()
for b, (s, c) in zip(inst.blocks, spec):
    el = [e for e in range(n) if b >> e & 1]
    S.add(z3.Sum([P[e] for e in el]) == c); S.add([z3.And(P[e] > 0, P[e] < 1) for e in el])
x = B[0]
cA = fA = 0
for xp in B:
    if pc(x ^ xp) < 4: continue
    for w in B:
        if w in (x, xp) or pc(w & ~x) < 3: continue
        for u in B:
            if u & w or u in (x, xp) or pc(u & ~xp) < 3: continue
            cA += 1
            S.push(); S.add(zslack(P, x, inst) > 0, zslack(P, xp, inst) > 0, capt(w, x), capt(u, xp))
            if S.check() == z3.sat:
                fA += 1
                if fA <= 3: print('A-FEAS', bin(x), bin(xp), bin(w), bin(u), [str(c) for c in getp(S.model(), P)], flush=True)
            S.pop()
x0 = B[0]; cB = fB = 0
for xx in B:
    if pc(xx ^ x0) < 4: continue
    for w in B:
        if pc(w & ~x0) != 1 or pc(w & ~xx) < 3: continue
        for u in B:
            if u & w or u in (x0, xx) or pc(u & ~xx) < 3: continue
            cB += 1
            S.push(); S.add(zslack(P, x0, inst) > 0, zslack(P, x0, inst) <= zslack(P, xx, inst), capt(w, xx), capt(u, xx))
            if S.check() == z3.sat:
                fB += 1
                if fB <= 3: print('B-FEAS', bin(x0), bin(xx), bin(w), bin(u), [str(c) for c in getp(S.model(), P)], flush=True)
            S.pop()
print(spec, 'A configs', cA, 'feasible', fA, '| B configs', cB, 'feasible', fB, '| time', int(time.time() - t0), flush=True)
