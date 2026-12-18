"""Targeted search for a principal-box-integrality violation: k*STAB(G) ∩ [l,u] with a
fractional vertex, l,u integral.  Vertices are found by HiGHS (simplex) with random
objectives, then verified exactly: the vertex is re-solved as the unique solution of n
linearly independent tight constraints in rational arithmetic."""
import itertools, random, sys
import numpy as np, networkx as nx, sympy
from scipy.optimize import linprog
from mntu import build_extension, column_graph
from constructions import construct_heavy, construct_wm1
from families import F2, F3

def search(nG, EG, tvert, k=2, trials=60, seed=0):
    rnd = random.Random(seed)
    Gx = nx.Graph(); Gx.add_nodes_from(range(nG)); Gx.add_edges_from(EG)
    cl = [sorted(c) for c in nx.find_cliques(Gx)]
    Aub = np.array([[1 if j in c else 0 for j in range(nG)] for c in cl]); bub = np.full(len(cl), k)
    for fix in itertools.product((0, 1), repeat=len(tvert)):
        l = [0] * nG; u = [k] * nG
        for t, f in zip(tvert, fix): l[t] = u[t] = f
        for _ in range(trials):
            c = [rnd.uniform(-1, 1) for _ in range(nG)]
            res = linprog(c, A_ub=Aub, b_ub=bub, bounds=list(zip(l, u)), method="highs-ds")
            if res.status != 0: continue
            x = res.x
            if np.all(np.abs(x - np.round(x)) < 1e-7): continue
            # exact re-verification: collect tight constraints, solve rationally
            rows, rhs = [], []
            for i, cc in enumerate(cl):
                if abs(Aub[i] @ x - k) < 1e-7: rows.append(list(Aub[i])); rhs.append(k)
            for j in range(nG):
                if abs(x[j] - l[j]) < 1e-7 or abs(x[j] - u[j]) < 1e-7:
                    e = [0] * nG; e[j] = 1; rows.append(e); rhs.append(l[j] if abs(x[j] - l[j]) < 1e-7 else u[j])
            Mx = sympy.Matrix(rows)
            if Mx.rank() < nG: continue
            sol = Mx.solve_least_squares(sympy.Matrix(rhs)) if Mx.rows > nG else Mx.LUsolve(sympy.Matrix(rhs))
            feas = all(sum(Aub[i][j] * sol[j] for j in range(nG)) <= k for i in range(len(cl))) and \
                   all(l[j] <= sol[j] <= u[j] for j in range(nG)) and Mx * sol == sympy.Matrix(rhs)
            if feas and any(sympy.Rational(v).q != 1 for v in sol):
                return {"k": k, "fixed t": dict(zip(tvert, fix)), "vertex": [str(v) for v in sol]}
    return None

if __name__ == "__main__":
    for name, A in (("C3 (3-sun)", [[1,1,0],[0,1,1],[1,0,1]]), ("F2(3)", F2(3)), ("F2(5)", F2(5)), ("F3(2)", F3(2)), ("F3(3)", F3(3))):
        m = len(A); w = max(map(sum, A))
        if name.startswith("C3"):
            n, E = column_graph(A); R, H = [0, 1, 2], E
        else:
            R, H = construct_heavy(A) if w == m else construct_wm1(A)
        M, nG, EG = build_extension(A, R, H)
        print(name, "|V(G)|=%d" % nG, search(nG, EG, list(range(m, nG))), flush=True)
