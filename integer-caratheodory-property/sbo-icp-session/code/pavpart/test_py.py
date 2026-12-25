"""(PY) search: random paving families for spec; z3 weak query; if sat, strong query and SBO of the canonical matroid.
usage: test_py.py spec seed ncodes   spec like 3:1,2:1,2:1"""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
cnt = dict(tot=0, weak=0, strong=0, strongSBO=0)
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    cnt['tot'] += 1
    r, p = py_query(inst, strong=False, timeout=600000)
    if r != 'sat': continue
    cnt['weak'] += 1
    r2, p2 = py_query(inst, strong=True, timeout=600000)
    if r2 == 'sat':
        cnt['strong'] += 1
        sb = inst.sbo()
        assert interior(p2, inst) and not any(true_good(p2, v, inst) for v in inst.V)
        if sb == 'SBO': cnt['strongSBO'] += 1
        print('STRONGFAIL', sb, 'X=', X, 'p=', [str(x) for x in p2], flush=True)
print(spec, cnt, flush=True)
