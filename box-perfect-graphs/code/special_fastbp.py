"""Fast exact test used for the 9-vertex census.

For a perfect graph G all of whose vertex-deleted subgraphs G-v are box-perfect, G is box-perfect iff
every face of STAB(G) defined by CLIQUE equalities only and lying in no hyperplane x_v = 0 has an
equimodular face-defining matrix.  (A bad face F with x_v = 0 on F for v in Z != {} gives the bad face
F' = {x in STAB(G-Z): x(Q-Z) = 1, Q tight} of STAB(G-Z): aff(F) = aff(F') x {0}^Z, so the row spaces
differ by span(e_Z), which does not change equimodularity; and box-perfection is hereditary since
STAB(G-v) is the face x_v = 0 of STAB(G) and box-TDIness passes to faces.)
Faces are enumerated by closure on bitsets of stable sets."""
import itertools
import numpy as np, networkx as nx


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
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1)
    return [sum(1 << v for v in c) for c in nx.find_cliques(G)]


def _rank(M):
    return np.linalg.matrix_rank(M) if len(M) else 0


def equimodular_rows(M):
    """M: integer matrix (rows may be dependent).  Equimodularity of a row basis."""
    M = np.asarray(M, dtype=float)
    rows = []
    cur = np.zeros((0, M.shape[1]))
    for r in M:
        t = np.vstack([cur, r])
        if np.linalg.matrix_rank(t) > cur.shape[0]:
            cur = t
    B = cur; k, n = B.shape
    if k == n or k == 0:
        return True, k
    val = None
    for C in itertools.combinations(range(n), k):
        d = abs(round(np.linalg.det(B[:, C])))
        if d:
            if val is None: val = d
            elif d != val: return False, k
    return True, k


def bad_clique_faces(n, adj, first_only=True):
    """faces of STAB(G) cut out by clique equalities, not inside any x_v = 0, with non-equimodular matrix."""
    S = stable_masks(n, adj)
    Q = maximal_cliques(n, adj)
    nS = len(S)
    # tight[c] = bitset over stable sets s with |s & Q_c| == 1
    tight = []
    for q in Q:
        b = 0
        for i, s in enumerate(S):
            if bin(s & q).count("1") == 1: b |= 1 << i
        tight.append(b)
    full = (1 << nS) - 1
    seen = set(); out = []
    stack = []
    for c in range(len(Q)):
        stack.append(tight[c])
    while stack:
        vs = stack.pop()
        # closure: cliques tight on all of vs, then vertices tight on all those cliques
        T = [c for c in range(len(Q)) if tight[c] & vs == vs]
        cl = full
        for c in T: cl &= tight[c]
        if cl in seen: continue
        seen.add(cl)
        # union of stable sets in the face must be V (no x_v = 0 equality)
        U = 0; x = cl; i = 0
        while x:
            if x & 1: U |= S[i]
            x >>= 1; i += 1
        if U == (1 << n) - 1:
            M = [[(Q[c] >> v) & 1 for v in range(n)] for c in T]
            ok, k = equimodular_rows(M)
            if not ok:
                out.append((cl, T))
                if first_only: return out
        for c in range(len(Q)):
            if c in T: continue
            sub = cl & tight[c]
            if sub and sub != cl and sub not in seen:
                stack.append(sub)
    return out


def adj_from_nx(G):
    G = nx.convert_node_labels_to_integers(G); n = G.number_of_nodes()
    adj = [0] * n
    for u, v in G.edges(): adj[u] |= 1 << v; adj[v] |= 1 << u
    return n, adj
