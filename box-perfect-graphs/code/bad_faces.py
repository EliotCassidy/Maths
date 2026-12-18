"""For each 8-vertex minimal obstruction: over all non-equimodular faces (rows = tight cliques),
find the minimum number w of NON-unit columns outside a square mnTU block A, i.e. the face
matrix is [A | units | w extra columns].  w = 0 <=> unit-vector extension (Question 1)."""
import itertools, sys, numpy as np, networkx as nx
from mntu import stable_sets, is_minimally_nonTU
from boxperfect import equimodular, row_basis
def faces(G):
    n = G.number_of_nodes(); E = {tuple(sorted(e)) for e in G.edges()}
    cl = [frozenset(c) for c in nx.find_cliques(G)]
    Cm = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    V = []
    for S in stable_sets(n, E):
        x = np.zeros(n, dtype=int); x[list(S)] = 1; V.append(x)
    V = np.array(V); tight = (V @ Cm.T == 1)
    zero = (V == 0)
    allc = np.hstack([tight, zero])            # clique-tight and x_v=0-tight
    seen = set(); stack = [frozenset(range(len(V)))]
    while stack:
        vs = stack.pop()
        T = np.all(allc[list(vs)], axis=0)
        cl_vs = frozenset(np.nonzero(np.all(allc[:, T], axis=1))[0]) if T.any() else vs
        if cl_vs in seen: continue
        seen.add(cl_vs)
        Tc = T[:len(cl)]; Tz = T[len(cl):]
        if Tc.any() and not Tz.any():          # faces with no x_v = 0 equalities
            yield Cm[Tc]
        for c in np.nonzero(~T)[0]:
            sub = frozenset(i for i in cl_vs if allc[i, c])
            if sub: stack.append(sub)
def min_extra(G):
    n = G.number_of_nodes(); best = None
    for rows in faces(G):
        B = row_basis(rows)
        if B.shape[0] == n or equimodular(B): continue
        k = B.shape[0]
        # try all row bases made of tight cliques
        for R in itertools.combinations(range(len(rows)), k):
            Bk = rows[list(R)]
            if np.linalg.matrix_rank(Bk) < k: continue
            cs = Bk.sum(axis=0)
            for C in itertools.combinations(range(n), k):
                A = Bk[:, list(C)]
                if abs(round(np.linalg.det(A))) != 2 or not is_minimally_nonTU(A.tolist()): continue
                w = sum(1 for j in range(n) if j not in C and cs[j] != 1)
                if best is None or w < best[0]: best = (w, k, [sorted(np.nonzero(r)[0].tolist()) for r in Bk], list(C))
                if best[0] == 0: return best
    return best
for g6 in sys.argv[1:]:
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    print(g6, "min #non-unit extra columns w, k, rows, C =", min_extra(G), flush=True)
