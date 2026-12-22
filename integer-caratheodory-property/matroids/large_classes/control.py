"""control.py: the relaxation is not inconsistent by itself.

1. Without the failure condition, every case with at most one critical line per side is satisfiable.
2. Without the conditions excluding M(K4), some case with three critical lines admits a failure, at q = 13.
"""
import time
from z3 import sat
from relax import build, side_cases

C = side_cases(1); res = {}
for i in range(len(C)):
    for j in range(i, len(C)):
        S, a, o = build((C[i], C[j]), 13, fail=False); r = str(S.check()); res[r] = res.get(r, 0) + 1
print('without the failure condition, at most one critical line per side:', res, flush=True)
C = side_cases(3); t0 = time.time()
for i in range(len(C)):
    for j in range(i, len(C)):
        if max(C[i][0], C[j][0]) < 3: continue
        S, a, o = build((C[i], C[j]), 13, sbo=False); S.set('timeout', 30000)
        if S.check() == sat:
            m = S.model()
            print('without M(K4) conditions: failure admitted in case', C[i], C[j], 'with a0, a1 =', m.eval(a[0]), m.eval(a[1]), flush=True)
            raise SystemExit
print('without M(K4) conditions: no failure found', flush=True)
