"""Paving SBO M1 x arbitrary partition matroid M2: exact (PY)/SS menus on random instances."""
import sys, random, time, os
from lib9 import *
from menu import run
seed = int(sys.argv[1]); N = int(sys.argv[2]); nmin, nmax = int(sys.argv[3]), int(sys.argv[4])
dmin = int(sys.argv[5]) if len(sys.argv) > 5 else 5
menus = tuple(sys.argv[6].split(',')) if len(sys.argv) > 6 else ('PY', 'SS')
rng = random.Random(seed); done = 0
while done < N:
    n = rng.randint(nmin, nmax); r = rng.randint(3, min(5, n - 3))
    hyps = random_paving(n, r, rng, tries=rng.randint(4, 40), sparse=rng.random() < 0.3)
    if not hyps: continue
    B1 = paving_bases(n, r, hyps)
    part = random_partition(n, r, rng)
    if part is None: continue
    blocks, caps = part
    B2 = partition_bases(blocks, caps, n)
    C, V = common(B1, B2, n)
    if len(V) < dmin + 1: continue
    Q0 = Chart(V)
    if Q0.d < dmin or Q0.d > int(os.environ.get("DMAX","6")) or len(V) > int(os.environ.get("VMAX","36")): continue
    s = sbo(B1, n)
    if s != 'SBO': continue
    done += 1
    lab = 'n=%d r=%d hyps=%s blocks=%s caps=%s' % (n, r, hyps, blocks, caps)
    t = time.time()
    Q, Cl, res = run(V, lab, menus=menus, verbose=False)
    print(lab, 'dim', Q.d, 'verts', len(V), 'facets', len(Q.fac),
          {k: (v[0], v[1]) for k, v in res.items()},
          {k: [str(x) for x in Q.ch.from_chart(v[2])] for k, v in res.items() if v[2]}, '%.1fs' % (time.time() - t), flush=True)
