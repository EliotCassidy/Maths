"""Library for the K4-free box-perfection project (prefix k4f_).

Exact box-perfection test for perfect graphs via the Chervet-Grappe-Robert criterion
(every face of STAB(G) has an equimodular face-defining matrix), specialised as in
special_fastbp.py: if every G-v is box-perfect, only faces cut out by clique equalities and
lying in no hyperplane x_v = 0 need to be checked (see docstring of special_fastbp.py).
"""
import itertools, subprocess
import numpy as np
import networkx as nx

# ---------------------------------------------------------------- graph6
def g6_decode(s):
    s = s.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    adj = [0] * n
    t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                adj[i] |= 1 << j; adj[j] |= 1 << i
            t += 1
    return n, adj


def g6_encode(n, adj):
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append((adj[i] >> j) & 1)
    while len(bits) % 6: bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]: v = 2 * v + b
        out.append(chr(v + 63))
    return "".join(out)


def delete_vertex(n, adj, v):
    keep = [u for u in range(n) if u != v]
    idx = {u: i for i, u in enumerate(keep)}
    nadj = [0] * (n - 1)
    for u in keep:
        a = adj[u]
        for w in keep:
            if a >> w & 1: nadj[idx[u]] |= 1 << idx[w]
    return n - 1, nadj


def induced_sub(n, adj, keep):
    idx = {u: i for i, u in enumerate(keep)}
    nadj = [0] * len(keep)
    for u in keep:
        for w in keep:
            if adj[u] >> w & 1: nadj[idx[u]] |= 1 << idx[w]
    return len(keep), nadj


def canon_batch(g6list, labelg="nauty-labelg"):
    if not g6list: return []
    r = subprocess.run([labelg, "-q"], input="\n".join(g6list) + "\n", capture_output=True, text=True)
    out = r.stdout.split()
    assert len(out) == len(g6list), (len(out), len(g6list))
    return out


def to_nx(n, adj):
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1)
    return G


def from_edges(n, E):
    adj = [0] * n
    for u, v in E: adj[u] |= 1 << v; adj[v] |= 1 << u
    return n, adj


def is_connected(n, adj):
    seen = 1; stack = [0]
    while stack:
        u = stack.pop()
        nb = adj[u] & ~seen
        seen |= nb
        while nb:
            b = nb & -nb; stack.append(b.bit_length() - 1); nb ^= b
    return seen == (1 << n) - 1

# ---------------------------------------------------------------- polytope data
def stable_masks(n, adj):
    out = []
    def bt(i, cur, forb):
        if i == n:
            out.append(cur); return
        bt(i + 1, cur, forb)
        if not (forb >> i) & 1:
            bt(i + 1, cur | (1 << i), forb | adj[i] | (1 << i))
    bt(0, 0, 0)
    return out


def maximal_cliques(n, adj):
    return [sum(1 << v for v in c) for c in nx.find_cliques(to_nx(n, adj))]


def popcount(x): return bin(x).count("1")


_comb_cache = {}
def _combs(n, k):
    key = (n, k)
    if key not in _comb_cache:
        _comb_cache[key] = np.array(list(itertools.combinations(range(n), k)), dtype=int)
    return _comb_cache[key]


def row_basis(M):
    M = np.asarray(M, dtype=float)
    cur = np.zeros((0, M.shape[1]))
    for r in M:
        t = np.vstack([cur, r])
        if np.linalg.matrix_rank(t) > cur.shape[0]: cur = t
    return cur


def maximal_minors(B):
    """set of |maximal minors| (nonzero) of a full-row-rank matrix B (k x n)"""
    k, n = B.shape
    if k == 0: return {1}
    C = _combs(n, k)
    sub = B[:, C].transpose(1, 0, 2)          # (#combs, k, k)
    d = np.abs(np.rint(np.linalg.det(sub))).astype(int)
    return set(int(x) for x in d if x)


def equimodular(M):
    B = row_basis(M)
    if B.shape[0] in (0, B.shape[1]): return True
    return len(maximal_minors(B)) == 1


def bad_clique_faces(n, adj, first_only=True, S=None, Q=None):
    """Faces of STAB(G) cut out by maximal-clique equalities, contained in no x_v=0, whose
    tight clique matrix is not equimodular.  Returns list of (stable-set bitmask over S, list of clique indices)."""
    if S is None: S = stable_masks(n, adj)
    if Q is None: Q = maximal_cliques(n, adj)
    nS = len(S); nQ = len(Q)
    tight = []
    for q in Q:
        b = 0
        for i, s in enumerate(S):
            if popcount(s & q) == 1: b |= 1 << i
        tight.append(b)
    full = (1 << nS) - 1; allV = (1 << n) - 1
    seen = set(); out = []
    stack = [tight[c] for c in range(nQ)]
    while stack:
        vs = stack.pop()
        T = [c for c in range(nQ) if tight[c] & vs == vs]
        cl = full
        for c in T: cl &= tight[c]
        if cl in seen: continue
        seen.add(cl)
        U = 0; x = cl
        while x:
            b = x & -x; U |= S[b.bit_length() - 1]; x ^= b
            if U == allV: break
        if U == allV:
            M = [[(Q[c] >> v) & 1 for v in range(n)] for c in T]
            if not equimodular(M):
                out.append((cl, T))
                if first_only: return out
        for c in range(nQ):
            if c in T: continue
            sub = cl & tight[c]
            if sub and sub not in seen:
                stack.append(sub)
    return out


def clique_matrix(n, adj):
    Q = maximal_cliques(n, adj)
    return np.array([[(q >> v) & 1 for v in range(n)] for q in Q], dtype=int), Q

# ---------------------------------------------------------------- TU test for matrices with <= 3 ones per row
def has_odd_cycle_submatrix(M):
    """Berge: a 0/1 matrix whose rows have <= 3 ones (hypergraph with edges of size <= 3) is TU iff it has
    no odd-cycle submatrix (square, each row and column with exactly two 1s, cyclic, odd order).
    Search: cyclic sequence of distinct columns c_1..c_k and rows r_1..r_k with r_i ∩ C = {c_i, c_{i+1}}."""
    M = np.asarray(M, dtype=int)
    m, n = M.shape
    rows = [frozenset(np.nonzero(M[i])[0]) for i in range(m)]
    # DFS over paths c_1 r_1 c_2 r_2 ... ; constraint: every chosen row meets chosen columns only in its two,
    # checked incrementally (a new column must not lie in earlier rows except the closing one).
    best = [None]
    def dfs(cols, rws, colset):
        last = cols[-1]
        for i in range(m):
            if i in rws or last not in rows[i]: continue
            R = rows[i]
            # R must not contain earlier columns other than last (and possibly c_1 when closing)
            inter = R & colset
            if inter == {last, cols[0]} and len(cols) >= 3 and len(cols) % 2 == 1 and len(cols) > 1:
                # closing row; check the other rows do not contain... (already ensured incrementally)
                best[0] = (cols[:], rws + [i]); return True
            if inter != {last}: continue
            for c in R - colset:
                # new column c must not lie in earlier rows (other than row i)
                if any(c in rows[j] for j in rws): continue
                if dfs(cols + [c], rws + [i], colset | {c}): return True
        return False
    for c0 in range(n):
        if dfs([c0], [], frozenset([c0])): return best[0]
    return None


def is_TU_small(M):
    """TU test for 0/1 matrices with rows of weight <= 3 (Berge).  Falls back to brute force otherwise."""
    M = np.asarray(M, dtype=int)
    if M.size == 0: return True
    if M.sum(axis=1).max() <= 3:
        return has_odd_cycle_submatrix(M) is None
    return brute_TU(M)


def brute_TU(M):
    M = np.asarray(M, dtype=float); m, n = M.shape
    for t in range(2, min(m, n) + 1):
        for R in itertools.combinations(range(m), t):
            sub = M[list(R)]
            C = _combs(n, t)
            d = np.abs(np.rint(np.linalg.det(sub[:, C].transpose(1, 0, 2))))
            if (d > 1).any(): return False
    return True
