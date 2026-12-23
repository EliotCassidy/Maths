"""K3c' test: x0 min slack; are ALL vertices w with |w - x0| = 1 (weakly) captured at some interior p?
Variants via NBMODE: all (every neighbour), hyp (only neighbours exchanging inside blocks with c>=2),
simp (only inside blocks with c=1).   usage: t_nb.py spec seed N"""
import sys, time
from lib13 import *
from confs import pasch, fano
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
SBOONLY = int(os.environ.get("SBOONLY", "0")); MODE = os.environ.get("NBMODE", "all")
cnt = dict(x0=0, sat=0, sbo_inst=0, inst=0, nonb=0); t0 = time.time()
for it in range(N):
    X = greedy_code(spec, rng) if rng.random() < 0.5 else random_code(spec, rng, tries=rng.randint(3, 60))
    if rng.random() < 0.3: X = [x for x in X if rng.random() < 0.8]
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    sb = inst_sbo(inst) if (SBOONLY or True) else ''
    if SBOONLY and sb != 'SBO': continue
    cnt['inst'] += 1; cnt['sbo_inst'] += sb == 'SBO'
    tag = ('P' if pasch(X, inst.r) else '-') + ('F' if fano(X, inst.r) else '-')
    cnt[tag] = cnt.get(tag, 0) + 1
    P = zvars(inst)
    for x0 in X:
        cnt['x0'] += 1
        def ok(w):
            if pc(w & ~x0) != 1: return False
            j = next(j for j, b in enumerate(inst.blocks) if w & ~x0 & b)
            s, c = spec[j]
            return MODE == 'all' or (MODE == 'hyp' and 2 <= c <= s - 2) or (MODE == 'simp' and c in (1, s - 1))
        W = [w for w in inst.V if ok(w)]
        if not W: cnt['nonb'] += 1; continue
        s = z3.Solver(); s.set('timeout', 600000)
        s.add(zinterior(P, inst)); s.add([zslack(P, x0, inst) <= zslack(P, H, inst) for H in X])
        for w in W: s.add(zweakcapt(P, w, inst))
        r = s.check()
        if r == z3.sat:
            cnt['sat'] += 1; p = getp(s.model(), P)
            cnt['sat_'+tag] = cnt.get('sat_'+tag, 0) + 1
            print('SAT', sb, tag, 'X=', X, 'x0=', x0, 'p=', [str(c) for c in p], 'anygood', any(true_good(p, v, inst) for v in inst.V), flush=True)
print(spec, MODE, cnt, 'time', int(time.time() - t0), flush=True)
