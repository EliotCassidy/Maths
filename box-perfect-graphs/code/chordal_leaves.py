"""For chordal G with non-TU clique matrix: for each mnTU submatrix A (rows = maximal cliques,
cols = S) take the Steiner subtree T' of the rows in a clique tree, R = leaf rows of T'.
Check the Lemma-2.4 spanning condition with H = G[S]:
  {s in {0,1}^R : x_s = A^{-1}(1 - I_R s) in {0,1}^S, supp(x_s) stable in G} affinely spans R^R."""
import sys, subprocess, itertools, networkx as nx, numpy as np
from fractions import Fraction
from multiprocessing import Pool
from chordal_test import tu
from mntu import is_minimally_nonTU, inverse_frac, affine_dim_exact
def clique_tree(G):
    cl = [frozenset(c) for c in nx.find_cliques(G)]
    W = nx.Graph()
    W.add_nodes_from(range(len(cl)))
    for i, j in itertools.combinations(range(len(cl)), 2):
        if cl[i] & cl[j]: W.add_edge(i, j, weight=len(cl[i] & cl[j]))
    T = nx.maximum_spanning_tree(W)
    return cl, T
def steiner_leaves(T, rows):
    sub = set()
    for a, b in itertools.combinations(rows, 2): sub |= set(nx.shortest_path(T, a, b))
    if len(rows) == 1: sub = set(rows)
    S = T.subgraph(sub)
    return [r for r in rows if S.degree(r) <= 1]
def spanning_ok(G, A, S, R_idx):
    Ainv = inverse_frac(A); k = len(A); pts = []
    for bits in itertools.product((0, 1), repeat=len(R_idx)):
        b = [1] * k
        for i, bi in zip(R_idx, bits):
            if bi: b[i] = 0
        x = [sum(Ainv[j][i] * b[i] for i in range(k)) for j in range(k)]
        if all(v in (0, 1) for v in x):
            P = [S[j] for j in range(k) if x[j] == 1]
            if all(not G.has_edge(a, c) for a, c in itertools.combinations(P, 2)): pts.append(list(bits))
    return pts and affine_dim_exact(pts) == len(R_idx)
def analyse(g6):
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    if not nx.is_chordal(G): return None
    cl, T = clique_tree(G); n = G.number_of_nodes()
    B = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    if tu(B): return None
    some, allA, cnt = False, True, 0
    for k in range(3, min(len(cl), n) + 1):
        for rows in itertools.combinations(range(len(cl)), k):
            for S in itertools.combinations(range(n), k):
                A = B[np.ix_(rows, S)]
                if abs(round(np.linalg.det(A))) != 2 or not is_minimally_nonTU(A.tolist()): continue
                cnt += 1
                L = steiner_leaves(T, list(rows)); R_idx = [rows.index(r) for r in L]
                ok = spanning_ok(G, A.tolist(), list(S), R_idx)
                some |= bool(ok); allA &= bool(ok)
    return g6, cnt, some, allA
if __name__ == "__main__":
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    with Pool(2) as p: res = [r for r in p.imap_unordered(analyse, gs, chunksize=64) if r]
    print("n=%d nonTU chordal=%d  some-A-with-leaf-R-works=%d  all-A-work=%d" % (n, len(res), sum(r[2] for r in res), sum(r[3] for r in res)))
    print("failures (none works):", [r[0] for r in res if not r[2]][:10])
    print("graphs where some A fails:", [r[0] for r in res if not r[3]][:10])
