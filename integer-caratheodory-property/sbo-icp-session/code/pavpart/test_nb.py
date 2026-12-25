"""Can ALL neighbours (points at distance exactly 1 from K0) of a min-slack box K0 be weakly captured?
usage: test_nb.py spec seed ncodes [mode]   mode: all (default) | big (only w_k in blocks with |S_k - T0_k|>=2)"""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); mode = sys.argv[4] if len(sys.argv) > 4 else 'all'
tot = sat = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    for i0 in range(min(len(X), 3)):
        K0 = X[i0]
        nbs = [v for v in inst.V if dist(v, K0) == 1]
        if mode == 'big':
            def blk(v):
                b = [b for b in inst.blocks if v & b & ~K0][0]; return b
            nbs = [v for v in nbs if pc(blk(v) & ~K0) >= 2]
            if not nbs: continue
        tot += 1
        P = zvars(inst); s = z3.Solver(); s.set('timeout', 600000)
        s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        s.add([zweakcapt(P, w, inst) for w in nbs])
        r = s.check()
        if r == z3.sat:
            sat += 1; p = getp(s.model(), P)
            print('SAT K0=', K0, 'X=', X, 'p=', [str(x) for x in p], flush=True)
        elif r != z3.unsat: print('UNKNOWN', flush=True)
print(spec, mode, 'queries', tot, 'sat', sat, flush=True)
