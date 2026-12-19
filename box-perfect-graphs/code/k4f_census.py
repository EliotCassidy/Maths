"""Census of minimally non-box-perfect K4-free perfect graphs.
usage: python3 k4f_census.py N [res mod]
Levels m < N: all K4-free perfect graphs (connected or not) are classified good/bad (good = box-perfect)
and the canonical forms of good graphs are cached in ../data/k4f_good_<m>.txt.
Level N: connected graphs only (optionally the slice res/mod of geng), minimal obstructions written to
../data/k4f_minimal_<N>[_res].txt.
A graph is a candidate iff all its vertex-deleted subgraphs are good.  Candidates: disconnected -> good;
clique matrix TU (Cameron) -> good; otherwise exact test of clique-equality faces (k4f_lib.bad_clique_faces).
"""
import sys, os, time, subprocess
from pathlib import Path
from k4f_lib import *

DATA = str(Path(__file__).resolve().parents[1] / "data")


def level(m, good_prev, connected_only=False, res=None, mod=None, log=None):
    args = ["nauty-geng", "-kPq"] + (["-c"] if connected_only else []) + [str(m)]
    if mod: args.append("%d/%d" % (res, mod))
    gs = subprocess.run(args, capture_output=True, text=True).stdout.split()
    t0 = time.time()
    graphs = [g6_decode(s) for s in gs]
    if m == 1:
        cand_idx = list(range(len(graphs)))
    else:
        dels = []
        for n, adj in graphs:
            for v in range(n): dels.append(g6_encode(*delete_vertex(n, adj, v)))
        cd = canon_batch(dels)
        cand_idx = [i for i in range(len(graphs)) if all(c in good_prev for c in cd[i * m:(i + 1) * m])]
    canon_self = canon_batch([gs[i] for i in cand_idx])
    good = set(); minimal = []; stats = dict(total=len(gs), cand=len(cand_idx), disc=0, tu=0, facetest=0)
    for j, i in enumerate(cand_idx):
        n, adj = graphs[i]
        if not is_connected(n, adj):
            stats["disc"] += 1; good.add(canon_self[j]); continue
        M, Q = clique_matrix(n, adj)
        if is_TU_small(M):
            stats["tu"] += 1; good.add(canon_self[j]); continue
        stats["facetest"] += 1
        bad = bad_clique_faces(n, adj, Q=Q)
        if bad: minimal.append(canon_self[j])
        else: good.add(canon_self[j])
    stats["minimal"] = len(minimal); stats["time"] = round(time.time() - t0, 1)
    msg = "m=%d %s" % (m, stats)
    print(msg, flush=True)
    if log: log.write(msg + "\n"); log.flush()
    return good, minimal


def main():
    N = int(sys.argv[1])
    res = mod = None
    if len(sys.argv) > 3: res, mod = int(sys.argv[2]), int(sys.argv[3])
    log = open(os.path.join(DATA, "k4f_census_log.txt"), "a")
    good = set()
    for m in range(1, N):
        f = os.path.join(DATA, "k4f_good_%d.txt" % m)
        if os.path.exists(f):
            good = set(open(f).read().split()); continue
        good, minimal = level(m, good, log=log)
        open(f, "w").write("\n".join(sorted(good)) + "\n")
        open(os.path.join(DATA, "k4f_minimal_%d.txt" % m), "w").write("".join(s + "\n" for s in minimal))
    g, minimal = level(N, good, connected_only=True, res=res, mod=mod, log=log)
    suf = "" if mod is None else "_%d" % res
    open(os.path.join(DATA, "k4f_minimal_%d%s.txt" % (N, suf)), "w").write("".join(s + "\n" for s in minimal))
    if mod is None:
        open(os.path.join(DATA, "k4f_goodconn_%d.txt" % N), "w").write("\n".join(sorted(g)) + "\n")


if __name__ == "__main__":
    main()
