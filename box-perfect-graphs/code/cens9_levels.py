"""Build canonical sets BP_k of ALL (incl. disconnected) box-perfect graphs on k<=8 vertices, by
induction: G (k vertices) is box-perfect iff every G-v is box-perfect, G is not C_k / co-C_k (odd k>=5,
the only imperfect graphs all of whose deletions are perfect), and G is not one of the known minimal
obstructions on k vertices (3-sun; co-3-sun+dom; 9 graphs of census_8; minimal obstructions are connected,
the box-TDI property of a block-diagonal system being blockwise).
Then the 9-vertex candidates: connected G with all deletions in BP_8, G not C9/co-C9.
Output: ../data/cens9_bp8.txt (canonical BP_8), ../data/cens9_candidates.txt."""
import subprocess, time, sys
from cens9_lib import *

OBS = {6: ["EyuG"], 7: ["F@d^w", "F~MQ_"],
       8: [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]}
t0 = time.time()
BP = {1: set(canon(["@"]))}
for k in range(2, 9):
    gs = subprocess.run(["nauty-geng", "-q", str(k)], capture_output=True, text=True).stdout.split()
    cg = canon(gs)
    obs = set(canon(OBS.get(k, [])))
    bad = set()
    if k >= 5 and k % 2:
        bad = set(canon([cycle_g6(k), cycle_g6(k, True)]))
    dels = []
    for s in gs:
        n, adj = g6_decode(s)
        for v in range(n):
            dels.append(g6_encode(*delete(n, adj, v)))
    cd = canon(dels)
    keep = set()
    for i, s in enumerate(gs):
        if all(cd[i * k + v] in BP[k - 1] for v in range(k)) and cg[i] not in obs and cg[i] not in bad:
            keep.add(cg[i])
    BP[k] = keep
    print("k=%d graphs=%d box-perfect=%d obstructions given=%d (%.1fs)" % (k, len(gs), len(keep), len(obs), time.time() - t0), flush=True)
open("../data/cens9_bp8.txt", "w").write("\n".join(sorted(BP[8])) + "\n")

gs = subprocess.run(["nauty-geng", "-c", "-q", "9"], capture_output=True, text=True).stdout.split()
print("connected 9-vertex graphs:", len(gs), flush=True)
bad9 = set(canon([cycle_g6(9), cycle_g6(9, True)]))
cg = canon(gs)
cand = []
B = 20000
for a in range(0, len(gs), B):
    chunk = gs[a:a + B]
    dels = []
    for s in chunk:
        n, adj = g6_decode(s)
        for v in range(n):
            dels.append(g6_encode(*delete(n, adj, v)))
    cd = canon(dels)
    for i, s in enumerate(chunk):
        if all(cd[i * 9 + v] in BP[8] for v in range(9)) and cg[a + i] not in bad9:
            cand.append(cg[a + i])
print("candidates (all deletions box-perfect, perfect):", len(cand), "(%.1fs)" % (time.time() - t0), flush=True)
open("../data/cens9_candidates.txt", "w").write("\n".join(cand) + "\n")
