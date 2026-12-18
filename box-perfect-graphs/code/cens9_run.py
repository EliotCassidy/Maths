"""Run the exact fast tester (special_fastbp.bad_clique_faces; valid since all deletions of each candidate are
box-perfect) on the 9-vertex candidates.  Usage: python3 cens9_run.py PART NPARTS"""
import sys, time
from cens9_lib import g6_decode
from special_fastbp import bad_clique_faces

part, nparts = int(sys.argv[1]), int(sys.argv[2])
L = open("../data/cens9_candidates.txt").read().split()
L = L[part::nparts]
out = open("../data/cens9_flagged_%d.txt" % part, "w")
t0 = time.time()
for i, s in enumerate(L):
    n, adj = g6_decode(s)
    if bad_clique_faces(n, adj):
        out.write(s + "\n"); out.flush()
    if i % 2000 == 0:
        print("part %d: %d/%d %.0fs" % (part, i, len(L), time.time() - t0), flush=True)
out.write("DONE %d graphs %.0fs\n" % (len(L), time.time() - t0)); out.close()
print("part %d DONE %.0fs" % (part, time.time() - t0), flush=True)
