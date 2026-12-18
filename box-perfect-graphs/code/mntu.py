"""Core library: minimally non-TU matrices, perfect-graph checks, and the
unit-vector extension problem r(A).

CONVENTIONS (see notebook.md, Section 1):
  * A is an m x n 0/1 matrix; rows = cliques, columns = vertices.
  * Appending unit column e_i (i in R) = adding a new vertex t_i whose only
    row is i.  M = [A | I_R].
  * M "describes a face of STAB(G)" (Interpretation I) iff V(G) = columns of M,
    every row of M is (the incidence vector of) a clique of G, M has full row
    rank, and the face F = STAB(G) ∩ {Mx = 1} satisfies aff(F) = {x : Mx = 1},
    i.e. dim F = #cols(M) - rank(M).
"""
import itertools, functools
from fractions import Fraction
import numpy as np
import sympy

def parse_line(line):
    parts = line.split()
    return tuple(tuple(int(c) for c in row) for row in parts[1:])

def to_np(A): return np.array(A, dtype=int)

def det_int(M):
    M = sympy.Matrix(M)
    return int(M.det()) if M.shape[0] else 1

def all_minors_TU(A, exclude_full=False):
    A = to_np(A); m, n = A.shape
    for t in range(1, min(m, n) + 1):
        for R in itertools.combinations(range(m), t):
            for C in itertools.combinations(range(n), t):
                if exclude_full and t == m == n: continue
                d = round(np.linalg.det(A[np.ix_(R, C)]))
                if abs(d) > 1: return False
    return True

def is_minimally_nonTU(A):
    A = to_np(A); m, n = A.shape
    if m != n: return False
    return all_minors_TU(A, exclude_full=True) and abs(det_int(A)) >= 2

def canon(A):
    """Canonical form under row and column permutations (brute force on columns)."""
    A = to_np(A); m, n = A.shape
    best = None
    for p in itertools.permutations(range(n)):
        B = A[:, p]
        key = tuple(sorted((tuple(r) for r in B), reverse=True))
        if best is None or key > best: best = key
    return best

def inverse_frac(A):
    Mi = sympy.Matrix(A).inv()
    return [[Fraction(int(sympy.fraction(x)[0]), int(sympy.fraction(x)[1])) for x in Mi.row(i)] for i in range(Mi.rows)]

# ---------- graphs ----------
def column_graph(A):
    """G(A): columns adjacent iff they share a row (rows become cliques)."""
    A = to_np(A); m, n = A.shape
    E = set()
    for i in range(m):
        S = [j for j in range(n) if A[i, j]]
        for u, v in itertools.combinations(S, 2): E.add((u, v))
    return n, E

def adj_sets(n, E):
    adj = [set() for _ in range(n)]
    for u, v in E: adj[u].add(v); adj[v].add(u)
    return adj

def _is_cycle(adj, S):
    S = set(S)
    for v in S:
        if len(adj[v] & S) != 2: return False
    # connected?
    start = next(iter(S)); seen = {start}; stack = [start]
    while stack:
        v = stack.pop()
        for w in adj[v] & S:
            if w not in seen: seen.add(w); stack.append(w)
    return seen == S

def is_perfect(n, E):
    """Strong Perfect Graph Theorem: no induced odd hole / odd antihole (len>=5).
    Brute force over vertex subsets (fine for n <= ~16)."""
    adj = adj_sets(n, E)
    cadj = [set(range(n)) - adj[v] - {v} for v in range(n)]
    for k in range(5, n + 1, 2):
        for S in itertools.combinations(range(n), k):
            if _is_cycle(adj, S) or _is_cycle(cadj, S): return False
    return True

def is_perfect_bruteforce(n, E):
    """Definition-level check chi(H)=omega(H) for every induced subgraph (n small)."""
    adj = adj_sets(n, E)
    @functools.lru_cache(None)
    def omega(mask):
        best = 0
        verts = [v for v in range(n) if mask >> v & 1]
        for k in range(len(verts), 0, -1):
            for S in itertools.combinations(verts, k):
                if all(b in adj[a] for a, b in itertools.combinations(S, 2)): return k
        return 0
    def colorable(verts, k):
        col = {}
        def bt(i):
            if i == len(verts): return True
            v = verts[i]
            for c in range(k):
                if all(col.get(w) != c for w in adj[v]):
                    col[v] = c
                    if bt(i + 1): return True
                    del col[v]
            return False
        return bt(0)
    for mask in range(1, 1 << n):
        verts = [v for v in range(n) if mask >> v & 1]
        w = omega(mask)
        if not colorable(verts, w): return False
    return True

def stable_sets(n, E):
    adj = adj_sets(n, E); out = []
    def bt(i, cur, forb):
        if i == n: out.append(tuple(cur)); return
        bt(i + 1, cur, forb)
        if i not in forb:
            cur.append(i); bt(i + 1, cur, forb | adj[i]); cur.pop()
    bt(0, [], set())
    return out

def affine_dim(points):
    if not points: return -1
    P = np.array(points, dtype=float)
    if len(P) == 1: return 0
    D = P[1:] - P[0]
    return int(np.linalg.matrix_rank(D))

def affine_dim_exact(points):
    if not points: return -1
    if len(points) == 1: return 0
    D = sympy.Matrix([[a - b for a, b in zip(p, points[0])] for p in points[1:]])
    return D.rank()

# ---------- extension M = [A | I_R], graph G = H + T ----------
def build_extension(A, R, H_edges):
    """Return (M, nG, EG): M = [A | e_i (i in R)], G = H on columns of A plus
    vertices t_i adjacent exactly to supp(row i) (simplicial vertices)."""
    A = to_np(A); m, n = A.shape
    R = list(R)
    U = np.zeros((m, len(R)), dtype=int)
    for k, i in enumerate(R): U[i, k] = 1
    M = np.hstack([A, U])
    E = set(H_edges)
    for k, i in enumerate(R):
        t = n + k
        for j in range(n):
            if A[i, j]: E.add((j, t))
    return M, n + len(R), E

def verify_face(M, nG, EG):
    """Directly (brute force) check that M describes a face of STAB(G):
    rows are cliques of G, M full row rank, and dim(STAB(G) ∩ {Mx=1}) = n - rank."""
    M = to_np(M); m, n = M.shape
    adj = adj_sets(nG, EG)
    for i in range(m):
        S = [j for j in range(n) if M[i, j]]
        if any(b not in adj[a] for a, b in itertools.combinations(S, 2)):
            return False, "row %d not a clique" % i
    rk = sympy.Matrix(M).rank()
    if rk != m: return False, "not full row rank"
    pts = []
    for S in stable_sets(nG, EG):
        x = [0] * n
        for v in S: x[v] = 1
        if all(int(M[i] @ np.array(x)) == 1 for i in range(m)): pts.append(x)
    d = affine_dim_exact(pts)
    return d == n - m, "face dim %d, target %d, #vertices %d" % (d, n - m, len(pts))

def is_equimodular(M):
    M = to_np(M); m, n = M.shape
    vals = set()
    for C in itertools.combinations(range(n), m):
        d = abs(round(np.linalg.det(M[:, list(C)])))   # exact: small 0/1 integer matrices
        if d: vals.add(d)
    return len(vals) == 1, vals
