"""Direct check of the corollary: for chordal G with non-TU clique matrix and EVERY mnTU submatrix A
(rows = maximal cliques K_1..K_k, columns S), the face F_A = {x in STAB(G): x(K_i)=1 for all rows i}
has affine hull {x : B x = 1} (B = the k rows over ALL vertices), i.e. dim F_A = n - k, and B is not
equimodular (some vertex meets an odd number of the rows K_i -> a maximal minor that is odd).
usage: python leaf_face_check.py n   (or: python leaf_face_check.py g6 <graph6>)"""
import sys, subprocess, itertools, networkx as nx, numpy as np, sympy
from multiprocessing import Pool
from chordal_test import tu
from mntu import is_minimally_nonTU
def stable_exact(G, rows_sets):
    n = G.number_of_nodes(); res = []
    def rec(v, chosen, cnt):
        if v == n:
            if all(c == 1 for c in cnt): res.append(chosen)
            return
        rec(v + 1, chosen, cnt)
        if all(not G.has_edge(v, u) for u in chosen):
            new = [c + (1 if v in K else 0) for c, K in zip(cnt, rows_sets)]
            if all(c <= 1 for c in new): rec(v + 1, chosen + [v], new)
    rec(0, [], [0] * len(rows_sets)); return res
def check(g6):
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    if not nx.is_chordal(G): return None
    n = G.number_of_nodes(); cl = [frozenset(c) for c in nx.find_cliques(G)]
    B = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    if tu(B): return None
    cnt = 0; bad = []
    for k in range(3, min(len(cl), n) + 1):
        for rows in itertools.combinations(range(len(cl)), k):
            for S in itertools.combinations(range(n), k):
                A = B[np.ix_(rows, S)]
                if abs(round(np.linalg.det(A))) != 2 or not is_minimally_nonTU(A.tolist()): continue
                cnt += 1
                pts = stable_exact(G, [cl[r] for r in rows])
                vec = [[1 if v in P else 0 for v in range(n)] for P in pts]
                d = sympy.Matrix([[a - b for a, b in zip(p, vec[0])] for p in vec]).rank() if pts else -1
                odd = any(sum(1 for r in rows if v in cl[r]) % 2 == 1 for v in range(n))
                if d != n - k or not odd: bad.append((rows, S, d, odd))
    return g6, cnt, bad
if __name__ == "__main__":
    if sys.argv[1] == 'g6': print(check(sys.argv[2])); sys.exit()
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    with Pool(2) as p: res = [r for r in p.imap_unordered(check, gs, chunksize=64) if r]
    print("n=%d nonTU chordal graphs=%d  mnTU submatrices=%d  failures=%d" % (n, len(res), sum(r[1] for r in res), sum(len(r[2]) for r in res)))
    for r in res:
        if r[2]: print("FAIL", r)
