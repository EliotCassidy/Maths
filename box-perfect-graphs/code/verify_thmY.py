"""Independent check of the clique-tree form of Theorem Y: for a chordal graph G and ANY family
𝒦 of maximal cliques, the stable sets meeting every K in 𝒦 exactly once affinely span
{x : x(K) = 1 for K in 𝒦}, i.e. their affine dimension equals |V| - rank(𝒦)."""
import sys, subprocess, itertools, numpy as np, networkx as nx
from multiprocessing import Pool
from mntu import stable_sets
def job(g6):
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    if not nx.is_chordal(G): return None
    n = G.number_of_nodes(); E = {tuple(sorted(e)) for e in G.edges()}
    cl = [frozenset(c) for c in nx.find_cliques(G)]
    C = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    X = []
    for S in stable_sets(n, E):
        x = np.zeros(n, dtype=int); x[list(S)] = 1; X.append(x)
    X = np.array(X); hit = X @ C.T          # stable set x clique
    bad = 0; tested = 0
    for r in range(1, len(cl) + 1):
        for fam in itertools.combinations(range(len(cl)), r):
            pts = X[np.all(hit[:, list(fam)] == 1, axis=1)]
            target = n - np.linalg.matrix_rank(C[list(fam)])
            d = -1 if len(pts) == 0 else (0 if len(pts) == 1 else np.linalg.matrix_rank(pts[1:] - pts[0]))
            tested += 1
            if d != target: bad += 1
    return tested, bad
if __name__ == "__main__":
    for n in range(3, int(sys.argv[1]) + 1):
        gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
        with Pool(2) as p: res = [r for r in p.imap_unordered(job, gs, chunksize=64) if r]
        print("n=%d chordal graphs %d, clique families tested %d, failures %d" % (n, len(res), sum(r[0] for r in res), sum(r[1] for r in res)), flush=True)
