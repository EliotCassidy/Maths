"""Light check of Conjecture 1 for larger m (uses the proven reduction, Lemma 2.4 / eq. (rho);
no end-to-end brute force).  Requires G(A) perfect (checked); otherwise reports it."""
import sys, itertools, numpy as np
from multiprocessing import Pool
from mntu import parse_line, column_graph, is_perfect, inverse_frac
from uncovered import packings
def aff_rank(P):
    P = np.array(P, dtype=float)
    return len(P) - 1 if len(P) <= 1 else np.linalg.matrix_rank(P[1:] - P[0])
def feasible(fam, m, r):
    for R in itertools.combinations(range(m), r):
        Rbar = [i for i in range(m) if i not in R]
        pts = [u[list(R)] for u in fam if not u[Rbar].any()]
        if len(pts) > r and aff_rank(pts) == r: return True
    return False
def analyse(line):
    A = [list(r) for r in parse_line(line)]; m = len(A)
    n, E = column_graph(A)
    if not is_perfect(n, E): return ("GA imperfect", line.strip())
    w = max(map(sum, A)); pred = max(3, w - 1)
    fam = [np.array([1 if i in U else 0 for i in range(m)]) for _, U in packings(A)]
    exact = all(sum(r) in (0, 1) for r in inverse_frac(A))
    ok = feasible(fam, m, pred) and not any(feasible(fam, m, r) for r in range(1, pred)) and (feasible(fam, m, 0) == exact)
    return ((m, w, exact, ok), line.strip())
if __name__ == "__main__":
    lines = open(sys.argv[1]).read().splitlines()
    with Pool(int(sys.argv[2])) as p: res = p.map(analyse, lines, chunksize=4)
    st = {}
    for k, l in res: st[k if isinstance(k, tuple) else (k,)] = st.get(k if isinstance(k, tuple) else (k,), 0) + 1
    for k, v in sorted(st.items(), key=str): print("(m, wmax, exactcover, conjecture_holds) =", k, ":", v)
