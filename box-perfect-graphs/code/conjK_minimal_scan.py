"""For each minimal obstruction: all bad full-support faces, maximal ones, their tight sets, odd cycles in them,
and which of those are clean in G."""
import sys, glob
from conjK_lib import *
files = ["../data/k4f_minimal_%d.txt" % m for m in (6, 8, 10)]
stat = {}
for f in files:
    for line in open(f):
        s = line.split()[0]; n, adj = g6_decode(s)
        S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
        assert is_perfect(n, adj) and is_k4free(n, adj)
        mx, bad = maximal_bad_faces(n, adj, S, Q)
        info = []
        for cl, T in mx:
            Qs = [Q[j] for j in T]
            cyc = odd_cycles_in(n, Qs)
            ncl = 0; exact = False
            for X, C in cyc:
                Cg = tuple(sorted(T[i] for i in C))
                if is_clean(n, adj, X, Cg, S, Q): ncl += 1
                if len(C) == len(T): exact = True
            sizes = sorted(popcount(Q[j]) for j in T)
            info.append((popcount(cl), len(T), sizes, len(cyc), ncl, exact))
        print(s, n, "nbad", len(bad), "nmax", len(mx), info)
