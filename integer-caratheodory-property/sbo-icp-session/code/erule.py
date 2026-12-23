"""Find points where some fractional e has no good vertex; test rules for choosing e."""
import sys, random, time
from collections import Counter
import numpy as np
import splitlat as S, exist as X
rng = random.Random(int(sys.argv[2])); per = int(sys.argv[3]); tlim = float(sys.argv[4]); t0 = time.time()
st = Counter()
def affdim(W):
    if len(W) <= 1: return 0
    return int(np.linalg.matrix_rank(W[1:] - W[0]))
for li, line in enumerate(open(sys.argv[1])):
    if time.time() - t0 > tlim: break
    a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
    C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
    Vall = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    lexmax = -np.array([3.0 ** -i for i in range(n)])
    for s in range(per):
        if rng.random() < 0.3: V = Vall
        else:
            c = np.array([rng.choice([0, 0, 1, -1]) for _ in range(n)]); val = Vall @ c; V = Vall[val == val.max()]
            if len(V) < 4: continue
        k = rng.randint(2, min(len(V), 7)); idx = [rng.randrange(len(V)) for _ in range(k)]
        w = np.ones(k) / k if rng.random() < .5 else np.array([rng.random() for _ in idx]); w = w / w.sum()
        p = (w[:, None] * V[idx]).sum(0)
        es = [e for e in range(n) if 1e-6 < p[e] < 1 - 1e-6]
        if len(es) < 2: continue
        good = {}
        for e in es:
            objs = [lexmax, -lexmax] + [np.array([rng.gauss(0, 1) for _ in range(n)]) for _ in range(5)]
            good[e] = any(X.split_index(n, V, r1, r2, p, e, c) == 1 for c in objs)
        st['points'] += 1
        if all(good.values()): continue
        st['points with a bad e'] += 1
        if not any(good.values()): st['NO GOOD e'] += 1; print('NOGOOD', li, p.tolist(), flush=True); continue
        feats = {}
        for e in es:
            F0 = V[V[:, e] == 0]; F1 = V[V[:, e] == 1]
            d0, d1 = affdim(F0), affdim(F1)
            feats[e] = {'minvert': min(len(F0), len(F1)), 'mindim': min(d0, d1), 'sumdim': d0 + d1,
                        'half': -abs(p[e] - .5), 'maxvert': -max(len(F0), len(F1))}
        for r in ['minvert', 'mindim', 'sumdim', 'half', 'maxvert']:
            best = max(feats[e][r] for e in es); top = [e for e in es if feats[e][r] == best]
            st[r + ' all-top good'] += all(good[e] for e in top)
            st[r + ' some-top good'] += any(good[e] for e in top)
        print('BADE', li, {e: (good[e], feats[e]['minvert'], feats[e]['sumdim']) for e in es}, flush=True)
print(dict(st), flush=True)
