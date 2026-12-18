"""General test: does some face of STAB(G) have a face-defining matrix (rows = tight cliques)
of the form [A | unit columns] (up to column permutation) with A square mnTU?"""
import itertools, numpy as np, networkx as nx
from mntu import stable_sets, is_minimally_nonTU
from boxperfect import constraints
def has_extension_face(G):
    G = nx.convert_node_labels_to_integers(G); n = G.number_of_nodes()
    E = {tuple(sorted(e)) for e in G.edges()}
    cl = [frozenset(c) for c in nx.enumerate_all_cliques(G) if len(c) >= 2]
    V = []
    for S in stable_sets(n, E):
        x = np.zeros(n, dtype=int); x[list(S)] = 1; V.append(x)
    V = np.array(V)
    Cm = np.array([[1 if v in c else 0 for v in range(n)] for c in cl])
    tight = (V @ Cm.T == 1)                 # vertex x clique
    seen = set()
    # faces cut out by clique equalities only: closure of every subset of cliques is too many;
    # instead iterate over candidate row sets directly (k rows, k <= n-1) and test the face.
    for k in range(3, n):
        for rows in itertools.combinations(range(len(cl)), k):
            B = Cm[list(rows)]
            if np.linalg.matrix_rank(B) < k: continue
            colsum = B.sum(axis=0)
            if (colsum == 0).any(): continue          # every vertex must be in some row
            unit = [j for j in range(n) if colsum[j] == 1]
            for C in itertools.combinations(range(n), k):
                if any(j not in C and colsum[j] != 1 for j in range(n)): continue
                A = B[:, list(C)]
                if abs(round(np.linalg.det(A))) < 2 or not is_minimally_nonTU(A.tolist()): continue
                if len(C) == n: continue                # need at least one unit column
                pts = V[np.all(tight[:, list(rows)], axis=1)]
                if len(pts) and np.linalg.matrix_rank(pts[1:] - pts[0]) == n - k if len(pts) > 1 else n - k == 0:
                    return True, [sorted(cl[r]) for r in rows], list(C)
    return False, None
if __name__ == "__main__":
    lines = open("../data/census_8.txt").read().splitlines()
    for l in lines:
        if not l.startswith("graph6"): continue
        g6 = l.split()[0].split("=")[1]; G = nx.from_graph6_bytes(g6.encode())
        print(g6, "general extension face:", has_extension_face(G)[0])
    # CGR's second unfolding: X={c,e}, Y={b,c,d}
    Gv2 = nx.Graph([("b","c"),("a","b"),("a","c"),("d","b"),("e","c"),("x","c"),("x","e"),
                    ("y","b"),("y","c"),("y","d"),("z","x"),("z","y")])
    G4 = nx.from_graph6_bytes(b"G?qm`{")
    print("4th graph ≅ CGR second unfolding (X={c,e},Y={b,c,d}):", nx.is_isomorphic(G4, Gv2), "| Gv2 edges:", Gv2.number_of_edges())
