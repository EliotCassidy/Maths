"""EXACT dim-5 sweep: for every mask, coordinates with no bad full-dim join never fail; if every coordinate has
a bad full-dim join, decide with z3 whether some interior point fails at all coordinates (z3full.all_fail)."""
import sys, time, subprocess
from fast import build_input, JN
from z3full import all_fail
d = int(sys.argv[1]); part = int(sys.argv[2]); nparts = int(sys.argv[3]); fn = sys.argv[4]
masks = [int(l) for l in open(fn)]; N = 1 << d
t0 = time.time(); cnt = ncand = nsat = 0
for it, m in enumerate(masks):
    if it % nparts != part: continue
    cnt += 1
    V = [tuple((x >> j) & 1 for j in range(d)) for x in range(N) if m >> x & 1]
    Q, inp = build_input(V)
    out = subprocess.run([JN, 'list'], input=inp, capture_output=True, text=True).stdout
    nb = [int(l.split()[5]) for l in out.split('\n') if l.startswith('e ')]
    if len(nb) < d or min(nb) == 0: continue
    ncand += 1
    r, p, info = all_fail(V, hint=True)
    if r != 'unsat': nsat += 1
    print('C', m, len(V), r, p and [str(x) for x in p], 'nbad', nb, flush=True)
    if cnt % 200 == 0: print('progress', cnt, ncand, nsat, '%.0f' % (time.time() - t0), flush=True)
print('DONE', cnt, 'cand', ncand, 'nonunsat', nsat, '%.0f' % (time.time() - t0), flush=True)
