"""Realisation spaces on 9-10 vertices.
 (a) zigzag face, k=3 (10 vertices): all graphs containing the 7 tight cliques and the 4 face stable sets;
 (b) net-split faces with m = 3 (9 vertices) and m = 4 (10 vertices) copies d_i of the dominating vertex:
     net (triangle x,y,z + pendants px,py,pz) + pairwise non-adjacent d_i complete to {x,y,z}, each d_i adjacent
     to a subset of pendants; d_i's form a stable set.
Every perfect member with the face is non-box-perfect (face lemma).  Minimality (computed): G minimal iff
G contains no induced minimal obstruction on <= 8 vertices and no G-v has a bad clique-face (fast exact test,
valid for G-v because all (G-v)-u then are box-perfect by the <= 8 census)."""
import sys, itertools, networkx as nx
from special_lib import *
from special_families import *
from special_fastbp import bad_clique_faces, adj_from_nx
from mntu import is_perfect, stable_sets
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
OBS = [g6(SUN), g6(COSUN_DOM)] + [g6(s) for s in ALL8]
def has_obs(G): return any(contains_induced(G, F) for F in OBS)
def minimal(G):
    if has_obs(G): return False
    if G.number_of_nodes() <= 9: return True
    for v in G:
        H = nx.convert_node_labels_to_integers(G.subgraph([u for u in G if u != v]))
        if bad_clique_faces(*adj_from_nx(H)): return False
    return True
def nonbp_by_face(G):
    return bool(bad_clique_faces(*adj_from_nx(G)))
def run_space(name, G0, tight, stab):
    forced, free = realisation_space(G0, tight, stab)
    print("== %s: n=%d, %d forced edges, %d free pairs" % (name, G0.number_of_nodes(), len(forced), len(free)), flush=True)
    res = IsoBank(); nperf = 0
    for mask in range(1 << len(free)):
        H = nx.Graph(); H.add_nodes_from(G0); H.add_edges_from(tuple(e) for e in forced)
        extra = [tuple(sorted(free[i])) for i in range(len(free)) if mask >> i & 1]
        H.add_edges_from(extra)
        Hi = nx.convert_node_labels_to_integers(H)
        if not is_perfect(Hi.number_of_nodes(), edges(Hi)): continue
        nperf += 1; res.add(Hi, (extra, H))
    classes = list(res.items())
    print("   perfect: %d, iso classes %d" % (nperf, len(classes)), flush=True)
    mins = []
    for Hi, (extra, H) in classes:
        if minimal(Hi): mins.append((Hi, extra, H))
    print("   MINIMAL obstructions: %d" % len(mins))
    for Hi, extra, H in mins:
        print("     %s e=%d extra=%s" % (to_g6(Hi), Hi.number_of_edges(), extra), flush=True)
    return mins
def net_face(m, dn):
    G = net_split(m, dn)
    T = [{"x", "y", "z", "d%d" % (i + 1)} for i in range(m)]
    for i in range(m):
        for p, t in (("px", "x"), ("py", "y"), ("pz", "z")):
            if p in dn[i]: T.append({p, t, "d%d" % (i + 1)})
    V = list(G); idx = {v: i for i, v in enumerate(V)}
    SS = [set(V[i] for i in s) for s in stable_sets(len(V), {tuple(sorted((idx[a], idx[b]))) for a, b in G.edges()})]
    S = [s for s in SS if all(len(s & K) == 1 for K in T)]
    return G, T, S
if __name__ == "__main__":
    what = sys.argv[1]
    if what == "zig3":
        G0, tight, stab = zig_forced(3); print("face |max minors|:", check_face(Z(3), tight, stab))
        run_space("zigzag k=3", G0, tight, stab)
    if what.startswith("net"):
        m = int(what[3:]); P = ["px", "py", "pz"]
        bank = IsoBank(); found = IsoBank()
        subsetsP = [set(c) for r in range(4) for c in itertools.combinations(P, r)]
        for dn in itertools.product(subsetsP, repeat=m):
            G = net_split(m, list(dn)); Gi = nx.convert_node_labels_to_integers(G)
            if not bank.add(Gi): continue
            if not is_perfect(Gi.number_of_nodes(), edges(Gi)): continue
            if not nonbp_by_face(Gi): continue
            if minimal(Gi) and found.add(Gi, dn):
                print("net-split m=%d MINIMAL: %s e=%d pendant nbrs of d_i: %s" % (m, to_g6(Gi), Gi.number_of_edges(), [sorted(s) for s in dn]), flush=True)
        print("net-split m=%d: %d minimal classes" % (m, sum(1 for _ in found.items())))
