"""Generic certificate: for an extension [A|I_R] describing face F of STAB(G), set k=2,
fix x_t = 1 (t in R), and x_C = A^{-1}(2*1 - 1_R).  If x >= 0 and x(Q) <= 2 for all
maximal cliques Q of G, then x is a vertex of 2*STAB(G) ∩ box (tight system [A|I_R;0|I]
is nonsingular), fractional iff |R| is odd.  Exact rational arithmetic."""
import networkx as nx, sympy
from fractions import Fraction
from mntu import build_extension, column_graph, inverse_frac
from constructions import construct_heavy, construct_wm1, construct_cycle, construct_cycle_II
from families import F2, F3
def generic(A, R, H):
    m = len(A); Ainv = inverse_frac(A)
    b = [2 - (1 if i in R else 0) for i in range(m)]
    xc = [sum(Ainv[j][i] * b[i] for i in range(m)) for j in range(m)]
    M, nG, EG = build_extension(A, R, H)
    x = xc + [Fraction(1)] * len(R)
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG)
    ok = all(v >= 0 for v in x) and all(sum(x[v] for v in c) <= 2 for c in nx.find_cliques(Gx))
    return ok, [str(v) for v in xc]
cases = [("C3", *construct_cycle(3)), ("C5", *construct_cycle(5)), ("C7(II)", *construct_cycle_II(7))]
for name, A in (("F2(3)", F2(3)), ("F2(5)", F2(5)), ("F2(7)", F2(7)), ("F3(2)", F3(2)), ("F3(3)", F3(3)), ("F3(4)", F3(4))):
    w = max(map(sum, A)); R, H = construct_heavy(A) if w == len(A) else construct_wm1(A); cases.append((name, A, R, H))
for name, A, R, H in cases:
    ok, xc = generic(A, R, H); print(name, "|R|=%d" % len(R), "certificate valid:", ok, "x_C =", xc)

import itertools
def generic_subset(A, R, H):
    m = len(A); Ainv = inverse_frac(A); M, nG, EG = build_extension(A, R, H)
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG); cl = list(nx.find_cliques(Gx))
    for k in range(1, len(R) + 1, 2):
        for Rp in itertools.combinations(R, k):
            b = [2 - (1 if i in Rp else 0) for i in range(m)]
            xc = [sum(Ainv[j][i] * b[i] for i in range(m)) for j in range(m)]
            x = xc + [Fraction(1 if i in Rp else 0) for i in R]
            if all(v >= 0 for v in x) and all(sum(x[v] for v in c) <= 2 for c in cl):
                return Rp, [str(v) for v in xc]
    return None
print("--- subset version ---")
for name, A, R, H in cases:
    print(name, generic_subset(A, R, H))
