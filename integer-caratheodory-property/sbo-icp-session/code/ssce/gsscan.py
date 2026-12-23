import sys, numpy as np
from gensplit import GS
d = int(sys.argv[1]); fn = sys.argv[2]; ns = int(sys.argv[3])
rng = np.random.default_rng(5)
for m in map(int, open(fn)):
    V = [tuple((x >> j) & 1 for j in range(d)) for x in range(1 << d) if m >> x & 1]
    g = GS(V); nb = sum(1 for p in g.pairs if p[2] > 1)
    if nb == 0: continue
    A = np.array(V, float); hits = 0; ex = None
    for _ in range(ns):
        w = rng.dirichlet([0.7] * len(V)); r = 0.98 * (w @ A) + 0.02 * A.mean(0); t = rng.uniform(0.02, 0.98)
        s = g.status(r, t)
        if s != 'G': hits += 1; ex = (list(np.round(r, 4)), round(t, 4), s)
    print(m, len(V), 'pairs', len(g.pairs), 'badpairs', nb, 'allbad', hits, ex, flush=True)
