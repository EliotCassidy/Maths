"""anneal over d-dim IDP 0/1 polytopes with {0,±1} facets, maximising simultaneous coordinate failures
(random + targeted samples inside bad joins). Seed: a mask (e.g. lift of a dim-(d-1) maxsim-3 mask)."""
import numpy as np, sys, time, math, random, subprocess
from fast import *
from gx import Poly
from tsamp import targeted_points
import exact
d = int(sys.argv[1]); seed = int(sys.argv[2]); iters = int(sys.argv[3]); m0 = int(sys.argv[4]); ns = int(sys.argv[5]) if len(sys.argv) > 5 else 400
rng = np.random.default_rng(seed); R = random.Random(seed); N = 1 << d
IDPF = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/idpf2'
def V_of(m): return [tuple((x >> j) & 1 for j in range(d)) for x in range(N) if m >> x & 1]
cache = {}
def evaluate(m):
    if m in cache: return cache[m]
    V = V_of(m); res = None
    if len(V) > d:
        try: Q = Poly(V)
        except Exception: Q = None
        if Q is not None and Q.k == d and not any(abs(x) > 1 for a, b, _ in Q.facets for x in a):
            if subprocess.run([IDPF, str(d)], input='%d\n' % m, capture_output=True, text=True).stdout.split():
                _, inp = build_input(V)
                bc = np.mean(np.array(V, float), axis=0)
                P = np.vstack([samples(V, ns // 2, rng, 0.4), samples(V, ns // 2, rng, 1.0)]); P = 0.98 * P + 0.02 * bc
                Pt, nb = targeted_points(V, inp, rng, 6, 30)
                if len(Pt): P = np.vstack([P, 0.999 * Pt + 0.001 * bc])
                out = run(V, P, inp)
                fails = [sum(o[e] == 'B' for o in out) for e in range(d)]
                co = [o.count('B') for o in out]; mx = max(co)
                sc = 10 * mx + 2 * math.log(1 + co.count(mx)) + 0.3 * sum(math.log(1 + f) for f in fails) + 0.5 * sum(1 for x in nb if x > 0)
                res = (sc, fails, mx, [P[i] for i in range(len(P)) if co[i] == mx][:3], V)
    cache[m] = res; return res
mask = m0; cur = evaluate(mask); assert cur, 'bad seed'
best = (cur[0], mask); T0 = 4.0; verified = set(); t0 = time.time()
print('seed', mask, 'score %.2f' % cur[0], 'fails', cur[1], 'maxsim', cur[2], flush=True)
for it in range(iters):
    T = T0 * (1 - it / iters) + 0.1
    m2 = mask
    for _ in range(R.choice([1, 1, 1, 2, 2, 3])): m2 ^= 1 << R.randrange(N)
    r = evaluate(m2)
    if r is None: continue
    if r[2] >= d - 1 and m2 not in verified:
        verified.add(m2); V = r[4]
        for pf in r[3][:2]:
            p = exact.rationalize(pf, 500)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nb = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY mask', m2, 'p', [str(x) for x in p], 'exact bad coords', nb, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
    if r[0] >= cur[0] or R.random() < math.exp((r[0] - cur[0]) / T):
        mask, cur = m2, r
        if r[0] > best[0]:
            best = (r[0], mask); print('it', it, 'score %.2f' % r[0], 'fails', r[1], 'maxsim', r[2], 'mask', mask, 'n', len(r[4]), '%.0fs' % (time.time() - t0), flush=True)
    if len(cache) > 20000: cache.clear()
print('BEST', best)
