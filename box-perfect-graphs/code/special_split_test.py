"""Which of the 9 minimal 8-vertex obstructions arise from the 3-sun by two splits, or from
co-3-sun+dom by one split (pure graph operation, X, Y subsets of N(v), both proper)?"""
import networkx as nx
from special_lib import *
from special_ops import *
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
bank = IsoBank()
for s in ALL8: bank.add(g6(s), s)
sun, cod = g6(SUN), g6(COSUN_DOM)
hits = {}
for v, X, Y, H in all_splits(cod):
    t = bank.find(H)
    if t: hits.setdefault(t, set()).add(("F@d^w split", v, tuple(sorted(X)), tuple(sorted(Y)),
                                         X | Y == set(cod[v]), not any(cod.has_edge(a, b) for a in X - Y for b in Y - X)))
mid = IsoBank(); n7 = 0
for v, X, Y, H in all_splits(sun):
    if mid.add(H, (v, tuple(sorted(X)), tuple(sorted(Y)))): n7 += 1
print("distinct 7-vertex single splits of the 3-sun:", n7)
for H, tag in list(mid.items()):
    for v, X, Y, H2 in all_splits(H):
        t = bank.find(H2)
        if t: hits.setdefault(t, set()).add(("3-sun split-split", tag, to_g6(H), v, tuple(sorted(X)), tuple(sorted(Y))))
for s in ALL8:
    L = hits.get(s, set())
    print(s, len(L), "realisations;", sorted(set(h[0] for h in L)))
    for h in sorted(L, key=str)[:4]: print("    ", h)
