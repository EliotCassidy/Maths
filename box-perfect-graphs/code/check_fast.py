"""Fast version of check_conj.py for m = 8 (numpy ranks; entries are small integers so
floating-point rank on <= 9x9 0/1/±1 matrices is exact in practice; every positive
verdict for the optimum is still re-verified exactly by verify_face)."""
import sys, itertools, numpy as np
from multiprocessing import Pool
from fractions import Fraction
from mntu import parse_line, column_graph, is_perfect, inverse_frac, is_equimodular
from uncovered import packings
from solver import r_values, verify_result

def aff_rank(P):
    P = np.array(P, dtype=float)
    if len(P) <= 1: return len(P) - 1
    return np.linalg.matrix_rank(P[1:] - P[0])

def analyse(line):
    A = [list(r) for r in parse_line(line)]; m = len(A)
    n, E = column_graph(A); pf = is_perfect(n, E)
    wmax = max(map(sum, A)); pred = max(3, wmax - 1)
    Ainv = inverse_frac(A)
    half = all(abs(x) == Fraction(1, 2) for r in Ainv for x in r)
    exact = all(sum(r) in (0, 1) for r in Ainv)
    if pf:
        fam = [np.array([1 if i in U else 0 for i in range(m)]) for _, U in packings(A)]
        sizes = {}
        for r in range(m + 1):
            for R in itertools.combinations(range(m), r):
                Rbar = [i for i in range(m) if i not in R]
                pts = [u[list(R)] for u in fam if not u[Rbar].any()]
                if pts and aff_rank(pts) == r: sizes[r] = R; break
        rplus = min(k for k in sizes if k > 0); r0 = 0 in sizes
        interval = sorted(k for k in sizes if k > 0) == list(range(rplus, m + 1))
        R = sizes[rplus]; H = sorted(E)
    else:
        res = r_values(A); rplus = res["r_free"]; r0 = False; interval = None
        R = res["free_R"]; H = res["free_H"]
    ok_face, msg, eqm = verify_result(A, R, H)
    return (m, pf, wmax, r0, rplus, interval, ok_face, eqm, half), (rplus == pred and r0 == exact and ok_face and not eqm and half), line.strip()

if __name__ == "__main__":
    lines = open(sys.argv[1]).read().splitlines()
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p:
        res = p.map(analyse, lines, chunksize=8)
    stats = {}
    for key, ok, line in res: stats[key] = stats.get(key, 0) + 1
    for k, v in sorted(stats.items(), key=str):
        print("m=%d GApf=%s wmax=%d exactcover(r=0)=%s r+=%s interval=%s verified=%s equimodular=%s inv_half=%s : %d" % (*k, v))
    bad = [l for k, ok, l in res if not ok]
    print("total", len(res), "violations:", len(bad)); [print(b) for b in bad[:10]]
