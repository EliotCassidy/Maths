import numpy as np, itertools, sys, time, math, random, subprocess
from fast import *
from gx import Poly
import exact
d = int(sys.argv[1]); seed = int(sys.argv[2]); iters = int(sys.argv[3]); ns = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
dens = float(sys.argv[5]) if len(sys.argv) > 5 else 0.6
rng = np.random.default_rng(seed); R = random.Random(seed)
N = 1 << d
IDPF = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/idpf2'
def V_of(m): return [tuple((x >> j) & 1 for j in range(d)) for x in range(N) if m >> x & 1]
def idp(m):
    out = subprocess.run([IDPF, str(d)], input='%d\n' % m, capture_output=True, text=True).stdout.split()
    return len(out) > 0
def evaluate(m):
    V = V_of(m)
    if len(V) <= d: return None
    try: Q = Poly(V)
    except Exception: return None
    if Q.k < d: return None
    if any(abs(x) > 1 for a, b, _ in Q.facets for x in a): return None
    if not idp(m): return None
    _, inp = build_input(V)
    P = np.vstack([samples(V, ns // 2, rng, 0.4), samples(V, ns // 2, rng, 1.0)])
    P = 0.98 * P + 0.02 * np.mean(np.array(V, float), axis=0)
    out = run(V, P, inp)
    fails = [sum(o[e] == 'B' for o in out) for e in range(d)]
    co = [o.count('B') for o in out]; mx = max(co)
    sc = sum(math.log(1 + f) for f in fails) + 3 * sum(c * c for c in co if c >= 2) ** 0.5 + 10 * mx + 2 * math.log(1 + co.count(mx)) * (mx >= 2)
    return sc, fails, mx, [P[i] for i in range(len(P)) if co[i] == mx][:3], V
mask = (1 << N) - 1
cur = evaluate(mask)
best = (cur[0], mask); T0 = 3.0; verified = set()
for it in range(iters):
    T = T0 * (1 - it / iters) + 0.05
    m2 = mask
    for _ in range(R.choice([1, 1, 1, 2, 3])): m2 ^= 1 << R.randrange(N)
    r = evaluate(m2)
    if r is None: continue
    if r[2] >= max(4, d - 1) and m2 not in verified:
        verified.add(m2); V = r[4]
        for pf in r[3][:2]:
            p = exact.rationalize(pf, 200)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nb = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY mask', m2, 'p', [str(x) for x in p], 'exact bad coords', nb, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
    if r[0] >= cur[0] or R.random() < math.exp((r[0] - cur[0]) / T):
        mask, cur = m2, r
        if r[0] > best[0]:
            best = (r[0], mask); print('it', it, 'score %.2f' % r[0], 'fails', r[1], 'maxsim', r[2], 'mask', mask, 'n', len(r[4]), flush=True)
print('BEST', best)
