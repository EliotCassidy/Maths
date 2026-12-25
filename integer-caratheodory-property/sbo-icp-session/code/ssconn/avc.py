"""Conjecture AV-closed (caps class): some fractional e has a vertex (q0,q1) of the MATROID split polytope D^P_e(p)
with q0(H) <= r-1 (H in X, e not in H) and q1(H) <= r-1 (H in X, e in H)  [closed caps].
By Lemma G (report §1) such a vertex is a good split vertex of Q unless a side is tight on two caps.
Vertices: float LP + exact re-derivation (dp_exact).  SAMPLING (the vertex search is not exhaustive).
lib: certify_closed(R, n, r, X, p, nrng, nobj) -> (e, q0, q1, tight-info) or None"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
import dp_exact, cert, mops
def caps_ok(q0, q1, X, e, r):
    tight = []
    for H in X:
        Hs = [j for j in range(len(q0)) if H >> j & 1]
        v = sum(q1[j] for j in Hs) if e in Hs else sum(q0[j] for j in Hs)
        if v > r - 1: return None
        if v == r - 1: tight.append((H, 1 if e in Hs else 0))
    return tight
def certify_closed(R, n, r, X, p, nrng, nobj=60):
    frac = [e for e in range(n) if 0 < p[e] < 1]
    for e in sorted(frac, key=lambda e: abs(p[e] - Fr(1, 2))):
        S = dp_exact.Split(R, n, r, e, p); seen = set()
        for _ in range(nobj):
            x = S.float_vertex(nrng.normal(size=S.m))
            if x is None: continue
            ex = S.exact_vertex(x)
            if not ex: continue
            k = tuple(ex[1])
            if k in seen: continue
            seen.add(k); tg = caps_ok(ex[0], ex[1], X, e, r)
            if tg is not None: return e, ex, tg
    return None
if __name__ == '__main__':
    nrng = np.random.default_rng(5); tot = 0; ok = 0; dbl = 0; bad = []
    for fn in sys.argv[1:]:
        for f in json.load(open(fn)):
            n = 9; CH = mops.circuit_hyperplanes(f['M1'], n); FB = f.get('FB', f.get('M2')); XN = [H for H in CH if H in set(FB)]
            R = cert.rank_table(FB, n); r = bin(FB[0]).count('1'); p = [Fr(x) for x in f['p']]
            res = certify_closed(R, n, r, XN, p, nrng, nobj=200); tot += 1
            if res: ok += 1; dbl += sum(1 for s in (0, 1) if sum(1 for H, sd in res[2] if sd == s) >= 2) > 0
            else: bad.append(f)
    print(json.dumps(dict(points=tot, AVclosed_certified=ok, double_tight=dbl)))
    json.dump(bad, open('out/avc_bad.json', 'w'))
