"""Symmetric 0/1 polytopes (group transitive on coordinates): if a fixed point p fails at one coordinate it fails at all,
and (fail sets open) a neighbourhood of p is a Lemma SS counterexample.  Test generic points within eps of the fixed
line/point with full-dim joins only (fast), report maxsim; exact verification of hits."""
import sys, itertools, subprocess, numpy as np, time
from fractions import Fraction as Fr
from fast import *
from gx import Poly, interior_conditions, rref
from line import interval
import exact
d = int(sys.argv[1]); gens = eval(sys.argv[2]); ngrid = int(sys.argv[3]) if len(sys.argv) > 3 else 30
facet01 = (sys.argv[4] != 'any') if len(sys.argv) > 4 else True
N = 1 << d; rng = np.random.default_rng(3)
def act(g, x):
    perm, flip = g; return tuple(x[perm[i]] ^ flip[i] for i in range(d))
pts = list(itertools.product((0,1), repeat=d)); seen = set(); orbits = []
for x in pts:
    if x in seen: continue
    o = {x}; st = [x]
    while st:
        y = st.pop()
        for g in gens:
            z = act(g, y)
            if z not in o: o.add(z); st.append(z)
    seen |= o; orbits.append(sorted(o))
rows = []
for perm, flip in gens:
    for i in range(d):
        r = [Fr(0)] * (d + 1); r[i] += 1
        if flip[i]: r[perm[i]] += 1; r[d] = Fr(1)
        else: r[perm[i]] -= 1
        rows.append(r)
R, piv = rref(rows, d + 1); free = [c for c in range(d) if c not in piv]
p0 = [Fr(0)] * d
for i, c in enumerate(piv): p0[c] = R[i][d]
dv = [Fr(0)] * d
if free:
    assert len(free) == 1; f = free[0]; dv[f] = Fr(1)
    for i, c in enumerate(piv): dv[c] = -R[i][f]
print('orbits', len(orbits), 'p0', [str(x) for x in p0], 'dir', [str(x) for x in dv], flush=True)
IDPF = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/idpf2'
t0 = time.time(); ntest = 0; best = 0
for m in range(1, 1 << len(orbits)):
    V = sorted(x for i, o in enumerate(orbits) if m >> i & 1 for x in o)
    if len(V) <= d: continue
    try: Q = Poly(V)
    except Exception: continue
    if Q.k < d: continue
    if facet01 and any(abs(x) > 1 for a, b, _ in Q.facets for x in a): continue
    cm = sum(1 << sum(v[j] << j for j in range(d)) for v in V)
    if not subprocess.run([IDPF, str(d)], input='%d\n' % cm, capture_output=True, text=True).stdout.split(): continue
    eqs, ineqs, _ = interior_conditions(V)
    if any(dv):
        iv = interval(eqs, ineqs, p0, dv)
        if iv is None: continue
        lo, hi, _ = iv
        base = [[float(a + (lo + (hi - lo) * Fr(i, ngrid + 1)) * b) for a, b in zip(p0, dv)] for i in range(1, ngrid + 1)]
    else:
        if not (all(sum(a*b for a, b in zip(w, p0)) + c > 0 for w, c in ineqs)): continue
        base = [[float(x) for x in p0]]
    P = []
    for b in base:
        for eps in (1e-4, 1e-6):
            for _ in range(2): P.append(np.array(b) + eps * rng.standard_normal(d))
    ntest += 1
    out = run(V, np.array(P))
    co = [o.count('B') for o in out]; mx = max(co); best = max(best, mx)
    if mx >= d - 1:
        print('HIT', cm, len(V), 'maxsim', mx, 'count', co.count(mx), flush=True)
        for i in [i for i in range(len(P)) if co[i] == mx][:2]:
            p = exact.rationalize(P[i], 10**7)
            if not exact.in_relint(V, p): continue
            st = exact.status(V, p); nb = sum(1 for e in st if st[e] != '-' and st[e][0] == 'B')
            print('VERIFY', cm, [str(x) for x in p], 'exact bad', nb, {e: st[e][0] for e in st}, flush=True)
        exact._cache.clear()
    if ntest % 100 == 0: print('progress', m, ntest, 'best', best, round(time.time() - t0), flush=True)
print('tested', ntest, 'best maxsim', best, 'time', round(time.time() - t0), flush=True)
