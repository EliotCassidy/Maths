"""Realisation spaces of the bad faces of the special graphs on 8 vertices: every graph containing
the tight cliques as cliques and the face stable sets as stable sets has the same non-equimodular face;
list the perfect ones, their box-perfection status of deletions (minimality) and iso types."""
import itertools, networkx as nx
from special_lib import *
from special_families import *
from boxperfect import box_perfect
from mntu import is_perfect
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
bank = IsoBank()
for s in ALL8: bank.add(g6(s), s)
small = [g6(SUN), g6(COSUN_DOM)]
print("Z_2 ~ GCpe^g:", nx.is_isomorphic(Z(2), g6("GCpe^g")), "| Z'_2 ~ GCpe^w:", nx.is_isomorphic(Z(2, "'"), g6("GCpe^w")),
      "| Z''_2 ~ GCZNNo:", nx.is_isomorphic(Z(2, '"'), g6("GCZNNo")), "| Z_1 ~ 3-sun:", nx.is_isomorphic(Z(1), g6(SUN)))
GR = net_split(2, [{"py", "pz"}, {"py", "px"}])
print("net + d1~{x,y,z,py,pz}, d2~{x,y,z,py,px} ~ GCrmt[:", nx.is_isomorphic(GR, g6("GCrmt[")))
G0, tight, stab = zig_forced(2)
print("zigzag k=2 face check (|max minors|):", check_face(Z(2), tight, stab))
tightR = [{"x", "y", "z", "d1"}, {"x", "y", "z", "d2"}, {"px", "x", "d2"}, {"py", "y", "d1"}, {"py", "y", "d2"}, {"pz", "z", "d1"}]
stR = Stab(GR); f = stR.bad_faces()[0]
stabR = [set(stR.G.nodes) for _ in range(0)]
# recover labelled stable sets of GCrmt[ model directly
Gl = GR; V = list(Gl)
from mntu import stable_sets
idx = {v: i for i, v in enumerate(V)}
Ei = {tuple(sorted((idx[a], idx[b]))) for a, b in Gl.edges()}
SS = [set(V[i] for i in s) for s in stable_sets(len(V), Ei)]
stabR = [S for S in SS if all(len(S & K) == 1 for K in tightR)]
print("net-split face stable sets:", stabR, " |max minors|:", check_face(GR, tightR, stabR))
for name, G0, T, S in (("zigzag k=2", Z(2), tight, stab), ("net-split m=2", GR, tightR, stabR)):
    forced, free = realisation_space(G0, T, S)
    print("\n== realisation space of the %s face: %d forced edges, %d free pairs: %s" % (name, len(forced), len(free), [tuple(sorted(e)) for e in free]))
    res = IsoBank(); cnt = 0
    for mask in range(1 << len(free)):
        H = nx.Graph(); H.add_nodes_from(G0); H.add_edges_from(tuple(e) for e in forced)
        H.add_edges_from(tuple(free[i]) for i in range(len(free)) if mask >> i & 1)
        Hi = nx.convert_node_labels_to_integers(H)
        if not is_perfect(8, edges(Hi)): continue
        cnt += 1
        if not res.add(Hi, [tuple(sorted(free[i])) for i in range(len(free)) if mask >> i & 1]): continue
    print("perfect realisations: %d, iso classes: %d" % (cnt, sum(1 for _ in res.items())))
    for H, extra in res.items():
        Hn = nx.convert_node_labels_to_integers(H)
        cont = [nm for nm, F in (("3-sun", small[0]), ("co3sun+dom", small[1])) if contains_induced(Hn, F)]
        print("   %-8s extra=%s  in census8: %s  contains: %s" % (to_g6(Hn), extra, bank.find(Hn), cont))
