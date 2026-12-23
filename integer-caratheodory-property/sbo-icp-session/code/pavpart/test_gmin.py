"""Rule G: candidates = neighbours w of min-slack K0 that contain an element of globally minimal p.
z3: can all candidates be weakly captured?  (all tie choices must be captured)
usage: test_gmin.py spec seed ncodes"""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
tot = sat = skip = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    for i0 in range(min(len(X), 3)):
        K0 = X[i0]
        if os.environ.get('POINT') and pc(K0) != len(inst.blocks): skip += 1; continue
        tot += 1
        P = zvars(inst); s = z3.Solver(); s.set('timeout', 600000)
        s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        nbs = [v for v in inst.V if dist(v, K0) == 1]
        for e in range(inst.n):
            ismin = z3.And([P[e] <= P[f] for f in range(inst.n)])
            for w in nbs:
                if w >> e & 1: s.add(z3.Implies(ismin, zweakcapt(P, w, inst)))
        r = s.check()
        if r == z3.sat:
            sat += 1; p = getp(s.model(), P)
            print('SAT K0=', K0, 'X=', X, 'p=', [str(x) for x in p], flush=True)
        elif r != z3.unsat: print('UNKNOWN', flush=True)
print(spec, 'gmin queries', tot, 'sat', sat, 'skip', skip, flush=True)
