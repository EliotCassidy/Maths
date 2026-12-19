"""Resumable level-N census (connected K4-free perfect graphs), using cached good sets of level N-1.
usage: python3 k4f_census10.py N res mod
Writes ../data/k4f_c<N>_<res>.progress (one line per processed candidate: g6 status) so it can resume."""
import sys, os, time, subprocess
from pathlib import Path
from k4f_lib import *
DATA = str(Path(__file__).resolve().parents[1] / "data")
N, res, mod = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
good_prev = set(open(os.path.join(DATA, "k4f_good_%d.txt" % (N - 1))).read().split())
prog = os.path.join(DATA, "k4f_c%d_%d.progress" % (N, res))
done = set()
if os.path.exists(prog):
    for l in open(prog):
        p = l.split()
        if len(p) == 2: done.add(p[0])
gs = subprocess.run(["nauty-geng", "-ckPq", str(N), "%d/%d" % (res, mod)], capture_output=True, text=True).stdout.split()
graphs = [g6_decode(s) for s in gs]
dels = []
for n, adj in graphs:
    for v in range(n): dels.append(g6_encode(*delete_vertex(n, adj, v)))
cd = canon_batch(dels)
cand = [i for i in range(len(gs)) if all(c in good_prev for c in cd[i * N:(i + 1) * N])]
print("total", len(gs), "candidates", len(cand), "already done", len(done), flush=True)
f = open(prog, "a"); t0 = time.time(); cnt = 0
for i in cand:
    s = gs[i]
    if s in done: continue
    n, adj = graphs[i]
    M, Q = clique_matrix(n, adj)
    if is_TU_small(M): st = "tu"
    else: st = "BAD" if bad_clique_faces(n, adj, Q=Q) else "good"
    f.write("%s %s\n" % (s, st)); cnt += 1
    if cnt % 2000 == 0:
        f.flush(); print(cnt, round(time.time() - t0), flush=True)
f.close(); print("finished", round(time.time() - t0), flush=True)
