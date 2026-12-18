"""Shared helpers for the study of the 4 'special' minimal non-box-perfect graphs
(GCpe^g, GCpe^w, GCZNNo, GCrmt[).  Nothing here modifies existing files.

Conventions: graphs are networkx graphs with integer nodes 0..n-1.  STAB(G) is described by
x >= 0 and x(Q) <= 1 for the maximal cliques Q.  A face F is identified by its vertex set
(stable sets).  Since equimodularity of a full-row-rank matrix is a property of its row space
(B' = U B  =>  maximal minors scale by det U), a face is 'bad' iff a row basis of its tight
system is not equimodular (independent of the chosen face-defining matrix)."""
import itertools
import numpy as np, networkx as nx
from mntu import stable_sets, is_perfect, is_minimally_nonTU

SPECIAL = ["GCpe^g", "GCpe^w", "GCZNNo", "GCrmt["]
SUN = "EyuG"            # 3-sun
COSUN_DOM = "F@d^w"     # complement of 3-sun + dominating vertex


def g6(s):
    return nx.convert_node_labels_to_integers(nx.from_graph6_bytes(s.encode() if isinstance(s, str) else s))


def to_g6(G):
    return nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G), header=False).decode().strip()


def edges(G):
    return {tuple(sorted(e)) for e in G.edges()}


def det_int(M):
    M = np.asarray(M, dtype=float)
    if M.shape[0] == 0:
        return 1
    return int(round(np.linalg.det(M)))


def row_basis(M):
    rows = []
    cur = np.zeros((0, M.shape[1]))
    for i, row in enumerate(M):
        t = np.vstack([cur, row])
        if np.linalg.matrix_rank(t) > len(cur):
            cur = t
            rows.append(i)
    return rows


def maxminor_values(B):
    """set of absolute values of nonzero maximal minors of full-row-rank B"""
    B = np.asarray(B)
    r, n = B.shape
    vals = set()
    for C in itertools.combinations(range(n), r):
        d = abs(det_int(B[:, C]))
        if d:
            vals.add(d)
    return vals


def is_equimodular(B):
    return len(maxminor_values(B)) == 1


class Stab:
    """STAB(G) data: maximal cliques, stable-set vertices, tightness table."""

    def __init__(self, G):
        self.G = nx.convert_node_labels_to_integers(G)
        self.n = n = self.G.number_of_nodes()
        self.E = edges(self.G)
        self.cliques = [tuple(sorted(c)) for c in nx.find_cliques(self.G)]
        self.cliques.sort()
        self.Cm = np.array([[1 if v in c else 0 for v in range(n)] for c in self.cliques], dtype=int)
        self.S = stable_sets(n, self.E)
        V = np.zeros((len(self.S), n), dtype=int)
        for i, s in enumerate(self.S):
            V[i, list(s)] = 1
        self.V = V
        self.tight = (V @ self.Cm.T == 1)          # vertex x clique
        self.zero = (V == 0)                       # vertex x (x_v = 0)
        self.allc = np.hstack([self.tight, self.zero])

    def faces(self):
        """all nonempty faces except STAB itself, as (vertex-index frozenset, tight-clique list, zero list)"""
        k = len(self.cliques)
        allv = frozenset(range(len(self.V)))
        seen = set()
        stack = [allv]
        out = []
        while stack:
            vs = stack.pop()
            T = np.all(self.allc[list(vs)], axis=0)
            cl = frozenset(np.nonzero(np.all(self.allc[:, T], axis=1))[0]) if T.any() else allv
            if cl in seen:
                continue
            seen.add(cl)
            if T.any():
                out.append((cl, [int(i) for i in np.nonzero(T[:k])[0]], [int(v) for v in np.nonzero(T[k:])[0]]))
            for c in np.nonzero(~T)[0]:
                sub = frozenset(i for i in cl if self.allc[i, c])
                if sub and sub != cl:
                    stack.append(sub)
        return out

    def face_matrix(self, Tc, Z):
        rows = [self.Cm[i] for i in Tc] + [-np.eye(self.n, dtype=int)[v] for v in Z]
        return np.array(rows, dtype=int).reshape(len(rows), self.n)

    def bad_faces(self, zero_free_only=True):
        res = []
        for vs, Tc, Z in self.faces():
            if zero_free_only and Z:
                continue
            M = self.face_matrix(Tc, Z)
            rb = row_basis(M)
            if len(rb) == self.n:
                continue
            vals = maxminor_values(M[rb])
            if len(vals) > 1:
                res.append(dict(vertices=sorted(vs), tight=Tc, zero=Z, rank=len(rb), dim=self.n - len(rb),
                                minors=sorted(vals), basis=rb))
        return res


def describe_face(st, f):
    """For a bad face: tight cliques, stable sets on it, column types relative to the tight matrix."""
    M = st.Cm[f["tight"]]
    cs = M.sum(axis=0)
    return dict(cliques=[st.cliques[i] for i in f["tight"]],
                stable_sets=[st.S[i] for i in f["vertices"]],
                colsum=cs.tolist())


def mntu_decompositions(st, f, max_k=None):
    """All ways to write a row basis (of tight cliques) of the bad face as [A | rest] with A a
    square mnTU column block (any size = rank).  Returns list of (rows, cols, rest-column types)."""
    M = st.Cm[f["tight"]]
    k = f["rank"]
    out = []
    for R in itertools.combinations(range(len(M)), k):
        B = M[list(R)]
        if np.linalg.matrix_rank(B) < k:
            continue
        cs = B.sum(axis=0)
        for C in itertools.combinations(range(st.n), k):
            A = B[:, C]
            if abs(det_int(A)) < 2 or not is_minimally_nonTU(A.tolist()):
                continue
            rest = [j for j in range(st.n) if j not in C]
            types = {j: ("zero" if cs[j] == 0 else "unit" if cs[j] == 1 else "w%d" % cs[j]) for j in rest}
            out.append(([f["tight"][i] for i in R], list(C), types))
    return out


def automorphisms(G):
    GM = nx.algorithms.isomorphism.GraphMatcher(G, G)
    return list(GM.isomorphisms_iter())


def contains_induced(G, H):
    return nx.algorithms.isomorphism.GraphMatcher(G, H).subgraph_is_isomorphic()


def canon_key(G):
    return nx.weisfeiler_lehman_graph_hash(G)


class IsoBank:
    """dedup graphs up to isomorphism"""

    def __init__(self):
        self.b = {}

    def add(self, G, tag=None):
        h = (G.number_of_nodes(), G.number_of_edges(), canon_key(G))
        for H, t in self.b.get(h, []):
            if nx.is_isomorphic(G, H):
                return False
        self.b.setdefault(h, []).append((G, tag))
        return True

    def find(self, G):
        h = (G.number_of_nodes(), G.number_of_edges(), canon_key(G))
        for H, t in self.b.get(h, []):
            if nx.is_isomorphic(G, H):
                return t
        return None

    def items(self):
        for L in self.b.values():
            for x in L:
                yield x


def face_type(st, f):
    """'Vertex-side' (dual) description of a face: by Grassmann-Pluecker duality the maximal minors of a
    face-defining matrix M (k x n) are, up to one common factor, the complementary maximal minors of any
    matrix D whose rows span ker M = direction space of aff(F).  Taking D = rows S_i - S_1 of the face's
    vertices, the face is bad iff D is not equimodular.  D's column for vertex v depends only on the
    membership vector p_v in {0,1}^{#face vertices}; duplicates, the zero vector and the all-ones vector do
    not change the set of minor values, and p -> 1-p only negates a column.  So the face's 'type' is the set
    of membership vectors modulo complement, minus {0,1}.  Returns (P, type-multiplicity dict, canonical type)."""
    P = np.array([[1 if v in st.S[i] else 0 for v in range(st.n)] for i in f["vertices"]], dtype=int)
    m = P.shape[0]
    def norm(col):
        col = tuple(int(x) for x in col)
        comp = tuple(1 - x for x in col)
        return min(col, comp)
    mult = {}
    for v in range(st.n):
        mult.setdefault(norm(P[:, v]), []).append(v)
    mult.pop(tuple([0] * m), None)
    best = None
    for perm in itertools.permutations(range(m)):
        T = sorted(norm(tuple(t[i] for i in perm)) for t in mult)
        if best is None or T < best:
            best = T
    return P, mult, tuple(best)
