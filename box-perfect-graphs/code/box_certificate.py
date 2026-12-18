"""Independent sanity check of Prop. 2.7: find integral k, integral box [l,u] such that
k*STAB(G) ∩ [l,u] has a fractional vertex (so STAB(G) is not principally box-integer,
hence not box-TDI by Chervet–Grappe–Robert; and directly not box-integer-after-scaling).
Brute-force vertex enumeration with exact rational arithmetic."""
import itertools, sys
from fractions import Fraction
import networkx as nx, sympy
from mntu import build_extension, column_graph
from constructions import construct_heavy
from families import F2

def vertices(Arows, b):
    n = len(Arows[0]); out = set()
    for S in itertools.combinations(range(len(Arows)), n):
        M = sympy.Matrix([Arows[i] for i in S])
        if M.det() == 0: continue
        x = M.LUsolve(sympy.Matrix([b[i] for i in S]))
        if all(sum(Arows[i][j] * x[j] for j in range(n)) <= b[i] for i in range(len(Arows))):
            out.add(tuple(x))
    return out

def certificate(nG, EG, kmax=2):
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG)
    cl = [sorted(c) for c in nx.find_cliques(Gx)]
    for k in range(1, kmax + 1):
        for l in itertools.product(range(k + 1), repeat=nG):
            # upper bounds u = k except try u_j in {l_j..k}: restrict to u = l+? keep small: u in {l, k}
            for umask in range(1 << nG):
                u = [l[j] if umask >> j & 1 else k for j in range(nG)]
                if any(u[j] < l[j] for j in range(nG)): continue
                rows, b = [], []
                for c in cl: rows.append([1 if j in c else 0 for j in range(nG)]); b.append(k)
                for j in range(nG):
                    e = [0] * nG; e[j] = 1; rows.append(e); b.append(u[j])
                    e2 = [0] * nG; e2[j] = -1; rows.append(e2); b.append(-l[j])
                for v in vertices(rows, b):
                    if any(sympy.Rational(x).q != 1 for x in v):
                        return k, l, u, v
    return None

if __name__ == "__main__":
    A = [[1, 1, 0], [0, 1, 1], [1, 0, 1]]
    n, E = column_graph(A); M, nG, EG = build_extension(A, [0, 1, 2], E)
    print("3-sun:", certificate(nG, EG))
