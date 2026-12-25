"""Class K: Q = conv({0,1}^m \\ X), X a code of minimum Hamming distance >= 2 (independent set of Q_m).
Points are ints 0..2^m-1 (bit i = coordinate i).  Exact arithmetic only."""
from fractions import Fraction as Fr
from itertools import permutations, product, combinations
from math import gcd
import z3, sys

def bits(v, m): return tuple((v >> i) & 1 for i in range(m))
def pc(v): return bin(v).count('1')

# ---------------- symmetry / enumeration ----------------
def group(m):
    G = []
    for perm in permutations(range(m)):
        for flip in range(1 << m):
            img = []
            for v in range(1 << m):
                w = 0
                for i in range(m):
                    if (v >> i) & 1: w |= 1 << perm[i]
                img.append(w ^ flip)
            G.append(img)
    return G

def canon(S, G):
    best = None
    for img in G:
        mm = 0
        for v in S: mm |= 1 << img[v]
        if best is None or mm < best: best = mm
    return best

def mask2set(mask, m): return [v for v in range(1 << m) if (mask >> v) & 1]

def codes(m, G):
    """orbit representatives (as masks) of independent sets in Q_m"""
    N = 1 << m
    level = {canon([], G)}
    allreps = set(level)
    while level:
        nxt = set()
        for mask in level:
            S = mask2set(mask, m)
            for v in range(N):
                if (mask >> v) & 1: continue
                if any(pc(v ^ x) == 1 for x in S): continue
                nxt.add(canon(S + [v], G))
        nxt -= allreps
        allreps |= nxt
        level = nxt
    return sorted(allreps)

# ---------------- polytope data ----------------
def sgn(x, i): return 1 - 2 * ((x >> i) & 1)   # s_i(x)

def inQ(y, X, m, k=1):
    """y integer/rational vector (len m) in k*Q ? uses H-description cube ∩ corner cuts"""
    if any(c < 0 or c > k for c in y): return False
    for x in X:
        if sum(sgn(x, i) * (y[i] - k * ((x >> i) & 1)) for i in range(m)) < k: return False
    return True

def is_idp(X, m, maxdeg=None):
    V = [bits(v, m) for v in range(1 << m) if v not in set(X)]
    if maxdeg is None: maxdeg = m - 1
    sums = {tuple([0] * m)}
    for k in range(1, maxdeg + 1):
        sums = {tuple(a + b for a, b in zip(s, v)) for s in sums for v in V}
        for y in product(range(k + 1), repeat=m):
            if y not in sums and inQ(y, X, m, k): return False, (k, y)
    return True, None

def cond_N(X, m):
    """no 3-face of the cube contains 4 points of X"""
    Xs = set(X)
    for free in combinations(range(m), 3):
        rest = [i for i in range(m) if i not in free]
        for vals in range(1 << len(rest)):
            base = 0
            for j, i in enumerate(rest):
                if (vals >> j) & 1: base |= 1 << i
            cnt = 0
            for sub in range(8):
                v = base
                for j, i in enumerate(free):
                    if (sub >> j) & 1: v |= 1 << i
                if v in Xs: cnt += 1
            if cnt == 4: return False
    return True

# ---------------- faces of a slice ----------------
# A face is a dict: kind 'K' (free set S, base point b with zeros on S, removed corners in K) or
# kind 'S' (corner x, index set I, |I|>=2) or 'P' (a single vertex v).
# All in the ambient coordinates 0..m-1 (slice coordinate e is fixed for all its points).

def slice_faces(X, m, e, lev):
    Xs = set(X)
    others = [i for i in range(m) if i != e]
    out = {}
    def key(pts): return frozenset(pts)
    # K-type faces: cube faces of the slice
    for assign in product((0, 1, None), repeat=len(others)):
        S = [i for i, a in zip(others, assign) if a is None]
        b = lev << e
        for i, a in zip(others, assign):
            if a == 1: b |= 1 << i
        pts = []
        for sub in range(1 << len(S)):
            v = b
            for j, i in enumerate(S):
                if (sub >> j) & 1: v |= 1 << i
            if v not in Xs: pts.append(v)
        if not pts: continue
        rem = [v for v in range(1 << m) if v in Xs and all(((v >> i) & 1) == ((b >> i) & 1) for i in range(m) if i not in S)]
        kpts = key(pts)
        if len(pts) == 1:
            out.setdefault(kpts, ('P', pts[0]))
        elif len(S) == 2 and len(pts) == 2:
            # diagonal of a square with an antipodal pair removed: simplex type, record later
            x = rem[0]
            out.setdefault(kpts, ('S', x, tuple(S)))
        else:
            out.setdefault(kpts, ('K', tuple(S), b, tuple(rem)))
    # simplex faces of corner cuts
    for x in X:
        if (x >> e) & 1 != lev: continue
        for r in range(2, len(others) + 1):
            for I in combinations(others, r):
                pts = [x ^ (1 << i) for i in I]
                kp = key(pts)
                if kp in out and out[kp][0] == 'K':
                    # a K-type face equal to a corner simplex: only possible for |S|=... keep S-type (same lattice?)
                    pass
                out[kp] = ('S', x, I) if kp not in out or out[kp][0] != 'K' else out[kp]
    return out

def tangent_basis(face, m):
    """integer basis of the lattice L of the face, as list of vectors length m"""
    kind = face[0]
    if kind == 'P': return []
    if kind == 'K':
        return [[int(j == i) for j in range(m)] for i in face[1]]
    x, I = face[1], face[2]
    i0 = I[0]; B = []
    for i in I[1:]:
        v = [0] * m; v[i0] = sgn(x, i0); v[i] = -sgn(x, i); B.append(v)
    return B

# ---------------- exact linear algebra ----------------
def rref(M, ncols):
    M = [[Fr(a) for a in r] for r in M]
    piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]; M[r] = [a * inv for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M, piv

def rank(rows, n):
    if not rows: return 0
    return len(rref(rows, n)[1])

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

def detdiv(rows, n):
    rows = [list(r) for r in rows if any(r)]
    if not rows: return 1
    k = rank(rows, n); g = 0
    for R in combinations(range(len(rows)), k):
        if rank([rows[i] for i in R], n) < k: continue
        for C in combinations(range(n), k):
            d = det([[rows[i][j] for j in C] for i in R])
            g = gcd(g, abs(int(d)))
            if g == 1: return 1
    return g

def index_formula(f0, f1):
    """combinatorial index (Prop K1): 2 iff both simplex type sharing exactly 2 coords with parity mismatch"""
    if f0[0] == 'S' and f1[0] == 'S':
        x0, I = f0[1], f0[2]; x1, J = f1[1], f1[2]
        C = sorted(set(I) & set(J))
        if len(C) == 2:
            i, j = C
            p0 = ((x0 >> i) ^ (x0 >> j)) & 1; p1 = ((x1 >> i) ^ (x1 >> j)) & 1
            return 2 if p0 != p1 else 0   # 0 = not a vertex pair (T0∩T1≠0)
        if len(C) >= 3: return 0
    return 1

# ---------------- relint of a join, as linear constraints in p ----------------
def face_constraints(face, X, m, e, lam_is_t):
    """returns (eqs, ineqs) on homogenised y (length m, coordinate e unused) with lambda symbol:
    each constraint is (coef_y dict i->c, coef_lambda c) meaning sum c_i y_i + c_l*lambda (=0 | >0)."""
    eqs = []; ins = []
    kind = face[0]
    others = [i for i in range(m) if i != e]
    if kind == 'P':
        v = face[1]
        for i in others: eqs.append(({i: 1}, -((v >> i) & 1)))
    elif kind == 'K':
        S, b, rem = face[1], face[2], face[3]
        for i in others:
            if i not in S: eqs.append(({i: 1}, -((b >> i) & 1)))
        for i in S:
            ins.append(({i: 1}, 0)); ins.append(({i: -1}, 1))
        for x in rem:
            # sum_{k in S} s_k(x)(y_k - lam x_k) - lam > 0
            d = {}; cl = -1
            for k in S:
                d[k] = sgn(x, k); cl -= sgn(x, k) * ((x >> k) & 1)
            ins.append((d, cl))
    else:
        x, I = face[1], face[2]
        for i in others:
            if i not in I: eqs.append(({i: 1}, -((x >> i) & 1)))
        d = {}; cl = -1
        for k in I:
            d[k] = sgn(x, k); cl -= sgn(x, k) * ((x >> k) & 1)
        eqs.append((d, cl))
        for k in I:
            ins.append(({k: sgn(x, k)}, -sgn(x, k) * ((x >> k) & 1)))
    return eqs, ins

def join_relint(f0, f1, X, m, e):
    """Linear description of relint conv(G0 ∪ G1) in p: list of (coef vector a (len m), const c, kind) meaning
    a.p + c (== 0 | > 0).  Uses y0 unknown, y1 = p' - y0, lambda0 = 1 - p_e, lambda1 = p_e."""
    others = [i for i in range(m) if i != e]
    n = len(others); pos = {i: j for j, i in enumerate(others)}
    # variables: y0 (n) then parameters p (m) then constant 1  -> columns n + m + 1
    NC = n + m + 1
    def row_from(cons, side):
        d, cl = cons
        r = [Fr(0)] * NC
        # lambda = 1 - p_e (side 0) or p_e (side 1)
        if side == 0:
            r[n + m] += cl; r[n + e] -= cl
            for i, c in d.items(): r[pos[i]] += c
        else:
            r[n + e] += cl
            for i, c in d.items():
                r[n + i] += c          # y1_i = p_i - y0_i
                r[pos[i]] -= c
        return r
    E0, I0 = face_constraints(f0, X, m, e, False)
    E1, I1 = face_constraints(f1, X, m, e, True)
    eqrows = [row_from(c, 0) for c in E0] + [row_from(c, 1) for c in E1]
    M, piv = rref(eqrows, n)
    if len([c for c in piv if c < n]) < n:
        raise ValueError('y0 not determined: T0 ∩ T1 ≠ 0')
    # express y0_j = -(rest of row) for pivot rows
    sol = {}
    cons_eq = []
    for r_, row in enumerate(M):
        lead = next((c for c in range(n) if row[c] != 0), None)
        if lead is None:
            if any(row[n:]): cons_eq.append(row[n:])
        else:
            sol[lead] = [-a for a in row[n:]]
    def subst(r):
        out = list(r[n:])
        for j in range(n):
            if r[j] != 0:
                out = [a + r[j] * b for a, b in zip(out, sol[j])]
        return out
    res = [(c[:m], c[m], '=') for c in cons_eq]
    for c in I0: s = subst(row_from(c, 0)); res.append((s[:m], s[m], '>'))
    for c in I1: s = subst(row_from(c, 1)); res.append((s[:m], s[m], '>'))
    a = [Fr(0)] * m; a[e] = Fr(1); res.append((a, Fr(0), '>'))
    a = [Fr(0)] * m; a[e] = Fr(-1); res.append((a, Fr(1), '>'))
    return res

def lin_z3(cons, P):
    out = []
    for a, c, k in cons:
        expr = z3.Sum([z3.RealVal(a[i]) * P[i] for i in range(len(P)) if a[i] != 0] + [z3.RealVal(c)])
        out.append(expr == 0 if k == '=' else expr > 0)
    return z3.And(out) if out else z3.BoolVal(True)

def intQ_z3(X, m, P):
    c = [P[i] > 0 for i in range(m)] + [P[i] < 1 for i in range(m)]
    for x in X:
        c.append(z3.Sum([sgn(x, i) * (P[i] - ((x >> i) & 1)) for i in range(m)]) > 1)
    return z3.And(c)

def joins(X, m, e):
    F0 = slice_faces(X, m, e, 0); F1 = slice_faces(X, m, e, 1)
    out = []
    for k0, f0 in F0.items():
        B0 = tangent_basis(f0, m)
        for k1, f1 in F1.items():
            B1 = tangent_basis(f1, m)
            if rank(B0 + B1, m) != len(B0) + len(B1): continue
            ix = index_formula(f0, f1)
            out.append((f0, f1, ix, B0, B1))
    return out
