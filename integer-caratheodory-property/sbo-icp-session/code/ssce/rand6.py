"""random d-dim IDP 0/1 polytopes with {0,±1} facets: cube cut by random {0,±1} halfspaces (+ random vertex
deletions), random + targeted sampling; print masks with maxsim >= 3; exact VERIFY at maxsim >= d-1."""
import numpy as np, sys, time, random, subprocess, itertools
from fast import *
from gx import Poly
from tsamp import targeted_points
import exact
d = int(sys.argv[1]); seed = int(sys.argv[2]); trials = int(sys.argv[3]); ns = int(sys.argv[4]) if len(sys.argv) > 4 else 300
rng = np.random.default_rng(seed); R = random.Random(seed); N = 1 << d
IDPF = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/idpf2'
pts = [tuple((x >> j) & 1 for j in range(d)) for x in range(N)]
seen = set(); hist = {}; t0 = time.time(); nt = 0
for tr in range(trials):
    m = N and (1 << N) - 1
    for _ in range(R.randint(2, 9)):
        a = [R.choice((-1, 0, 0, 1)) for _ in range(d)]
        if not any(a): continue
        vals = [sum(x * y for x, y in zip(a, p)) for p in pts]
        b = R.randint(min(vals), max(vals) - 1)
        m &= sum(1 << i for i in range(N) if vals[i] <= b)
    for _ in range(R.choice([0, 0, 1, 2])):
        on = [i for i in range(N) if m >> i & 1]
        if on: m &= ~(1 << R.choice(on))
    if m in seen: continue
    seen.add(m)
    V = [pts[i] for i in range(N) if m >> i & 1]
    if len(V) <= d + 1: continue
    try: Q = Poly(V)
    except Exception: continue
    if Q.k < d or any(abs(x) > 1 for a, b, _ in Q.facets for x in a): continue
    if not subprocess.run([IDPF, str(d)], input='%d\n' % m, capture_output=True, text=True).stdout.split(): continue
    _, inp = build_input(V); bc = np.mean(np.array(V, float), axis=0)
    Pt, nb = targeted_points(V, inp, rng, 6, 40)
    nt += 1
    if min(nb) == 0: hist['trivial'] = hist.get('trivial', 0) + 1; continue
    P = np.vstack([samples(V, ns // 2, rng, 0.4), samples(V, ns // 2, rng, 1.0)]); P = 0.98 * P + 0.02 * bc
    if len(Pt): P = np.vstack([P, 0.999 * Pt + 0.001 * bc])
    out = run(V, P, inp); co = [o.count('B') for o in out]; mx = max(co)
    hist[mx] = hist.get(mx, 0) + 1
    fails = [sum(o[e] == 'B' for o in out) for e in range(d)]
    if mx >= 3: print('M', m, len(V), 'fails', fails, 'maxsim', mx, flush=True)
    if mx >= d - 1:
        for i in [i for i in range(len(P)) if co[i] == mx][:2]:
            p = exact.rationalize(P[i], 500)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nbad = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY', m, [str(x) for x in p], 'exact bad', nbad, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
    if nt % 50 == 0: print('progress tr', tr, 'tested', nt, 'hist', hist, round(time.time() - t0), flush=True)
print('DONE tested', nt, 'hist', hist)
