"""Deterministic vertex rules for Lemma SS: lexicographic max/min of q1 in element order."""
import sys, random
from collections import Counter
import numpy as np
import splitlat as S, exist as X
rng = random.Random(int(sys.argv[2])); st = Counter()
for li, line in enumerate(open(sys.argv[1])):
    a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
    C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
    Vall = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    lexmax = -np.array([3.0 ** -i for i in range(n)]); lexmin = -lexmax
    for s in range(int(sys.argv[3])):
        if rng.random() < 0.3: V = Vall
        else:
            c = np.array([rng.choice([0, 0, 0, 1, -1]) for _ in range(n)]); val = Vall @ c; V = Vall[val == val.max()]
            if len(V) < 3: continue
        k = rng.randint(2, len(V)); idx = rng.sample(range(len(V)), k)
        w = np.array([rng.random() for _ in idx]); w /= w.sum(); p = (w[:, None] * V[idx]).sum(0)
        es = [e for e in range(n) if 1e-6 < p[e] < 1 - 1e-6]
        if not es: continue
        res = {e: (X.split_index(n, V, r1, r2, p, e, lexmax), X.split_index(n, V, r1, r2, p, e, lexmin)) for e in es}
        st['points'] += 1
        st['first e, lexmax ok'] += res[es[0]][0] == 1
        st['every e, lexmax ok'] += all(v[0] == 1 for v in res.values())
        st['every e, lexmax or lexmin ok'] += all(1 in v for v in res.values())
        st['some e, lexmax ok'] += any(v[0] == 1 for v in res.values())
print(dict(st))
