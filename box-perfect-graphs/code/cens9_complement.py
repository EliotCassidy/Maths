"""Which minimal obstructions (n<=9) have a box-perfect complement?  For such H, (co-H)^+ is a minimal obstruction
on n+1 vertices (weak box-perfect graph theorem + heredity).  Also checks that the 9-vertex minimal obstructions with
a universal vertex are exactly (co-H)^+ for the 8-vertex H with box-perfect complement."""
import networkx as nx
from cens9_lib import *
from cens9_analyze import build_levels
BP, PF = build_levels()
M9 = set(open("../data/cens9_minimal9.txt").read().split())
C9 = set(open("../data/cens9_candidates.txt").read().split())
def bp(n, adj):
    G = to_nx(n, adj)
    for comp in nx.connected_components(G):
        comp = sorted(comp); m, a = induced(n, adj, comp)
        c = canon([g6_encode(m, a)])[0]
        if m <= 8:
            if c not in BP[m]: return False
        else:
            if c not in C9 or c in M9: return False
    return True
L = [l.strip() for l in open("../data/cens9_small_obs.txt")] + sorted(M9)
for s in L:
    n, adj = g6_decode(s)
    co = [(~adj[i]) & ((1 << n) - 1) & ~(1 << i) for i in range(n)]
    b = bp(n, co)
    plus = None
    if b:
        pa = co + [(1 << n) - 1]
        pa = [a | (1 << n) for a in co] + [(1 << n) - 1]
        plus = canon([g6_encode(n + 1, pa)])[0]
    print(s, "n=%d complement box-perfect=%s  (co-H)^+ = %s" % (n, b, plus))
