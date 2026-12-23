"""Stress test of Lemma SS: faces of larger SBO pairs, points both random and w/k (integral w)."""
import sys, random, time
from collections import Counter
import numpy as np
import splitlat as S, exist as X
rng = random.Random(int(sys.argv[2])); per_pair = int(sys.argv[3]); tlim = float(sys.argv[4]); t0 = time.time()
st = Counter(); bad = []
for li, line in enumerate(open(sys.argv[1])):
    if time.time() - t0 > tlim: break
    a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
    C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
    Vall = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    lexmax = -np.array([3.0 ** -i for i in range(n)])
    for s in range(per_pair):
        if rng.random() < 0.3: V = Vall
        else:
            c = np.array([rng.choice([0, 0, 1, -1]) for _ in range(n)]); val = Vall @ c; V = Vall[val == val.max()]
            if len(V) < 3: continue
        k = rng.randint(2, min(len(V), 6))
        idx = [rng.randrange(len(V)) for _ in range(k)]
        if rng.random() < 0.5: w = np.ones(k) / k            # p = w/k with integral w (ICP-relevant)
        else: w = np.array([rng.random() for _ in idx]); w /= w.sum()
        p = (w[:, None] * V[idx]).sum(0)
        es = [e for e in range(n) if 1e-6 < p[e] < 1 - 1e-6]
        if not es: continue
        ok = False
        for e in es:
            objs = [lexmax, -lexmax] + [np.array([rng.gauss(0, 1) for _ in range(n)]) for _ in range(2)]
            for c in objs:
                if X.split_index(n, V, r1, r2, p, e, c) == 1: ok = True; break
            if ok: break
        st['points'] += 1; st['ok'] += ok
        if not ok: bad.append((li, p.round(4).tolist())); print('BAD', li, p.round(4).tolist(), flush=True)
    st['pairs'] += 1
print(dict(st), flush=True)
