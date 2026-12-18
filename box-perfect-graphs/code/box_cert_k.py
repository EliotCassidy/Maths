"""Certificates x = (A^{-1}(k1 - x_T^ext), x_T), x_T integral in [0,k]^R, x in k*STAB(G).
Such x is a vertex of k*STAB(G) ∩ {x_T fixed} (tight system [A|I_R; 0|I] nonsingular)."""
import itertools, sys
import networkx as nx
from fractions import Fraction
from mntu import build_extension, inverse_frac
from constructions import construct_heavy, construct_wm1
from families import F2, F3
def search(A, R, H, kmax=6):
    m = len(A); Ainv = inverse_frac(A); M, nG, EG = build_extension(A, R, H)
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG); cl = list(nx.find_cliques(Gx))
    for k in range(2, kmax + 1):
        for xt in itertools.product(range(k + 1), repeat=len(R)):
            b = [k] * m
            for i, v in zip(R, xt): b[i] -= v
            xc = [sum(Ainv[j][i] * b[i] for i in range(m)) for j in range(m)]
            if all(v.denominator == 1 for v in xc) or any(v < 0 for v in xc): continue
            x = xc + [Fraction(v) for v in xt]
            if all(sum(x[v] for v in c) <= k for c in cl):
                return k, xt, [str(v) for v in xc]
    return None
for name, A in (("F2(5)", F2(5)), ("F3(3)", F3(3)), ("F2(7)", F2(7))):
    w = max(map(sum, A)); R, H = construct_heavy(A) if w == len(A) else construct_wm1(A)
    print(name, search(A, R, H, kmax=4 if len(A) > 6 else 6), flush=True)
