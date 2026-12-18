"""Minimal non-TU connected chordal graphs on n vertices, generated as G = H + t where H is a
TU connected chordal graph on n-1 vertices and t a simplicial vertex on a NON-maximal clique Q
(adding t on a maximal clique adds a unit column and preserves TU). Since B_H is TU, G is non-TU
iff some square submatrix of [B_H; chi_Q] through the new row has |det| >= 2 (vectorised).
Minimality: every G - v has a TU clique matrix. Canonical dedupe with nauty-labelg."""
import sys, subprocess, itertools, numpy as np, networkx as nx
from multiprocessing import Pool
def clique_matrix(G):
    nodes = list(G); return np.array([[1 if v in c else 0 for v in nodes] for c in nx.find_cliques(G)], dtype=float)
def tu_full(M):
    M = np.asarray(M, dtype=float); m, n = M.shape
    for t in range(2, min(m, n) + 1):
        R = list(itertools.combinations(range(m), t)); C = list(itertools.combinations(range(n), t))
        for r in R:
            sub = M[list(r)]
            stack = np.stack([sub[:, list(c)] for c in C])
            if (np.abs(np.linalg.det(stack)) > 1.5).any(): return False
    return True
def tu_with_row(B, q):
    m, n = B.shape
    for t in range(2, min(m + 1, n) + 1):
        C = list(itertools.combinations(range(n), t))
        for r in itertools.combinations(range(m), t - 1):
            sub = np.vstack([B[list(r)], q])
            stack = np.stack([sub[:, list(c)] for c in C])
            if (np.abs(np.linalg.det(stack)) > 1.5).any(): return False
    return True
def job(g6):
    H = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    B = clique_matrix(H); maxcl = [frozenset(c) for c in nx.find_cliques(H)]
    out = []
    for Q in nx.enumerate_all_cliques(H):
        Q = frozenset(Q)
        if Q in maxcl: continue
        q = np.array([1.0 if v in Q else 0.0 for v in H])
        if tu_with_row(B, q): continue
        G = H.copy(); t = H.number_of_nodes(); G.add_edges_from((t, v) for v in Q)
        if all(tu_full(clique_matrix(G.subgraph([u for u in G if u != v]))) for v in G if v != t):
            out.append(nx.to_graph6_bytes(G, header=False).decode().strip())
    return out
if __name__ == "__main__":
    n = int(sys.argv[1]); src = sys.argv[2]          # file with graph6 of connected chordal graphs on n-1 vertices
    hs = open(src).read().split()
    tuhs = [g for g in hs if tu_full(clique_matrix(nx.from_graph6_bytes(g.encode())))]
    print("TU chordal on %d vertices: %d of %d" % (n - 1, len(tuhs), len(hs)), flush=True)
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 2) as p:
        cands = [g for lst in p.imap_unordered(job, tuhs, chunksize=16) for g in lst]
    canon = subprocess.run(["nauty-labelg", "-q"], input="\n".join(cands) + "\n", capture_output=True, text=True).stdout.split()
    uniq = sorted(set(canon))
    print("minimal non-TU chordal graphs on %d vertices: %d" % (n, len(uniq)))
    open("../data/minimal_nonTU_chordal_%d.txt" % n, "w").write("\n".join(uniq) + "\n")
