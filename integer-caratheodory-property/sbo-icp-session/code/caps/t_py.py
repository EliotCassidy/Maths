"""(PY) search for sparse paving x partition with capacities (no SBO imposed).
usage: t_py.py spec seed N [greedy|random|mix]"""
import sys, time
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); mode = sys.argv[4] if len(sys.argv) > 4 else 'mix'
cnt = dict(tot=0, weak=0, strong=0, strongSBO=0, timeout=0)
t0 = time.time()
for it in range(N):
    m = mode if mode != 'mix' else rng.choice(['greedy', 'random'])
    X = greedy_code(spec, rng) if m == 'greedy' else random_code(spec, rng, tries=rng.randint(3, 60))
    if m == 'greedy' and rng.random() < 0.5:  # thin out a maximal code a bit
        X = [x for x in X if rng.random() < 0.8]
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    cnt['tot'] += 1
    r, p = py_query(inst, strong=False, timeout=900000)
    if r == 'unknown': cnt['timeout'] += 1; continue
    if r != 'sat': continue
    cnt['weak'] += 1
    r2, p2 = py_query(inst, strong=True, timeout=900000)
    if r2 == 'sat':
        cnt['strong'] += 1
        sb = inst_sbo(inst)
        assert interior(p2, inst) and not any(true_good(p2, v, inst) for v in inst.V)
        if sb == 'SBO': cnt['strongSBO'] += 1
        print('STRONGFAIL', sb, 'X=', X, 'p=', [str(x) for x in p2], flush=True)
    else:
        print('WEAKONLY', r2, 'X=', X, flush=True)
print(spec, mode, cnt, 'time', int(time.time() - t0), flush=True)
