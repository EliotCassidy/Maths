"""Test: for chordal G, box-perfect <=> maximal-clique matrix TU."""
import sys, subprocess, itertools, networkx as nx, numpy as np
from multiprocessing import Pool
from boxperfect import box_perfect
def tu(M):
    M = np.array(M); m, n = M.shape
    for t in range(2, min(m, n) + 1):
        for R in itertools.combinations(range(m), t):
            S = M[list(R)]
            for C in itertools.combinations(range(n), t):
                if abs(round(np.linalg.det(S[:, list(C)]))) > 1: return False
    return True
def job(g6):
    G = nx.from_graph6_bytes(g6.encode())
    if not nx.is_chordal(G): return None
    n = G.number_of_nodes(); cl = list(nx.find_cliques(G))
    M = [[1 if v in c else 0 for v in range(n)] for c in cl]
    t = tu(M)
    if t: return (g6, True, None)
    return (g6, False, box_perfect(n, {tuple(sorted(e)) for e in G.edges()}))
if __name__ == "__main__":
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    with Pool(2) as p: res = [r for r in p.imap_unordered(job, gs, chunksize=64) if r]
    tuc = sum(1 for r in res if r[1]); nontu = [r for r in res if not r[1]]
    bad = [r[0] for r in nontu if r[2]]
    print("n=%d chordal=%d TU=%d nonTU=%d nonTU-but-box-perfect=%d %s" % (n, len(res), tuc, len(nontu), len(bad), bad[:10]), flush=True)
