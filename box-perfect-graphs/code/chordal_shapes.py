import sys, subprocess, itertools, networkx as nx, numpy as np
from collections import Counter
from multiprocessing import Pool
from chordal_test import tu
from chordal_leaves import clique_tree
from mntu import is_minimally_nonTU
def shape(g6):
    G = nx.convert_node_labels_to_integers(nx.from_graph6_bytes(g6.encode()))
    if not nx.is_chordal(G): return []
    cl, T = clique_tree(G); n = G.number_of_nodes()
    B = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    if tu(B): return []
    out = []
    for k in range(3, min(len(cl), n) + 1):
        for rows in itertools.combinations(range(len(cl)), k):
            for S in itertools.combinations(range(n), k):
                A = B[np.ix_(rows, S)]
                if abs(round(np.linalg.det(A))) != 2 or not is_minimally_nonTU(A.tolist()): continue
                sub = set(rows)
                for a, b in itertools.combinations(rows, 2): sub |= set(nx.shortest_path(T, a, b))
                Tp = T.subgraph(sub)
                leaves = [r for r in rows if Tp.degree(r) <= 1]
                branch = [x for x in sub if Tp.degree(x) >= 3]
                steiner = [x for x in sub if x not in rows]
                internal_rows = [r for r in rows if Tp.degree(r) >= 2]
                out.append((k, len(leaves), len(branch), len(steiner), len(internal_rows), max(Tp.degree(x) for x in sub)))
    return out
if __name__ == "__main__":
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    c = Counter()
    with Pool(2) as p:
        for lst in p.imap_unordered(shape, gs, chunksize=64):
            for t in lst: c[t] += 1
    print("(k, #leaf rows, #branch nodes, #Steiner nodes, #internal rows, maxdeg) : count")
    for k, v in sorted(c.items()): print(k, v)
