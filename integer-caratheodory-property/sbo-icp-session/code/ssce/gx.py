"""Exact split-join machinery for 0/1 polytopes Q = conv(V), splits at cube coordinates
(and optionally at extra 0/1-valued affine functionals).

For a coordinate e: F0 = V∩{x_e=0}, F1 = V∩{x_e=1}.  A join is a pair of faces (G0,G1)
with T0∩T1 = 0; its index is delta(H0∪H1)/(delta0*delta1).  p ∈ relint conv(G0∪G1)
is a set of affine conditions on p (equalities and strict inequalities), derived exactly.
Facets are found with Qhull (float) and then recomputed/verified exactly in integers.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd
import numpy as np
from scipy.spatial import ConvexHull

# ---------- exact integer / rational linear algebra ----------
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
    return len(rref(rows, ncol)[0]) if rows else 0

def nullspace(rows, n):
    if not rows: return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(rows, n); out = []
    for f in [c for c in range(n) if c not in piv]:
        x = [Fr(0)] * n; x[f] = Fr(1)
        for i, c in enumerate(piv): x[c] = -R[i][f]
        out.append(x)
    return out

def intvec(x):
    den = 1
    for a in x: den = den * Fr(a).denominator // gcd(den, Fr(a).denominator)
    v = [int(Fr(a) * den) for a in x]; g = 0
    for a in v: g = gcd(g, abs(a))
    return [a // g for a in v] if g else v

def hnf_rows(rows):
    """integer row echelon basis of the lattice spanned by rows"""
    M = [list(map(int, r)) for r in rows if any(r)]
    if not M: return []
    C = len(M[0]); out = []; row = 0
    for col in range(C):
        while True:
            nz = [i for i in range(row, len(M)) if M[i][col] != 0]
            if not nz: break
            i0 = min(nz, key=lambda i: abs(M[i][col])); M[row], M[i0] = M[i0], M[row]
            done = True
            for i in range(row + 1, len(M)):
                if M[i][col]:
                    q = M[i][col] // M[row][col]; M[i] = [a - q * b for a, b in zip(M[i], M[row])]
                    if M[i][col]: done = False
            if done: break
        if row < len(M) and M[row][col] != 0: row += 1
        if row == len(M): break
    return [r for r in M[:row] if any(r)]

def bareiss(A):
    A = [list(r) for r in A]; n = len(A); sign = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), None)
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1] if n else 1

def delta(basis):
    """gcd of maximal minors of an independent integer row basis = [sat:L]"""
    if not basis: return 1
    r = len(basis); n = len(basis[0]); g = 0
    for C in combinations(range(n), r):
        g = gcd(g, abs(bareiss([[b[j] for j in C] for b in basis])))
        if g == 1: return 1
    return g

# ---------- polytopes ----------
class Poly:
    """conv of a list of distinct 0/1 integer tuples (all vertices)."""
    def __init__(self, pts):
        self.pts = [tuple(map(int, p)) for p in pts]; P = self.pts; n = self.n = len(P[0])
        self.p0 = P[0]
        diffs = [[a - b for a, b in zip(q, P[0])] for q in P[1:]]
        self.H = hnf_rows(diffs) if diffs else []      # lattice basis of Z<V - v0>
        self.k = len(self.H)
        self.eqs = [intvec(c) for c in nullspace(self.H, n)] if self.k < n else []
        self.facets = self._facets()

    def _facets(self):
        P = self.pts; k = self.k; n = self.n; m = len(P)
        if k == 0: return []
        # projection coordinates J
        J = []
        for j in range(n):
            if rank([[h[i] for i in J + [j]] for h in self.H], len(J) + 1) == len(J) + 1: J.append(j)
            if len(J) == k: break
        X = [[p[j] for j in J] for p in P]
        masks = set()
        if k == 1:
            vals = [x[0] for x in X]; lo, hi = min(vals), max(vals)
            masks = {frozenset(i for i in range(m) if vals[i] == lo), frozenset(i for i in range(m) if vals[i] == hi)}
        elif m == k + 1:
            masks = {frozenset(range(m)) - {i} for i in range(m)}
        else:
            hull = ConvexHull(np.array(X, dtype=float))
            A = np.array(X, dtype=float)
            for eq in hull.equations:
                vals = A @ eq[:-1] + eq[-1]
                masks.add(frozenset(np.nonzero(np.abs(vals) < 1e-7)[0].tolist()))
        out = []
        for S in masks:
            S = sorted(S); s0 = X[S[0]]
            D = [[a - b for a, b in zip(X[s], s0)] for s in S[1:]]
            ns = nullspace(D, k)
            assert len(ns) == 1, ('facet rank', S)
            a = intvec(ns[0]); vals = [sum(ai * xi for ai, xi in zip(a, x)) for x in X]
            b = vals[S[0]]
            if all(v <= b for v in vals): pass
            elif all(v >= b for v in vals): a = [-x for x in a]; b = -b; vals = [-v for v in vals]
            else: raise AssertionError('not a facet')
            mask = sum(1 << i for i in range(m) if vals[i] == b)
            assert mask == sum(1 << i for i in S)
            af = [0] * n
            for jj, j in enumerate(J): af[j] = a[jj]
            out.append((af, b, mask))
        # exactness check: every point satisfies all, Euler-free sanity: each vertex on >= k facets
        for i in range(m):
            assert sum(1 for f in out if f[2] >> i & 1) >= k
        return out

    def faces(self):
        """list of masks of all nonempty faces (incl. the polytope)"""
        m = len(self.pts); full = (1 << m) - 1
        allf = {full}; cur = {f[2] for f in self.facets}; allf |= cur
        while cur:
            new = set()
            for A in cur:
                for f in self.facets:
                    C = A & f[2]
                    if C and C not in allf: new.add(C)
            allf |= new; cur = new
        return sorted(allf)

def bits(mask):
    i = 0
    while mask:
        if mask & 1: yield i
        mask >>= 1; i += 1

class Face:
    def __init__(self, poly, mask):
        self.mask = mask; self.pts = [poly.pts[i] for i in bits(mask)]
        self.g = self.pts[0]
        D = [[a - b for a, b in zip(q, self.g)] for q in self.pts[1:]]
        self.H = hnf_rows(D) if D else []; self.r = len(self.H); self.delta = delta(self.H)
        # facets of the slice NOT containing this face (they give the strict inequalities)
        self.strict = [(a, b) for (a, b, fm) in poly.facets if fm & mask != mask]

def slice_faces(V, e, level):
    pts = [v for v in V if v[e] == level]
    if not pts: return None, []
    P = Poly(pts)
    return P, [Face(P, m) for m in P.faces()]

class Join:
    """conditions for p in relint conv(G0 ∪ G1) at coordinate e.
    eqs: list of (w, c) with w.p + c == 0 ; ineqs: list of (w, c) with w.p + c > 0."""
    __slots__ = ('e', 'G0', 'G1', 'index', 'eqs', 'ineqs', 'dim')
    def __init__(self, e, G0, G1, index, n):
        self.e = e; self.G0 = G0; self.G1 = G1; self.index = index
        self.dim = G0.r + G1.r + 1
        Mrows = G0.H + G1.H; r = len(Mrows)
        g0 = G0.g; g1 = G1.g
        # u(p) = p - g0 - p_e (g1 - g0) ; as affine map: u = U p + u0
        U = [[Fr(int(i == j)) - (Fr(g1[i] - g0[i]) if j == e else 0) for j in range(n)] for i in range(n)]
        u0 = [Fr(-g0[i]) for i in range(n)]
        eqs = []
        K = nullspace(Mrows, n) if r else [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
        for kv in K:  # kv . u = 0
            w = [sum(kv[i] * U[i][j] for i in range(n)) for j in range(n)]
            c = sum(kv[i] * u0[i] for i in range(n))
            if any(w) or c: eqs.append((w, c))
        ineqs = []
        if r:
            # right inverse N (n x r) of M (r x n): N = M^T (M M^T)^{-1}
            MMt = [[Fr(sum(a * b for a, b in zip(Mrows[i], Mrows[j]))) for j in range(r)] for i in range(r)]
            Inv = inv(MMt)
            N = [[sum(Fr(Mrows[k][i]) * Inv[k][j] for k in range(r)) for j in range(r)] for i in range(n)]
            # coeffs (alpha,beta) = u N  -> affine in p: coef[j] = sum_i u_i N[i][j]
            CW = [[sum(N[i][jj] * U[i][j] for i in range(n)) for j in range(n)] for jj in range(r)]
            C0 = [sum(N[i][jj] * u0[i] for i in range(n)) for jj in range(r)]
        else:
            CW = []; C0 = []
        r0 = G0.r
        # y0 = (1-t) g0 + sum_{jj<r0} alpha_jj H0[jj]; condition a.y0 < b (1-t)  <=>  (b - a.g0)(1-t) - sum alpha_jj (a.H0jj) > 0
        for (a, b) in G0.strict:
            ag = sum(x * y for x, y in zip(a, g0)); base = b - ag
            w = [Fr(0)] * n; w[e] -= base; c = Fr(base)
            for jj in range(r0):
                ah = sum(x * y for x, y in zip(a, G0.H[jj]))
                if ah:
                    for j in range(n): w[j] -= ah * CW[jj][j]
                    c -= ah * C0[jj]
            ineqs.append((w, c))
        # y1 = t g1 + sum beta H1 ; a.y1 < b t  <=> (b - a.g1) t - sum beta (a.H1) > 0
        for (a, b) in G1.strict:
            ag = sum(x * y for x, y in zip(a, g1)); base = b - ag
            w = [Fr(0)] * n; w[e] += base; c = Fr(0)
            for jj in range(G1.r):
                ah = sum(x * y for x, y in zip(a, G1.H[jj]))
                if ah:
                    for j in range(n): w[j] -= ah * CW[r0 + jj][j]
                    c -= ah * C0[r0 + jj]
            ineqs.append((w, c))
        self.eqs = eqs; self.ineqs = ineqs

    def contains(self, p):
        for w, c in self.eqs:
            if sum(a * b for a, b in zip(w, p)) + c != 0: return False
        for w, c in self.ineqs:
            if sum(a * b for a, b in zip(w, p)) + c <= 0: return False
        return True

def inv(A):
    n = len(A); M = [list(r) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    R, piv = rref(M, 2 * n); assert piv == list(range(n))
    return [r[n:] for r in R]

def joins_at(V, e, want=None):
    """all joins at coordinate e. want='full' restricts to dim G0 + dim G1 = dim Q - 1"""
    n = len(V[0])
    P0, f0 = slice_faces(V, e, 0); P1, f1 = slice_faces(V, e, 1)
    if not f0 or not f1: return []
    out = []
    Q = Poly(V); dq = Q.k
    for G0 in f0:
        for G1 in f1:
            if want == 'full' and G0.r + G1.r != dq - 1: continue
            rows = G0.H + G1.H
            if G0.r + G1.r > dq - 1: continue
            if rows and rank(rows, n) != len(rows): continue
            d = delta(rows); assert d % (G0.delta * G1.delta) == 0
            out.append(Join(e, G0, G1, d // (G0.delta * G1.delta), n))
    return out

def interior_conditions(V):
    """p in relint conv V: (eqs, ineqs) in the same format"""
    Q = Poly(V); n = Q.n
    eqs = [([Fr(x) for x in c], Fr(-sum(ci * pi for ci, pi in zip(c, Q.p0)))) for c in Q.eqs]
    ineqs = [([Fr(-x) for x in a], Fr(b)) for (a, b, _) in Q.facets]
    return eqs, ineqs, Q
