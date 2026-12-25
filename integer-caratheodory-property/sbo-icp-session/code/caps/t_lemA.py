"""Abstract Lemma A''' (sparse, capacities): M2-bases w,u (w&u=0), codewords x != x' (|x^x'|>=4, w,u not in {x,x'}),
p in int prod Delta with s_x, s_x' > 0.  Can x capture w AND x' capture u?  (Other codewords only shrink the p-region,
so infeasibility here proves Lemma A''' for every code.)   Also variant B: single x captures both w and u
(then Lemma B''' needs x0).   usage: t_lemA.py spec [B]"""
import sys, itertools
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
modeB = len(sys.argv) > 2 and sys.argv[2] == 'B'
inst = Inst(spec, [])
B = inst.M2B; n = inst.n
P = zvars(inst)
def capt(v, x):
    d = pc(v & ~x)
    if d < 3: return None
    m = zterms(P, v, inst)
    sx = zslack(P, x, inst)
    return z3.And([sx < (d - 1) * t for t in m])
base = []
for b, (s, c) in zip(inst.blocks, spec):
    el = [e for e in range(n) if b >> e & 1]
    base.append(z3.Sum([P[e] for e in el]) == c); base += [z3.And(P[e] > 0, P[e] < 1) for e in el]
x = B[0]   # WLOG by symmetry of prod of hypersimplices (transitive on M2-bases)
tot = sat = 0; seen = set()
for xp in B:
    if modeB and xp != x: continue
    if not modeB and pc(x ^ xp) < 4: continue
    for w in B:
        if w in (x, xp) or pc(w & ~x) < 3: continue
        for u in B:
            if u & w or u in (x, xp) or pc(u & ~xp) < 3: continue
            tot += 1
            s = z3.Solver(); s.add(base); s.add(zslack(P, x, inst) > 0, zslack(P, xp, inst) > 0)
            s.add(capt(w, x)); s.add(capt(u, xp))
            if s.check() == z3.sat:
                sat += 1
                if sat <= 5: print('SAT x', bin(x), 'xp', bin(xp), 'w', bin(w), 'u', bin(u), [str(c) for c in getp(s.model(), P)], flush=True)
                D = tuple(j for j, bb in enumerate(inst.blocks) if (x & bb) != (xp & bb))
                seen.add(D)
print(spec, 'B' if modeB else 'A', 'configs', tot, 'sat', sat, 'differing-block patterns of sat', sorted(seen), flush=True)
