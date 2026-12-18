"""Interpretation II check: are the rows of M exactly the maximal cliques of G that are
tight on the face F (and is every row a maximal clique)?"""
import networkx as nx, itertools
from mntu import *
from constructions import construct_cycle, construct_heavy, construct_wm1, construct_r0
from families import F2, F3
def interp2(A, R, H):
    M, nG, EG = build_extension(A, R, H)
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG)
    m, N = M.shape
    pts = []
    for S in stable_sets(nG, EG):
        x = [0] * N
        for v in S: x[v] = 1
        if all(int(M[i] @ np.array(x)) == 1 for i in range(m)): pts.append(set(S))
    maxcl = [frozenset(c) for c in nx.find_cliques(Gx)]
    tight = {c for c in maxcl if all(len(c & p) == 1 for p in pts)}
    rows = {frozenset(j for j in range(N) if M[i, j]) for i in range(m)}
    return rows == tight, rows <= set(maxcl), len(tight - rows)
if __name__ == "__main__":
    for m in (3, 5, 7, 9):
       A, R, H = construct_cycle(m); print("C_%d" % m, interp2(A, R, H))
    for name, A in (("F2(5)", F2(5)), ("F2(7)", F2(7)), ("F3(3)", F3(3)), ("F3(4)", F3(4))):
       w = max(map(sum, A)); R, H = construct_heavy(A) if w == len(A) else construct_wm1(A)
       print(name, interp2(A, R, H))
    stats = {}
    for m in (4, 5, 6, 7):
       for line in open("../data/mntu_dlex_%d.txt" % m):
           A = [list(r) for r in parse_line(line)]
           R, H = construct_heavy(A); k = ("heavy", m) + interp2(A, R, H); stats[k] = stats.get(k, 0) + 1
    for k, v in sorted(stats.items()): print(k, v)
