import numpy as np, sys, time
from fast import *
import exact
d = int(sys.argv[1]); ns = int(sys.argv[2]); part = int(sys.argv[3]); nparts = int(sys.argv[4]); fn = sys.argv[5]
masks = [int(l) for l in open(fn)]
N = 1 << d
rng = np.random.default_rng(1000 + part); t0 = time.time(); cnt = 0
for it, m in enumerate(masks):
    if it % nparts != part: continue
    V = [tuple((x >> j) & 1 for j in range(d)) for x in range(N) if m >> x & 1]
    Q, inp = build_input(V); cnt += 1
    bary = np.mean(np.array(V, float), axis=0)
    P = np.vstack([samples(V, ns // 2, rng, 0.4), samples(V, ns // 2, rng, 1.0)]); P = 0.99 * P + 0.01 * bary
    out = run(V, P, inp)
    fails = [sum(o[e] == 'B' for o in out) for e in range(d)]
    co = [o.count('B') for o in out]; mx = max(co)
    if mx >= 2 or min(fails) > 0:
        print('M', m, len(V), 'fails', fails, 'maxsim', mx, 'n_at_max', co.count(mx), flush=True)
    if mx >= 4:
        for i in [i for i in range(len(P)) if co[i] == mx][:3]:
            p = exact.rationalize(P[i], 300)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nbad = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY', m, [str(x) for x in p], 'exact bad', nbad, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
print('DONE', cnt, time.time() - t0, flush=True)
