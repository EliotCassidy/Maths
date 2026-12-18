"""Membership test for Ding–Zang–Zhao's class R (as defined in arXiv:1608.04572v2 §2)."""
import itertools, networkx as nx, numpy as np
from mntu import is_minimally_nonTU
def in_R(G):
    nodes = list(G); n = len(nodes)
    simp = [v for v in nodes if G.degree(v) >= 2 and all(G.has_edge(a, b) for a, b in itertools.combinations(G[v], 2))]
    for k in ((n // 2,) if n % 2 == 0 else ((n - 1) // 2,)):
        for U in itertools.combinations(simp, k):
            if any(G.has_edge(a, b) for a, b in itertools.combinations(U, 2)): continue
            V = [v for v in nodes if v not in U]
            if any(not set(G[u]) <= set(V) for u in U): continue
            M = [[1 if G.has_edge(u, v) else 0 for v in V] for u in U]
            if n % 2 == 1:                      # deleted case: add the all-ones row back
                if not nx.is_isomorphic(G.subgraph(V), nx.complete_graph(len(V))): continue
                M = M + [[1] * len(V)]
            if len(M) == len(V) and is_minimally_nonTU(M): return True, U
    return False, None
if __name__ == "__main__":
    from mntu import build_extension
    from constructions import construct_wm1, construct_cycle_II, construct_cycle
    from families import F3
    for name, (A, R, H) in (("F3(2)", (F3(2),) + construct_wm1(F3(2))), ("F3(3)", (F3(3),) + construct_wm1(F3(3))),
                            ("Sigma_5", construct_cycle_II(5)), ("Sigma_7", construct_cycle_II(7)), ("CGR Gv (C5 cograph)", construct_cycle(5))):
        M, n, E = build_extension(A, R, H); G = nx.Graph(list(E))
        print(name, "in R:", in_R(G)[0])
    # sanity: S3 (3-sun) and the full C5 extension are in R
    from mntu import column_graph
    from constructions import cycle_matrix
    A = cycle_matrix(3); n, E = column_graph(A); M, nG, EG = build_extension(A, [0,1,2], E); print("3-sun in R:", in_R(nx.Graph(list(EG)))[0])
    A = cycle_matrix(5); n, E = column_graph(A); M, nG, EG = build_extension(A, range(5), E | {(0, 2)}); print("full C5 extension (DZZ Fig 2.2 G) in R:", in_R(nx.Graph(list(EG)))[0])
