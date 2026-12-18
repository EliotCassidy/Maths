"""Validate special_fastbp.bad_clique_faces against the 8-vertex census: among connected perfect
8-vertex graphs with no induced 3-sun / co-3-sun+dom, exactly the 9 census graphs must be flagged."""
import subprocess, time, networkx as nx
from special_lib import *
from special_fastbp import bad_clique_faces, adj_from_nx
from mntu import is_perfect
SUNg, CODg = g6(SUN), g6(COSUN_DOM)
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
bank = IsoBank()
for s in ALL8: bank.add(g6(s), s)
t = time.time()
gs = subprocess.run(["nauty-geng", "-c", "-q", "8"], capture_output=True, text=True).stdout.split()
flag = []; cand = 0
for s in gs:
    G = g6(s)
    if not is_perfect(8, edges(G)): continue
    if contains_induced(G, SUNg) or contains_induced(G, CODg): continue
    cand += 1
    n, adj = adj_from_nx(G)
    if bad_clique_faces(n, adj): flag.append(s)
print("candidates", cand, "flagged", len(flag), "time %.0fs" % (time.time() - t))
print("flagged == census:", sorted(bank.find(g6(s)) for s in flag) == sorted(ALL8), [bank.find(g6(s)) for s in flag])
