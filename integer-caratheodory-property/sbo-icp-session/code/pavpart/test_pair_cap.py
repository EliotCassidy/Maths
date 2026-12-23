"""Theorem AP check: K0 min-slack, w at distance 1 from K0, u vertex with u_j != w_j for all j.
z3: can w and u BOTH be weakly captured (by any boxes)?  Expected unsat for every pair.  Also counts pairs."""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); maxpairs = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
tot = sat = nopair = 0
def OVL(w, u):
    # allowed overlap: u & w must equal this (minimal overlap in every block; i.e. |u&w&S_j| = max(0,2c_j-s_j))
    return u & w if all(pc(u & w & b) == max(0, 2 * c - s) for b, (s, c) in zip(INST.blocks, spec)) else -1
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X); INST = inst
    if not X or not inst.fulldim(): continue
    P = zvars(inst)
    for K0 in X[:2]:
        pairs = [(w, u) for w in inst.V if dist(w, K0) == 1 for u in inst.V if (u & w) == OVL(w, u)]
        if not pairs: nopair += 1; print('NOPAIR', X, K0, flush=True); continue
        rng.shuffle(pairs)
        for w, u in pairs[:maxpairs]:
            tot += 1
            s = z3.Solver(); s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
            s.add(zweakcapt(P, w, inst)); s.add(zweakcapt(P, u, inst))
            if s.check() == z3.sat:
                sat += 1; print('SAT', X, K0, w, u, [str(x) for x in getp(s.model(), P)], flush=True)
print(spec, 'pairs', tot, 'both-captured sat', sat, 'K0 without pair', nopair, flush=True)
