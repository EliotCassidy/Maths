"""Decide box-perfection of a small perfect graph G via Chervet–Grappe–Robert [5]:
STAB(G) is box-TDI iff every face has an equimodular face-defining matrix.
Faces are enumerated exactly (BFS over the face lattice, by tight-constraint closure).
For a face with tight system A_T, a row basis B is equimodular iff all nonzero maximal
minors of B have the same absolute value (invariant under the choice of B)."""
import itertools, sys
import numpy as np, networkx as nx
from mntu import stable_sets, is_perfect, adj_sets

def constraints(n, E):
    Gx = nx.Graph(); Gx.add_nodes_from(range(n)); Gx.add_edges_from(E)
    rows = [np.array([1 if v in c else 0 for v in range(n)]) for c in nx.find_cliques(Gx)]
    rows += [-np.eye(n, dtype=int)[v] for v in range(n)]
    rhs = [1] * (len(rows) - n) + [0] * n
    return np.array(rows), np.array(rhs)

def equimodular(B):
    r, n = B.shape; val = None
    for C in itertools.combinations(range(n), r):
        d = abs(round(np.linalg.det(B[:, C])))
        if d:
            if val is None: val = d
            elif d != val: return False
    return True

def row_basis(M):
    rows = []; cur = np.zeros((0, M.shape[1]))
    for row in M:
        t = np.vstack([cur, row])
        if np.linalg.matrix_rank(t) > len(cur): cur = t; rows.append(row)
    return np.array(rows, dtype=int)

def box_perfect(n, E, return_witness=False):
    A, b = constraints(n, E)
    V = []
    for S in stable_sets(n, E):
        x = np.zeros(n, dtype=int); x[list(S)] = 1; V.append(x)
    V = np.array(V)
    tightmat = (V @ A.T == b)            # vertex × constraint
    allv = frozenset(range(len(V)))
    def closure(vs):
        T = np.all(tightmat[list(vs)], axis=0)
        newv = frozenset(np.nonzero(np.all(tightmat[:, T], axis=1))[0]) if T.any() else allv
        return newv, T
    seen = {}; stack = [allv]
    while stack:
        vs = stack.pop()
        if vs in seen: continue
        vs2, T = closure(vs); seen[vs] = True
        if T.any():
            B = row_basis(A[T])
            if B.shape[0] < n and not equimodular(B):   # rank n: vertex face, trivially fine
                return (False, (sorted(np.nonzero(T)[0]), [tuple(map(int, V[i])) for i in sorted(vs)])) if return_witness else False
        for c in np.nonzero(~T)[0]:
            sub = frozenset(i for i in vs if tightmat[i, c])
            if sub:
                cl, _ = closure(sub)
                if cl not in seen: stack.append(cl)
    return (True, len(seen)) if return_witness else True

def induced(n, E, keep):
    idx = {v: i for i, v in enumerate(keep)}
    return len(keep), {(idx[u], idx[v]) for u, v in E if u in idx and v in idx}

def minimally_non_box_perfect(n, E):
    if box_perfect(n, E): return "box-perfect"
    bad = [v for v in range(n) if not box_perfect(*induced(n, E, [u for u in range(n) if u != v]))]
    return "MINIMALLY non-box-perfect" if not bad else "non-box-perfect, not minimal (G-v still bad for v in %s)" % bad

if __name__ == "__main__":
    sun = {(0,1),(1,2),(0,2),(0,3),(1,3),(1,4),(2,4),(0,5),(2,5)}
    print("3-sun:", box_perfect(6, sun, True), minimally_non_box_perfect(6, sun))
    # sanity: bipartite graphs / P4 / C4 / K4 should be box-perfect
    for name, n, E in (("P4", 4, {(0,1),(1,2),(2,3)}), ("C6", 6, {(i,(i+1)%6) for i in range(6)}),
                       ("K4", 4, set(itertools.combinations(range(4), 2))),
                       ("net (complement of 3-sun)", 6, set(itertools.combinations(range(6), 2)) - sun)):
        print(name, box_perfect(n, E, True))
