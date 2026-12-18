"""Relation of our graphs to Ding–Zang–Zhao's class R and CGR's counterexample Gv."""
import itertools, networkx as nx, numpy as np
from mntu import build_extension, is_perfect, all_minors_TU, is_minimally_nonTU
from constructions import construct_cycle_II, construct_cycle, construct_heavy, construct_wm1
from families import F3
from boxperfect import box_perfect

def G_of(A, R, H):
    M, nG, EG = build_extension(A, R, H); G = nx.Graph(); G.add_nodes_from(range(nG)); G.add_edges_from(EG); return G
# CGR's Gv: S3 with central triangle b,c,v; ears a~{b,c}, d~{b,v}, e~{c,v}; unfold v with X={b,c,e}, Y={b,c,d}
Gv = nx.Graph([("b","c"),("a","b"),("a","c"),("d","b"),("e","c"),("x","b"),("x","c"),("x","e"),
               ("y","b"),("y","c"),("y","d"),("z","x"),("z","y")])
S = {m: G_of(*construct_cycle_II(m)) for m in (5, 7, 9)}
print("CGR Gv perfect/box-perfect:", is_perfect(8, {tuple(sorted((list(Gv).index(u), list(Gv).index(v)))) for u, v in Gv.edges()}))
print("Sigma_5 ≅ CGR's Gv ?", nx.is_isomorphic(S[5], Gv))
others = {"C5 cograph-H": G_of(*construct_cycle(5)), "F3(2)": G_of(F3(2), *construct_wm1(F3(2)))}
for k, g in others.items(): print(k, "≅ Gv ?", nx.is_isomorphic(g, Gv))
# The local piece W of Sigma_m: vertices 0,1,2,3 and the three ears (ids m, m+1, m+2)
for m in (5, 7, 9):
    W = S[m].subgraph([0, 1, 2, 3, m, m + 1, m + 2]).copy()
    Wi = nx.convert_node_labels_to_integers(W)
    E = {tuple(sorted(e)) for e in Wi.edges()}
    cl = [sorted(c) for c in nx.find_cliques(Wi)]
    B = [[1 if v in c else 0 for v in range(7)] for c in cl]
    print("m=%d: W ≅ W_5 ?" % m, nx.is_isomorphic(W, S[5].subgraph([0,1,2,3,5,6,7])),
          " W max-clique matrix TU:", all_minors_TU(B), " W box-perfect (CGR test):", box_perfect(7, E))
