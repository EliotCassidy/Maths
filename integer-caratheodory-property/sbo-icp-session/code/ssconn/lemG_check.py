"""Independent EXACT check of Lemma G: for D^P vertices (P = B(N)) lying in D^Q (closed caps), compute the minimal faces
of q0, q1 in Q from Q's facets (FastPoly), and the join index [Z cap (T0+T1) : (Z cap T0)+(Z cap T1)] by gcd of
maximal minors (as fam's joinindex).  Expect: always a vertex of D^Q (T0 cap T1 = 0) with index 1.
usage: lemG_check.py npts seed files..."""
import sys, os, json, random, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
from math import gcd
import dp_exact, avc, cert, ssc, avx
from famlib import FastPoly, candidate_ineqs
def popc(x): return bin(x).count('1')
def det(M):
    M = [list(map(Fr, r)) for r in M]; k = len(M); d = Fr(1)
    for c in range(k):
        p = next((i for i in range(c, k) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, k):
            f = M[i][c] / M[c][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return int(d)
def gminors(R, m):
    k = len(R); g = 0
    for cols in itertools.combinations(range(m), k):
        g = gcd(g, abs(det([[r[c] for c in cols] for r in R])))
        if g == 1: return 1
    return g
def basis(vecs):
    B = []
    for v in vecs:
        if avx.rank(B + [list(map(Fr, v))]) > len(B): B.append(list(map(Fr, v)))
    return B
npts, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); nrng = np.random.default_rng(seed); st = collections.Counter()
for fn in sys.argv[3:]:
    for L in open(fn):
        f = json.loads(L)
        if f.get('status') != 'ok': continue
        n = f['n']; B1, N = f['B1'], f['B2']; r = popc(N[0]); X = ssc.caps_of(B1, N, n); C = sorted(set(B1) & set(N))
        Vq = [tuple((c >> j) & 1 for j in range(n)) for c in C]; Qp = FastPoly(Vq, candidate_ineqs(B1, N, n)); R = cert.rank_table(N, n)
        # facets of Q in original coords: recover via chart: a.y <= b with y = chart(x)
        facs = [(a, b) for T, (a, b) in Qp.fac.items()]
        def tight_vertices(q):
            y = Qp.ch.to_chart(q); tf = [(a, b) for a, b in facs if sum(ai * yi for ai, yi in zip(a, y)) == b]
            return [C[i] for i in range(len(C)) if all(sum(ai * yi for ai, yi in zip(a, Qp.Y[i])) == b for a, b in tf)]
        for _ in range(npts):
            wt = [Fr(rng.randint(1, 9)) for _ in C]; Hh = rng.choice(X); nb = [i for i, x in enumerate(C) if popc(x & Hh) == r - 1]
            if nb and rng.random() < 0.8:
                for i in nb: wt[i] *= rng.randint(5, 60)
            s = sum(wt); p = [sum((wt[i] for i, x in enumerate(C) if x >> j & 1), Fr(0)) / s for j in range(n)]
            if any(sum(p[j] for j in range(n) if Z >> j & 1) >= r - 1 for Z in X): continue
            for e in [e for e in range(n) if 0 < p[e] < 1]:
                S = dp_exact.Split(R, n, r, e, p); seen = set()
                for _ in range(15):
                    x = S.float_vertex(nrng.normal(size=S.m))
                    if x is None: continue
                    ex = S.exact_vertex(x)
                    if not ex or tuple(ex[1]) in seen: continue
                    seen.add(tuple(ex[1])); tg = avc.caps_ok(ex[0], ex[1], X, e, r)
                    if tg is None: continue
                    G0 = tight_vertices(ex[0]); G1 = tight_vertices(ex[1])
                    D0 = basis([[(b >> j & 1) - (G0[0] >> j & 1) for j in range(n)] for b in G0[1:]])
                    D1 = basis([[(b >> j & 1) - (G1[0] >> j & 1) for j in range(n)] for b in G1[1:]])
                    st['vertices'] += 1; st['captight'] += bool(tg)
                    if avx.rank(D0 + D1) < len(D0) + len(D1): st['NOT_VERTEX'] += 1; continue
                    if not D0 + D1: st['idx1'] += 1; continue
                    g = gminors(D0 + D1, n); g0 = gminors(D0, n) if D0 else 1; g1 = gminors(D1, n) if D1 else 1
                    idx = g // (g0 * g1)
                    st['idx1' if idx == 1 else 'IDX>1'] += 1
print(dict(st))
