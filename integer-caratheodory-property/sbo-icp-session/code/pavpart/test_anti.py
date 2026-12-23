"""Generalised Lemma A': w, wbar vertices differing in every block; K captures w, K' != K captures wbar.  sat?"""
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
    pairs = [(v, u) for v in inst.V for u in inst.V if v < u and v & u == 0]
    rng.shuffle(pairs)
    for v, u in pairs[:6]:
        for K in X:
            for K2 in X:
                if K == K2: continue
                dv, du = dist(v, K), dist(u, K2)
                if dv < 3 or du < 3: continue
                tot += 1
                s = z3.Solver(); s.add(zinterior(P, inst))
                s.add([zslack(P, K, inst) < (dv - 1) * t for t in zterms(P, v, inst)])
                s.add([zslack(P, K2, inst) < (du - 1) * t for t in zterms(P, u, inst)])
                if s.check() == z3.sat:
                    sat += 1
                    if sat <= 3: print('SAT', X, v, u, K, K2, [str(x) for x in getp(s.model(), P)], flush=True)
print(spec, 'antipodal pairs tested', tot, 'sat', sat, flush=True)
