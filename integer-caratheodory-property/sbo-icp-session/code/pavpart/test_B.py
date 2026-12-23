"""Generalised Lemma B': K0 min-slack, w neighbour of K0 (dist 1), wbar vertex differing from w in every block.
Can a single K1 != K0 capture both w and wbar?  sat count; prints examples."""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
tot = sat = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if len(X) < 2 or not inst.fulldim(): continue
    P = zvars(inst)
    for K0 in X[:2]:
        nbs = [v for v in inst.V if dist(v, K0) == 1]
        for w in nbs:
            for u in inst.V:
                if u & w: continue
                for K in X:
                    if K == K0 or dist(w, K) < 3 or dist(u, K) < 3: continue
                    tot += 1
                    s = z3.Solver(); s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
                    s.add([zslack(P, K, inst) < (dist(w, K) - 1) * t for t in zterms(P, w, inst)])
                    s.add([zslack(P, K, inst) < (dist(u, K) - 1) * t for t in zterms(P, u, inst)])
                    if s.check() == z3.sat:
                        sat += 1
                        if sat <= 5: print('SAT X=', X, 'K0=', K0, 'w=', w, 'u=', u, 'K=', K, [str(x) for x in getp(s.model(), P)], flush=True)
print(spec, 'B-tests', tot, 'sat', sat, flush=True)
