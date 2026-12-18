"""Independent check with the box-perfection machinery of boxperfect.py: for every mnTU A of a non-TU chordal G,
the face F_A of STAB(G) (all clique rows of A tight) has tight-constraint row basis that is NOT equimodular."""
import sys, subprocess, itertools, networkx as nx, numpy as np
from multiprocessing import Pool
from chordal_test import tu
from mntu import is_minimally_nonTU
from boxperfect import constraints, row_basis, equimodular
from leaf_face_check import stable_exact
def check(g6):
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    if not nx.is_chordal(G): return None
    n = G.number_of_nodes(); cl = [frozenset(c) for c in nx.find_cliques(G)]
    B = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    if tu(B): return None
    Acon, b = constraints(n, set(G.edges())); out = []
    for k in range(3, min(len(cl), n) + 1):
        for rows in itertools.combinations(range(len(cl)), k):
            for S in itertools.combinations(range(n), k):
                A = B[np.ix_(rows, S)]
                if abs(round(np.linalg.det(A))) != 2 or not is_minimally_nonTU(A.tolist()): continue
                pts = stable_exact(G, [cl[r] for r in rows])
                V = np.array([[1 if v in P else 0 for v in range(n)] for P in pts])
                T = np.all(V @ Acon.T == b, axis=0)
                Bb = row_basis(Acon[T])
                out.append((Bb.shape[0] == k, not equimodular(Bb)))
    return g6, out
if __name__ == "__main__":
    if sys.argv[1] == 'g6': print(check(sys.argv[2])); sys.exit()
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    with Pool(2) as p: res = [r for r in p.imap_unordered(check, gs, chunksize=64) if r]
    allc = [x for r in res for x in r[1]]
    print("n=%d graphs=%d faces=%d rank==k:%d nonequimodular:%d" % (n, len(res), len(allc), sum(a for a, _ in allc), sum(b for _, b in allc)))
