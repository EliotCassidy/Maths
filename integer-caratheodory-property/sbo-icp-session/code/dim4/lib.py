"""Exact tools for Lemma SS on 0/1 polytopes in the 4-cube.  All arithmetic is in Fractions / ints."""
from fractions import Fraction as Fr
from itertools import combinations, product, permutations
from math import gcd
import z3

# ---------------- exact linear algebra ----------------
def rref(rows):
    M = [[Fr(x) for x in r] for r in rows]
    piv = []; r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv

def rank(rows):
    if not rows: return 0
    return len(rref(rows)[0])

def nullspace(rows, n):
    """basis of {x in Q^n : r.x = 0 for r in rows}, as integer vectors"""
    if not rows:
        return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(rows)
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        x = [Fr(0)] * n; x[f] = Fr(1)
        for i, c in enumerate(piv):
            x[c] = -R[i][f]
        out.append(intvec(x))
    return out

def intvec(x):
    den = 1
    for a in x: den = den * Fr(a).denominator // gcd(den, Fr(a).denominator)
    v = [int(Fr(a) * den) for a in x]
    g = 0
    for a in v: g = gcd(g, abs(a))
    return [a // g for a in v] if g else v

def det(M):
    M = [[Fr(x) for x in r] for r in M]; n = len(M); d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d

def detdiv(rows):
    """gcd of all k x k minors, k = rank; equals [sat(L):L] for the row lattice L. 1 for empty."""
    rows = [list(r) for r in rows if any(r)]
    if not rows: return 1
    k = rank(rows); n = len(rows[0]); g = 0
    for R in combinations(range(len(rows)), k):
        for C in combinations(range(n), k):
            d = det([[rows[i][j] for j in C] for i in R])
            g = gcd(g, abs(int(d)))
            if g == 1: return 1
    return g

# ---------------- polytopes from point sets ----------------
def aff_data(pts):
    """returns base point, list of independent difference vectors (basis of T), equality normals"""
    n = len(pts[0]); p0 = pts[0]
    diffs = [[a - b for a, b in zip(q, p0)] for q in pts[1:]]
    basis = []
    for d in diffs:
        if rank(basis + [d]) > len(basis): basis.append(d)
    eqs = nullspace(basis, n) if basis else [[int(i == j) for j in range(n)] for i in range(n)]
    return p0, basis, eqs

def facets(pts):
    """pts: list of integer tuples (distinct, all are vertices: true for 0/1 points).
    Returns (dim, eqs, facets) where eqs = list of (c, c.p0) with c.x = const on aff,
    and facets = list of (a, b, frozenset of indices) with a.x <= b valid, tight exactly on that facet,
    a in T(aff).  The relint of conv(pts) is {x: eqs hold, a.x < b for all facets}."""
    n = len(pts[0]); p0, B, eqs = aff_data(pts); k = len(B)
    eqd = [(c, sum(ci * pi for ci, pi in zip(c, p0))) for c in eqs] if k < n else []
    if k == 0: return 0, eqd, []
    out = {}
    idx = list(range(len(pts)))
    for S in combinations(idx, k):
        D = [[a - b for a, b in zip(pts[s], pts[S[0]])] for s in S[1:]]
        if rank(D) < k - 1: continue
        # a = y B with (yB).d = 0 for d in D
        Bd = [[sum(B[r][j] * d[j] for j in range(n)) for r in range(k)] for d in D]
        ys = nullspace(Bd, k)
        if len(ys) != 1: continue
        y = ys[0]
        a = [sum(y[r] * B[r][j] for r in range(k)) for j in range(n)]
        a = intvec(a)
        vals = [sum(ai * xi for ai, xi in zip(a, q)) for q in pts]
        b = vals[S[0]]
        if all(v <= b for v in vals): pass
        elif all(v >= b for v in vals): a = [-x for x in a]; b = -b; vals = [-v for v in vals]
        else: continue
        F = frozenset(i for i in idx if vals[i] == b)
        if F not in out: out[F] = (a, b, F)
    return k, eqd, list(out.values())

def faces(pts):
    """all nonempty faces (as frozensets of indices) of conv(pts)."""
    k, _, fs = facets(pts)
    allf = {frozenset(range(len(pts)))}
    frontier = [F for (_, _, F) in fs]
    allf |= set(frontier)
    # faces = intersections of facets
    changed = True
    cur = set(frontier)
    while changed:
        changed = False
        new = set()
        for A in cur:
            for (_, _, F) in fs:
                C = A & F
                if C and C not in allf:
                    new.add(C)
        if new:
            allf |= new; cur = new; changed = True
    return allf

# ---------------- cube symmetry ----------------
def cube_pts(n): return [tuple(v) for v in product((0, 1), repeat=n)]

def b_group(n):
    G = []
    for perm in permutations(range(n)):
        for flip in product((0, 1), repeat=n):
            G.append((perm, flip))
    return G

def act(g, v):
    perm, flip = g
    return tuple(v[perm[i]] ^ flip[i] for i in range(len(v)))

# ---------------- IDP (exact) ----------------
def contains(fac, x, k=1):
    """x in k*conv  (fac from facets)"""
    dim, eqs, fs = fac
    for c, b in eqs:
        if sum(ci * xi for ci, xi in zip(c, x)) != k * b: return False
    for a, b, _ in fs:
        if sum(ai * xi for ai, xi in zip(a, x)) > k * b: return False
    return True

def is_idp(V, maxdeg=None):
    """V list of 0/1 tuples, conv V assumed full-dim in Z^n. IDP iff k-normal for k <= n-1."""
    n = len(V[0]); fac = facets(V)
    if maxdeg is None: maxdeg = n - 1
    sums = {tuple(0 for _ in range(n))}
    for k in range(1, maxdeg + 1):
        sums = {tuple(a + b for a, b in zip(s, v)) for s in sums for v in V}
        for x in product(range(k + 1), repeat=n):
            if x not in sums and contains(fac, x, k):
                return False, (k, x)
    return True, None

# ---------------- splits ----------------
def joins_at(V, e):
    """All face pairs (G0,G1) of F0=V∩{x_e=0}, F1 = V∩{x_e=1} with T0∩T1 = 0.
    Returns list of (G0pts, G1pts, index)."""
    n = len(V[0])
    V0 = [v for v in V if v[e] == 0]; V1 = [v for v in V if v[e] == 1]
    if not V0 or not V1: return []
    f0 = faces(V0); f1 = faces(V1)
    out = []
    def diffs(P):
        return [[a - b for a, b in zip(q, P[0])] for q in P[1:]]
    for A in f0:
        G0 = [V0[i] for i in sorted(A)]; D0 = diffs(G0); r0 = rank(D0) if D0 else 0
        g0 = detdiv(D0)
        for B in f1:
            G1 = [V1[i] for i in sorted(B)]; D1 = diffs(G1); r1 = rank(D1) if D1 else 0
            if r0 + r1 != (rank(D0 + D1) if D0 + D1 else 0): continue
            g1 = detdiv(D1)
            gd = detdiv(D0 + D1)
            assert gd % (g0 * g1) == 0
            out.append((G0, G1, gd // (g0 * g1)))
    return out

# ---------------- z3 covering ----------------
def relint_expr(P, X):
    """z3 formula: X in relint conv(P)."""
    dim, eqs, fs = facets(P)
    cons = [z3.Sum([c[i] * X[i] for i in range(len(X)) if c[i]]) == b for c, b in eqs]
    cons += [z3.Sum([a[i] * X[i] for i in range(len(X)) if a[i]]) < b for a, b, _ in fs]
    return z3.And(cons) if cons else z3.BoolVal(True)

def uncovered_point(V, es, good_only=True, timeout_ms=600000):
    """Find p in int conv(V) not in relint of any (good) join at any e in es. None if none (UNSAT)."""
    n = len(V[0]); X = [z3.Real('x%d' % i) for i in range(n)]
    s = z3.Solver(); s.set('timeout', timeout_ms)
    s.add(relint_expr(V, X))
    nj = 0
    for e in es:
        for G0, G1, ix in joins_at(V, e):
            if good_only and ix != 1: continue
            s.add(z3.Not(relint_expr(G0 + G1, X))); nj += 1
    r = s.check()
    if r == z3.unsat: return None, nj
    if r == z3.sat:
        m = s.model()
        return [Fr(str(m.eval(x, model_completion=True).as_fraction())) for x in X], nj
    return 'unknown', nj
