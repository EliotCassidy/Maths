"""Misc checks: (1) GCrmt['s bad face as [A | I_3] with A 5x5, |det|=2, not mnTU; minimal #non-unit columns
over all tight-clique row bases and all det-2 column blocks for each special graph;
(2) even pairs whose contraction keeps non-box-perfection; (3) complements."""
import itertools, numpy as np, networkx as nx
from special_lib import *
from boxperfect import box_perfect
from mntu import is_perfect, all_minors_TU
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
known = IsoBank(); known.add(g6(SUN), "3-sun"); known.add(g6(COSUN_DOM), "co3sun+dom")
for s in ALL8: known.add(g6(s), s)
def contained(H): return [t for F, t in known.items() if F.number_of_nodes() <= H.number_of_nodes() and contains_induced(H, F)]
for s in SPECIAL:
    G = g6(s); st = Stab(G); f = st.bad_faces()[0]; M = st.Cm[f["tight"]]; k = f["rank"]; n = st.n
    best = None; examples = []
    for R in itertools.combinations(range(len(M)), k):
        B = M[list(R)]
        if np.linalg.matrix_rank(B) < k: continue
        cs = B.sum(axis=0)
        for C in itertools.combinations(range(n), k):
            A = B[:, C]
            if abs(det_int(A)) != 2: continue
            units = [j for j in range(n) if j not in C and cs[j] == 1]
            W = [j for j in range(n) if j not in C and cs[j] != 1]
            # is [A | units] alone non-equimodular?
            sub = B[:, list(C) + units]
            if len(maxminor_values(sub)) < 2: continue
            mn = all_minors_TU(A.tolist(), exclude_full=True)
            key = (len(W), not mn)
            if best is None or key < best[0]: best = (key, [st.cliques[f["tight"][i]] for i in R], list(C), units, W, A, mn)
    (w, notmn), rows, C, units, W, A, mn = best
    print("%s: min #non-unit columns outside a |det|=2 block (with [A|units] non-equimodular) = %d; A mnTU: %s" % (s, w, mn))
    print("    rows", rows, "A-cols", C, "units", units, "W", W, "A =", ["".join(map(str, r)) for r in A])
    if not mn:
        # list proper submatrices of A with |det| 2
        bad = [(Rr, Cc) for t in range(2, k) for Rr in itertools.combinations(range(k), t) for Cc in itertools.combinations(range(k), t) if abs(det_int(A[np.ix_(Rr, Cc)])) == 2]
        print("    proper |det|=2 submatrices of A (row idx, col idx):", bad[:6], "... total", len(bad))
# (2) even pairs
from special_struct import parity_info
for s in SPECIAL:
    G = g6(s); par, ev, od = parity_info(G)
    out = []
    for x, y in ev:
        H = G.copy(); N = (set(G[x]) | set(G[y])) - {x, y}; H.remove_nodes_from([x, y]); H.add_edges_from(("m", a) for a in N)
        H = nx.convert_node_labels_to_integers(H); E = edges(H)
        out.append(((x, y), "box-perfect" if box_perfect(7, E) else "NON-bp, contains %s" % contained(H)))
    print(s, "even-pair contractions:", out)
# (3) complements
for s in SPECIAL:
    C = nx.complement(g6(s)); bp = box_perfect(8, edges(C))
    print(s, "complement", to_g6(C), "box-perfect:", bp, "" if bp else "contains %s" % contained(C))
