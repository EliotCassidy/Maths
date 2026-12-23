"""capacities: can EVERY pair (w,u) [|w - H0| = 1, u minimal-overlap antipode] have w or u captured...
precisely: is there p where for every pair both w and u are captured?  (i.e. no pair rescues)  Also mode 'nbu': all
vertices in N(H0) and all their antipodes captured."""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
tot = sat = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    P = zvars(inst)
    def ok(w, u): return all(pc(u & w & b) == max(0, 2 * c - s) for b, (s, c) in zip(inst.blocks, spec))
    for K0 in X[:2]:
        W = [w for w in inst.V if dist(w, K0) == 1]
        pairs = [(w, u) for w in W for u in inst.V if ok(w, u)]
        tot += 1
        s = z3.Solver(); s.set('timeout', 600000); s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        cap = {}
        for v in set([a for a, b in pairs] + [b for a, b in pairs]): cap[v] = zweakcapt(P, v, inst)
        s.add([z3.Or(cap[w], cap[u]) for w, u in pairs])   # placeholder replaced below
        s2 = z3.Solver(); s2.set('timeout', 600000); s2.add(zinterior(P, inst)); s2.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        s2.add([z3.And(cap[w], cap[u]) for w, u in pairs])
        r = s2.check()
        if r == z3.sat: sat += 1; print('SAT', X, K0, [str(x) for x in getp(s2.model(), P)], flush=True)
print(spec, 'K0 tested', tot, 'all pairs doubly captured: sat', sat, flush=True)
