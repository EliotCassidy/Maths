"""Reverse operations: merge two non-adjacent vertices x, y of G into one vertex with
N = N(x) | N(y) (union-merge) or N(x) & N(y) (intersection-merge); report box-perfection and
isomorphism type of the result."""
import itertools, networkx as nx
from special_lib import *
from boxperfect import box_perfect
from mntu import is_perfect
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
known = IsoBank(); known.add(g6(SUN), "3-sun"); known.add(g6(COSUN_DOM), "co3sun+dom")
def merge(G, x, y, mode):
    N = (set(G[x]) | set(G[y])) if mode == "union" else (set(G[x]) & set(G[y]))
    H = G.copy(); H.remove_nodes_from([x, y]); H.add_node("m"); H.add_edges_from(("m", a) for a in N - {x, y})
    return nx.convert_node_labels_to_integers(H)
def status(H):
    n = H.number_of_nodes(); E = edges(H)
    if not nx.is_connected(H): return "disconnected"
    if not is_perfect(n, E): return "imperfect"
    if box_perfect(n, E): return "box-perfect"
    tags = [t for F, t in known.items() if contains_induced(H, F)]
    return "NON-box-perfect (contains %s)" % tags + ("" if not known.find(H) else " ISO " + known.find(H))
for s in ALL8:
    G = g6(s); print(s)
    for mode in ("union", "intersection"):
        for x, y in itertools.combinations(G, 2):
            if G.has_edge(x, y): continue
            H = merge(G, x, y, mode); st = status(H)
            if st.startswith("NON"): print("   %s-merge(%d,%d) -> %s %s" % (mode, x, y, to_g6(H), st))
