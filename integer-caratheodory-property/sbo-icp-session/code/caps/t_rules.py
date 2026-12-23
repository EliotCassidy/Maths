"""Evaluate candidate apex rules at 'hard' interior points (z3: a random large subset of vertices forced captured).
Rules (exact true first exit):  NB_any: some neighbour of some min-slack x0 is good; NB_all: for every min-slack x0
some neighbour is good; MINM: some vertex minimising m_v is good; ANY: some vertex good.
usage: t_rules.py spec seed ncodes pts_per_code"""
import sys, time
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); K = int(sys.argv[4])
SBOONLY = int(os.environ.get("SBOONLY", "0"))
cnt = dict(codes=0, pts=0, NB_any=0, NB_all=0, MINM=0, ANY=0); t0 = time.time()
for it in range(N):
    X = greedy_code(spec, rng) if rng.random() < 0.5 else random_code(spec, rng, tries=rng.randint(3, 60))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    sb = inst_sbo(inst)
    if SBOONLY and sb != 'SBO': continue
    cnt['codes'] += 1; P = zvars(inst)
    for k in range(K):
        frac = rng.choice([0.05, 0.1, 0.2, 0.3, 0.4, 0.5])
        S = [v for v in inst.V if rng.random() < frac]
        s = z3.Solver(); s.set('timeout', 60000); s.add(zinterior(P, inst))
        for v in S: s.add(zweakcapt(P, v, inst))
        if s.check() != z3.sat: continue
        p = getp(s.model(), P)
        if not interior(p, inst): continue
        cnt['pts'] += 1
        good = {v for v in inst.V if true_good(p, v, inst)}
        sl = {x: slack(p, x, inst) for x in X}; s0 = min(sl.values()); X0 = [x for x in X if sl[x] == s0]
        nbok = [any(pc(w & ~x0) == 1 for w in good) for x0 in X0]
        mm = min(mv(p, v, inst) for v in inst.V); MV = [v for v in inst.V if mv(p, v, inst) == mm]
        res = dict(NB_any=any(nbok), NB_all=all(nbok), MINM=any(v in good for v in MV), ANY=bool(good))
        for key, val in res.items():
            if not val:
                cnt[key] += 1
                print('FAIL', key, sb, 'X=', X, 'p=', [str(c) for c in p], 'frac', frac, flush=True)
print(spec, cnt, 'time', int(time.time() - t0), flush=True)
