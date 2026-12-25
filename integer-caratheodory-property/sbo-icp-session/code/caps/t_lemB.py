"""Abstract Lemma B''' (sparse, capacities): codewords x0 != x (|x0^x|>=4), w = x0 - f + g (same block), u M2-basis
with u&w = 0, u not in {x0,x}; p in int prod Delta with 0 < s_x0 <= s_x.  Can x capture both w and u?
(Other codewords only shrink the region; infeasibility proves Lemma B''' for every code of this spec.)
usage: t_lemB.py spec"""
import sys
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
inst = Inst(spec, []); B = inst.M2B; n = inst.n; P = zvars(inst)
def capt(v, x):
    d = pc(v & ~x)
    if d < 3: return None
    sx = zslack(P, x, inst)
    return z3.And([sx < (d - 1) * t for t in zterms(P, v, inst)])
base = []
for b, (s, c) in zip(inst.blocks, spec):
    el = [e for e in range(n) if b >> e & 1]
    base.append(z3.Sum([P[e] for e in el]) == c); base += [z3.And(P[e] > 0, P[e] < 1) for e in el]
x0 = B[0]; tot = sat = 0
for x in B:
    if pc(x ^ x0) < 4: continue
    for w in B:
        if pc(w & ~x0) != 1 or pc(w & ~x) < 3: continue
        for u in B:
            if u & w or u in (x0, x) or pc(u & ~x) < 3: continue
            tot += 1
            s = z3.Solver(); s.add(base); s.add(zslack(P, x0, inst) > 0, zslack(P, x0, inst) <= zslack(P, x, inst))
            s.add(capt(w, x)); s.add(capt(u, x))
            if s.check() == z3.sat:
                sat += 1
                if sat <= 3: print('SAT x0', bin(x0), 'x', bin(x), 'w', bin(w), 'u', bin(u), [str(c) for c in getp(s.model(), P)], flush=True)
print(spec, 'B configs', tot, 'sat', sat, flush=True)
