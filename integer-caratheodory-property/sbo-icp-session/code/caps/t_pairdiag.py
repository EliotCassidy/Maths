"""Diagnose AP-c failures: which of Lemma A''' (x != x' capture w,u) / Lemma B''' (one x != x0 captures both) fails.
z3 queries per pair: QA: exists p int, x0 min, x captures w, x' captures u, x != x' (for the pair, any x,x').
QB: exists p int, x0 min slack, single x captures both.  Also classify by blocks where x,x' differ.
usage: t_pairdiag.py spec seed N maxpairs"""
import sys, time
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); maxpairs = int(sys.argv[4])
SBOONLY = int(os.environ.get("SBOONLY", "0")); NOMIN = int(os.environ.get("NOMIN", "0"))
def capt(P, v, x, inst):
    d = dist(v, x)
    if d < 3: return z3.BoolVal(False)
    return z3.And([zslack(P, x, inst) < (d - 1) * t for t in zterms(P, v, inst)])
cnt = dict(pairs=0, A=0, Asame_blocks1=0, B=0, Bx0=0)
for it in range(N):
    X = greedy_code(spec, rng) if rng.random() < 0.5 else random_code(spec, rng, tries=rng.randint(3, 60))
    if rng.random() < 0.3: X = [x for x in X if rng.random() < 0.8]
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    if SBOONLY and inst_sbo(inst) != 'SBO': continue
    P = zvars(inst)
    for x0 in rng.sample(X, min(2, len(X))):
        W = [w for w in inst.V if pc(w & ~x0) == 1]
        pairs = [(w, u) for w in W for u in inst.V if u & w == 0]
        rng.shuffle(pairs)
        base = zinterior(P, inst) + ([] if NOMIN else [zslack(P, x0, inst) <= zslack(P, H, inst) for H in X])
        for w, u in pairs[:maxpairs]:
            cnt['pairs'] += 1
            for x in X:
                for xp in X:
                    if dist(w, x) < 3 or dist(u, xp) < 3: continue
                    s = z3.Solver(); s.add(base); s.add(capt(P, w, x, inst)); s.add(capt(P, u, xp, inst))
                    if s.check() == z3.sat:
                        if x == xp:
                            cnt['B'] += 1
                            if x == x0: cnt['Bx0'] += 1
                            print('B', X, x0, w, u, x, [str(c) for c in getp(s.model(), P)], flush=True)
                        else:
                            cnt['A'] += 1
                            Dbl = [j for j, b in enumerate(inst.blocks) if (x & b) != (xp & b)]
                            if len(Dbl) == 1: cnt['Asame_blocks1'] += 1
                            print('A', X, x0, w, u, x, xp, 'Dblocks', Dbl, [str(c) for c in getp(s.model(), P)], flush=True)
print(spec, cnt, flush=True)
