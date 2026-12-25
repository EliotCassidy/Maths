"""Class K (M1 sparse paving with transversal circuit-hyperplanes X, M2 = pairs): V = {0,1}^m minus X,
X a code with min distance >= 2 and (N) (no 3-face of the cube with 4 points of X)  [(N) <=> IDP in K].
Sample interior points, report per-coordinate failures and maxsim."""
import numpy as np, sys, random, itertools, time
from fast import *
from tsamp import targeted_points
import exact
m = int(sys.argv[1]); seed = int(sys.argv[2]); trials = int(sys.argv[3]); ns = int(sys.argv[4])
R = random.Random(seed); rng = np.random.default_rng(seed); N = 1 << m
def okN(X, y):
    # adding y keeps (N)? check every 3-face containing y
    for T in itertools.combinations(range(m), 3):
        base = y & ~sum(1 << i for i in T)
        cnt = sum(1 for s in range(8) if (base | sum(1 << T[i] for i in range(3) if s >> i & 1)) in X)
        if cnt >= 3: return False   # with y it would be 4
    return True
best = 0; seen = set(); t0 = time.time()
for tr in range(trials):
    X = set(); order = list(range(N)); R.shuffle(order); target = R.randint(4, N // 4)
    for y in order:
        if len(X) >= target: break
        if any((y ^ (1 << i)) in X for i in range(m)): continue
        if not okN(X, y): continue
        X.add(y)
    key = frozenset(X)
    if key in seen: continue
    seen.add(key)
    V = [tuple((x >> j) & 1 for j in range(m)) for x in range(N) if x not in X]
    Q, inp = build_input(V)
    P = np.vstack([samples(V, ns // 2, rng, 0.4), samples(V, ns // 2, rng, 1.0)]); P = 0.99 * P + 0.01 * np.mean(np.array(V, float), 0)
    Pt, nb = targeted_points(V, inp, rng, 10, 40)
    if min(nb) == 0: continue
    P = np.vstack([P, 0.999 * Pt + 0.001 * np.mean(np.array(V, float), 0)]) if len(Pt) else P
    out = run(V, P, inp)
    co = [o.count('B') for o in out]; mx = max(co); fails = [sum(o[e] == 'B' for o in out) for e in range(m)]
    if mx >= 2 or sum(f > 0 for f in fails) >= 3:
        print('tr', tr, '|X|', len(X), 'X', sorted(X), 'fails', fails, 'maxsim', mx, flush=True)
    if mx >= m - 1:
        for i in [i for i in range(len(P)) if co[i] == mx][:2]:
            p = exact.rationalize(P[i], 400)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nb = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY', sorted(X), [str(x) for x in p], 'exact bad', nb, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
    best = max(best, mx)
    if tr % 50 == 0: print('progress', tr, 'distinct', len(seen), 'best', best, round(time.time() - t0), flush=True)
print('DONE distinct', len(seen), 'best maxsim', best)
