"""(1) Split Lemma sanity check: for every split (v; X, Y subsets of N(v)) of the 3-sun, of co-3-sun+dom and of
the 9 minimal 8-vertex graphs satisfying the face condition, the result (if perfect) has a bad face (exact test).
(2) even-pair contraction chains for GCpe^w and GCrmt[."""
import itertools, networkx as nx
from special_lib import *
from special_ops import split, subsets

def face_condition_cached(Tsets, v, X, Y):
    for T in Tsets:
        Tv = [K - {v} for K in T if v in K]
        if Tv and all(K <= X or K <= Y for K in Tv) and any(K <= X & Y for K in Tv): return True
    return False
from special_fastbp import bad_clique_faces, adj_from_nx
from boxperfect import box_perfect
from mntu import is_perfect
from special_struct import parity_info
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
tot = perf = bad = 0
for s in [SUN, COSUN_DOM] + ALL8:
    G = g6(s); st0 = Stab(G); Tsets = [[set(st0.cliques[i]) for i in f["tight"]] for f in st0.bad_faces()]
    for v in G:
        N = set(G[v]); subs = list(subsets(N))
        for i, X in enumerate(subs):
            for Y in subs[i:]:
                if not face_condition_cached(Tsets, v, X, Y): continue
                H = split(G, v, X, Y); tot += 1
                if not is_perfect(H.number_of_nodes(), edges(H)): continue
                perf += 1
                ok = bool(bad_clique_faces(*adj_from_nx(H))) or bool(Stab(H).bad_faces(zero_free_only=False))
                bad += ok
                assert ok, (s, v, X, Y)
print("face-condition splits: %d, perfect: %d, non-box-perfect: %d" % (tot, perf, bad))
def contract(G, x, y):
    N = (set(G[x]) | set(G[y])) - {x, y}; H = G.copy(); H.remove_nodes_from([x, y]); H.add_edges_from(("m", a) for a in N)
    return nx.convert_node_labels_to_integers(H)
G = g6("GCpe^w")
for p in [(0, 1), (4, 5)]:
    _, ev, _ = parity_info(G); print("GCpe^w-chain: pair", p, "even pair:", p in ev or p[::-1] in ev)
    # relabel to keep track: contract and find pair images
    break
H1 = G.copy(); N = (set(G[0]) | set(G[1])) - {0, 1}; H1.remove_nodes_from([0, 1]); H1.add_edges_from(("m", a) for a in N)
_, ev1, _ = parity_info(nx.relabel_nodes(H1, {u: str(u) for u in H1}))
print("after contracting (0,1): (4,5) even pair:", ("4", "5") in ev1 or ("5", "4") in ev1)
H2 = H1.copy(); N2 = (set(H1[4]) | set(H1[5])) - {4, 5}; H2.remove_nodes_from([4, 5]); H2.add_edges_from(("m2", a) for a in N2)
print("double contraction of GCpe^w is the 3-sun:", nx.is_isomorphic(H2, g6(SUN)))
for s in ["GCpe^g", "GCZNNo"]:
    G = g6(s); _, ev, _ = parity_info(G); print(s, "even pairs", ev)
print("GCrmt[ contract (5,6) = co-3-sun+dom:", nx.is_isomorphic(contract(g6("GCrmt["), 5, 6), g6(COSUN_DOM)))
