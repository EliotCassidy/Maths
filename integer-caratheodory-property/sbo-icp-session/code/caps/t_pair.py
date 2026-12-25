"""Conjecture AP-c (sparse, s_j>=2c_j): x0 min slack, w=x0-f+g vertex, u vertex with u&w=0.
Q1 (per pair): both captured?   Q2 (per x0): all pairs doubly captured?
usage: t_pair.py spec seed N maxpairs"""
import sys, time
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); maxpairs = int(sys.argv[4])
SBOONLY = int(os.environ.get("SBOONLY", "0"))
tot = sat = nopair = allfail = nx0 = 0; t0 = time.time()
for it in range(N):
    X = greedy_code(spec, rng) if rng.random() < 0.5 else random_code(spec, rng, tries=rng.randint(3, 60))
    if rng.random() < 0.3: X = [x for x in X if rng.random() < 0.8]
    inst = Inst(spec, X)
    if SBOONLY and inst_sbo(inst) != "SBO": continue
    if not X or not inst.fulldim(): continue
    P = zvars(inst); Vs = set(inst.V)
    for x0 in rng.sample(X, min(2, len(X))):
        nx0 += 1
        W = [w for w in inst.V if pc(w & ~x0) == 1]
        pairs = [(w, u) for w in W for u in inst.V if u & w == 0]
        if not pairs: nopair += 1; print('NOPAIR', X, x0, flush=True); continue
        base = zinterior(P, inst) + [zslack(P, x0, inst) <= zslack(P, H, inst) for H in X]
        s = z3.Solver(); s.add(base)
        for v in set([w for w, u in pairs] + [u for w, u in pairs]): s.add(zweakcapt(P, v, inst))
        if s.check() == z3.sat:
            allfail += 1; print('ALLFAIL', X, x0, [str(c) for c in getp(s.model(), P)], flush=True)
        rng.shuffle(pairs)
        for w, u in pairs[:maxpairs]:
            tot += 1
            s = z3.Solver(); s.add(base); s.add(zweakcapt(P, w, inst)); s.add(zweakcapt(P, u, inst))
            if s.check() == z3.sat:
                sat += 1; print('SAT', X, x0, w, u, [str(c) for c in getp(s.model(), P)], flush=True)
print(spec, 'x0', nx0, 'pairs', tot, 'both-captured', sat, 'x0-allfail', allfail, 'nopair', nopair, 'time', int(time.time() - t0), flush=True)
