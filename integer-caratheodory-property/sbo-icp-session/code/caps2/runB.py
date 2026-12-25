import sys, time
from lpsB import *
from fractions import Fraction as Fr
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rel = [(Fr(k), Fr(l)) for k, l in (a.split('/') if False else a.split(',') for a in sys.argv[2:])] if len(sys.argv) > 2 else []
t0 = time.time(); n = 0; full = 0; rf = [0] * len(rel)
for cf in configs_B(spec):
    n += 1; f = feasB(spec, cf); full += f
    for i, (k, l) in enumerate(rel):
        r = feasB(spec, cf, mode='rel', kap=k, lam=l); rf[i] += r
        if r and rf[i] <= 2: print('RELFEAS', (k, l), cf, flush=True)
print(spec, 'B-typeconfigs', n, 'full-feasible', full, 'relax-feasible', dict(zip(map(str, rel), rf)), int(time.time() - t0), 's', flush=True)
