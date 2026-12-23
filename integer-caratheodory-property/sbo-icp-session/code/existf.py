"""Split-lattice test on random faces G of P (V restricted to the vertices of G)."""
import sys, random
from collections import Counter
import numpy as np
import splitlat as S, exist as X
rng = random.Random(int(sys.argv[2])); samples = int(sys.argv[3]); objs = int(sys.argv[4])
st = Counter(); bad = []
for li, line in enumerate(open(sys.argv[1])):
    a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
    C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
    Vall = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    pfail = 0
    for s in range(samples):
        if rng.random() < 0.3: V = Vall
        else:
            c = np.array([rng.choice([0, 0, 0, 1, -1]) for _ in range(n)]); val = Vall @ c
            V = Vall[val == val.max()]
            if len(V) < 3: continue
        k = rng.randint(2, len(V)); idx = rng.sample(range(len(V)), k)
        w = np.array([rng.random() for _ in idx]); w /= w.sum(); p = (w[:, None] * V[idx]).sum(0)
        per = {}
        for e in range(n):
            if 1e-6 < p[e] < 1 - 1e-6:
                per[e] = [X.split_index(n, V, r1, r2, p, e, np.array([rng.gauss(0, 1) for _ in range(n)])) for _ in range(objs)]
        if not per: continue
        ok = any(1 in v for v in per.values()); st['points'] += 1; st['ok'] += ok
        if not ok: pfail += 1; bad.append((li, len(V), p.round(3).tolist(), per))
    st['pairs'] += 1; st['pairs with failure'] += pfail > 0
print(dict(st))
for b in bad[:4]: print(b)
