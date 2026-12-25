import sys, time
from lps import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
t0 = time.time()
n = nlab = full = summ = 0
for cf in configs_A(spec):
    n += 1; nlab += mult(spec, cf)
    f, _, _ = feasible(spec, cf, 'full')
    s, P, M = feasible(spec, cf, 'sum')
    full += f; summ += s
    if s and not f and summ - full <= 3:
        print('SUMFAILS', cf, M, flush=True)
    if f and full <= 3: print('FULLFEAS', cf, flush=True)
print(spec, 'typeconfigs', n, 'labelled', nlab, 'full-feasible', full, 'sum-relax-feasible', summ, 'time', int(time.time() - t0), flush=True)
