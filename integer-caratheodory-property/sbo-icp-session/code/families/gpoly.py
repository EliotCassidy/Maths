"""Exact tools for general lattice 0/1 polytopes: lattice chart, complete exact facet list (qhull seeds +
exact recursive gift-wrapping closure), face lattice, full-dimensional joins and their saturation index,
H-descriptions of joins, z3 coverage queries.  All decisions are exact (ints / Fractions / z3 reals);
floating point (qhull) is only used to propose candidate facets, each of which is verified exactly, and
completeness is enforced exactly by ridge-adjacency closure."""
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd
import numpy as np, z3
from scipy.spatial import ConvexHull

# ---------------- integer linear algebra ----------------
def rref(rows, ncol):
    M = [[Fr(x) for x in r] for r in rows]; piv = []; r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1 / M[r][c]; M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv
def rank(rows, ncol):
    rows = [r for r in rows if any(r)]
    return len(rref(rows, ncol)[0]) if rows else 0
def nullspace(rows, n):
    rows = [r for r in rows if any(r)]
    if not rows: return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(rows, n); out = []
    for f in [c for c in range(n) if c not in piv]:
        x = [Fr(0)] * n; x[f] = Fr(1)
        for i, c in enumerate(piv): x[c] = -R[i][f]
        out.append(intvec(x))
    return out
def intvec(x):
    den = 1
    for a in x: den = den * Fr(a).denominator // gcd(den, Fr(a).denominator)
    v = [int(Fr(a) * den) for a in x]; g = 0
    for a in v: g = gcd(g, abs(a))
    return [a // g for a in v] if g else v
def det_int(M):
    """exact integer determinant (Bareiss)"""
    M = [list(map(int, r)) for r in M]; n = len(M)
    if n == 0: return 1
    sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if p is None: return 0
            M[k], M[p] = M[p], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]
def int_kernel(N, n):
    """Z-basis of {x in Z^n : N x = 0} (saturated), via unimodular column operations."""
    N = [list(map(int, r)) for r in N if any(r)]
    cols = [[N[i][j] for i in range(len(N))] + [int(k == j) for k in range(n)] for j in range(n)]
    m = len(N); start = 0
    for i in range(m):
        # gcd-reduce entries in row i among columns start..n-1
        while True:
            nz = [j for j in range(start, n) if cols[j][i] != 0]
            if len(nz) <= 1: break
            jmin = min(nz, key=lambda j: abs(cols[j][i]))
            for j in nz:
                if j != jmin:
                    q = cols[j][i] // cols[jmin][i]
                    cols[j] = [a - q * b for a, b in zip(cols[j], cols[jmin])]
        nz = [j for j in range(start, n) if cols[j][i] != 0]
        if nz:
            j = nz[0]; cols[start], cols[j] = cols[j], cols[start]; start += 1
    return [c[m:] for c in cols[start:]]
def saturate(rows, n):
    """Z^n cap span(rows): basis"""
    rows = [r for r in rows if any(r)]
    if not rows: return []
    perp = nullspace(rows, n)
    if not perp: return [[int(i == j) for j in range(n)] for i in range(n)]
    return int_kernel(perp, n)
def solve_coords(B, x):
    """x = y B (B rows), exact; returns y (Fractions) or None"""
    k = len(B); n = len(x)
    A = [[Fr(B[r][j]) for r in range(k)] + [Fr(x[j])] for j in range(n)]
    R, piv = rref(A, k + 1)
    if k in piv: return None
    y = [Fr(0)] * k
    for i, c in enumerate(piv): y[c] = R[i][k]
    return y

# ---------------- chart ----------------
class Chart:
    def __init__(self, V):
        self.V = [tuple(v) for v in V]; n = len(V[0]); self.n = n; self.v0 = self.V[0]
        D = [[a - b for a, b in zip(v, self.v0)] for v in self.V]
        self.B = saturate(D, n); self.d = len(self.B)
        self.Y = []
        for v in self.V:
            y = solve_coords(self.B, [a - b for a, b in zip(v, self.v0)]) if self.d else []
            assert y is not None and all(t.denominator == 1 for t in y)
            self.Y.append(tuple(int(t) for t in y))
    def to_chart(self, x):
        y = solve_coords(self.B, [Fr(a) - b for a, b in zip(x, self.v0)]); return y
    def from_chart(self, y):
        return [self.v0[j] + sum(Fr(y[r]) * self.B[r][j] for r in range(self.d)) for j in range(self.n)]

# ---------------- exact facets of a full-dimensional point set in Z^d ----------------
def _hyper(P, idx, d):
    """primitive a, b with a.x=b through points idx (must have affine rank d-1) or None"""
    D = [[a - b for a, b in zip(P[i], P[idx[0]])] for i in idx[1:]]
    ns = nullspace(D, d)
    if len(ns) != 1: return None
    a = ns[0]; b = sum(x * y for x, y in zip(a, P[idx[0]])); return a, b
def _orient(P, a, b):
    vals = [sum(x * y for x, y in zip(a, p)) for p in P]
    if all(v <= b for v in vals): return a, b, frozenset(i for i, v in enumerate(vals) if v == b)
    if all(v >= b for v in vals): return [-x for x in a], -b, frozenset(i for i, v in enumerate(vals) if v == b)
    return None
def affdim(P, idx):
    if len(idx) <= 1: return len(idx) - 1
    i0 = idx[0]; d = len(P[i0])
    return rank([[a - b for a, b in zip(P[i], P[i0])] for i in idx[1:]], d)

_memo = {}
def facets_full(P):
    """P: list of int tuples in Z^d, full-dimensional (affine rank d), all points vertices or not.
    Returns dict frozenset(tight indices) -> (a,b), exact and complete."""
    d = len(P[0]); key = tuple(P)
    if key in _memo: return _memo[key]
    if d == 1:
        vals = [p[0] for p in P]; lo, hi = min(vals), max(vals)
        res = {frozenset(i for i, v in enumerate(vals) if v == hi): ([1], hi),
               frozenset(i for i, v in enumerate(vals) if v == lo): ([-1], -lo)}
        _memo[key] = res; return res
    res = {}
    try:
        H = ConvexHull(np.array(P, dtype=float), qhull_options='Qx' if d >= 5 else '')
        seen = set()
        for eq in H.equations:
            nv = eq[:-1]; off = eq[-1]
            idx = [i for i, p in enumerate(P) if abs(float(np.dot(nv, p)) + off) < 1e-7]
            key2 = tuple(idx)
            if key2 in seen or affdim(P, idx) != d - 1: continue
            seen.add(key2)
            # exact hyperplane through an affinely spanning subset
            basis = [idx[0]]
            for i in idx[1:]:
                if affdim(P, basis + [i]) > affdim(P, basis): basis.append(i)
                if len(basis) == d: break
            h = _hyper(P, basis, d)
            if h is None: continue
            o = _orient(P, *h)
            if o and affdim(P, sorted(o[2])) == d - 1: res[o[2]] = (o[0], o[1])
    except Exception:
        pass
    if not res:   # seed by brute force on a few subsets
        for S in combinations(range(len(P)), d):
            if affdim(P, list(S)) != d - 1: continue
            h = _hyper(P, list(S), d); o = _orient(P, *h)
            if o: res[o[2]] = (o[0], o[1]); break
    # exact closure under ridge adjacency (gift wrapping)
    todo = list(res.keys()); done = set()
    while todo:
        F = todo.pop()
        if F in done: continue
        done.add(F)
        Fl = sorted(F); a, b = res[F]
        sub = Chart([P[i] for i in Fl]); subf = facets_full(list(sub.Y))
        for R in subf:
            Rg = frozenset(Fl[i] for i in R)
            if any(Rg <= G for G in res if G != F): continue
            # rotate around ridge Rg: find the other facet containing Rg
            Rl = sorted(Rg); basis = [Rl[0]]
            for i in Rl[1:]:
                if affdim(P, basis + [i]) > affdim(P, basis): basis.append(i)
            found = None
            for x in range(len(P)):
                if x in F: continue
                h = _hyper(P, basis + [x], d)
                if h is None: continue
                o = _orient(P, *h)
                if o and Rg < o[2] and affdim(P, sorted(o[2])) == d - 1: found = o; break
            assert found is not None, 'gift wrapping failed'
            res[found[2]] = (found[0], found[1]); todo.append(found[2])
    _memo[key] = res
    return res

# ---------------- polytope object ----------------
class Poly:
    def __init__(self, V):
        self.ch = Chart(V); self.V = self.ch.V; self.Y = self.ch.Y; self.d = self.ch.d
        self.fac = facets_full(list(self.Y)) if self.d >= 1 else {}
        self.faces = None
    def face_lattice(self):
        if self.faces is not None: return self.faces
        allf = {frozenset(range(len(self.V)))}; cur = set(self.fac); allf |= cur
        while cur:
            new = set()
            for A in cur:
                for F in self.fac:
                    C = A & F
                    if C and C not in allf: new.add(C)
            allf |= new; cur = new
        self.faces = {F: affdim(self.Y, sorted(F)) for F in allf}
        return self.faces
    def tangent(self, F):
        Fl = sorted(F); y0 = self.Y[Fl[0]]
        return saturate([[a - b for a, b in zip(self.Y[i], y0)] for i in Fl[1:]], self.d)
    def lattice_dist(self, Fidx, i):
        a, b = self.fac[Fidx]; return b - sum(x * y for x, y in zip(a, self.Y[i]))

# ---------------- joins ----------------
def full_joins(Q, only=None):
    """all (G0,G1) faces, dim0+dim1+1 = d, skew & independent; returns list of (G0,G1,index).
    only: optional predicate on (G0,G1)."""
    fl = Q.face_lattice(); d = Q.d; out = []
    T = {F: Q.tangent(F) for F in fl if F != frozenset(range(len(Q.V)))}
    byd = {}
    for F, k in fl.items():
        if k < d: byd.setdefault(k, []).append(F)
    for k0 in range(0, d):
        k1 = d - 1 - k0
        if k1 < k0: break
        for G0 in byd.get(k0, []):
            for G1 in byd.get(k1, []):
                if G0 & G1: continue
                if only and not (only(G0, G1) or only(G1, G0)): continue
                a = Q.Y[min(G0)]; b = Q.Y[min(G1)]
                M = T[G0] + T[G1] + [[x - y for x, y in zip(b, a)]]
                dt = det_int(M)
                if dt == 0: continue
                out.append((G0, G1, abs(dt)))
    return out
def join_facets(Q, G0, G1):
    """H-description (a,b) with a.y <= b of conv(G0 cup G1) in Q's chart (full-dim join)."""
    fl = Q.face_lattice(); d = Q.d
    def subfacets(G):
        k = fl[G]
        if k == 0: return [frozenset()]
        return [F for F, kk in fl.items() if kk == k - 1 and F < G]
    W = sorted(G0 | G1); res = []
    for A, B in [(F0, G1) for F0 in subfacets(G0)] + [(G0, F1) for F1 in subfacets(G1)]:
        idx = sorted(A | B)
        basis = [idx[0]]
        for i in idx[1:]:
            if affdim(Q.Y, basis + [i]) > affdim(Q.Y, basis): basis.append(i)
        h = _hyper(Q.Y, basis, d); assert h is not None
        o = _orient([Q.Y[i] for i in W], *h); assert o is not None
        res.append((o[0], o[1]))
    return res
def in_open(ineqs, y):
    return all(sum(Fr(x) * t for x, t in zip(a, y)) < b for a, b in ineqs)

# ---------------- z3 coverage ----------------
def uncovered(Q, joins, margin=True, timeout_ms=None):
    """exists y in int Q with, for every join J (list of ineq lists), some facet of J violated by >= eps (eps>0)."""
    d = Q.d; Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps')
    s = z3.Solver()
    if timeout_ms: s.set('timeout', timeout_ms)
    s.add(eps > 0)
    lin = lambda a: z3.Sum([a[i] * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    for a, b in Q.fac.values(): s.add(lin(a) <= b - eps)
    for J in joins:
        s.add(z3.Or([lin(a) >= b + eps for a, b in J]))
    r = s.check()
    if r == z3.sat:
        m = s.model()
        y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv]
        return 'sat', y, Fr(str(m.eval(eps).as_fraction()))
    return str(r), None, None
