"""Class K' : M1 sparse paving whose circuit-hyperplanes are transversals X (a distance->=2 code in prod [s_k]),
M2 = partition matroid with capacity-1 blocks of sizes s_k.  Exact menus (PY, SS, J) on SBO instances."""
import sys, random, itertools, time, os
from lib9 import *
from menu import run
seed = int(sys.argv[1]); N = int(sys.argv[2]); sizes = list(map(int, sys.argv[3].split(',')))
menus = tuple(sys.argv[4].split(',')) if len(sys.argv) > 4 else ('PY',)
minX = int(sys.argv[5]) if len(sys.argv) > 5 else 3
rng = random.Random(seed)
n = sum(sizes); r = len(sizes)
blocks = []; o = 0
for s in sizes: blocks.append(list(range(o, o + s))); o += s
T = [sum(1 << c for c in ch) for ch in itertools.product(*blocks)]
done = 0; tries = 0
while done < N:
    tries += 1
    order = T[:]; rng.shuffle(order); X = []
    target = rng.randint(minX, len(T))
    for t in order:
        if len(X) >= target: break
        if all(pc(t & x) <= r - 2 for x in X): X.append(t)
    if len(X) < minX: continue
    B1 = paving_bases(n, r, X)
    if sbo(B1, n) != 'SBO': continue
    V = [tuple((t >> i) & 1 for i in range(n)) for t in T if t not in X]
    done += 1; t0 = time.time()
    Q, Cl, res = run(V, 'K', menus=menus, verbose=False)
    print('sizes', sizes, '#X', len(X), 'X', X, 'dim', Q.d, 'verts', len(V), 'facets', len(Q.fac),
          {k: (v[0], v[1]) for k, v in res.items()},
          {k: [str(x) for x in Q.ch.from_chart(v[2])] for k, v in res.items() if v[2]}, '%.1fs' % (time.time() - t0), flush=True)
