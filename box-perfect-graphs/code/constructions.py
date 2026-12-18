r"""Explicit constructions from the proofs (notebook §5), verified by brute force.
 (a) Theorem 6: odd cycle C_m, R = {e_0, e_1, e_{m-1}}, H = cograph (join).
 (b) Theorem 5: any A (m>=4), heaviest row k, R=[m]\{k}, H = K_m minus a star forest.
 (c) Theorem 7: m odd, wmax = m-1, R = [m]\{k,d}, H = K_m minus a star.
 (d) Theorem 3: r=0 when A^{-1}1 is 0/1: H = complete split graph."""
import itertools, sys
from fractions import Fraction
from mntu import *

def cycle_matrix(m):  # rows = edges {i,i+1}, columns = vertices
    return [[1 if j in (i, (i + 1) % m) else 0 for j in range(m)] for i in range(m)]

def construct_cycle(m):
    A = cycle_matrix(m)
    # vertices 0..m-1; R = edges {0,1},{1,2},{m-1,0}  (rows 0,1,m-1)
    R = [0, 1, m - 1]
    Oprime = [v for v in range(2, m) if v % 2 == 0]   # vertices 2,4,...,m-1 (relabelled analogue of {3,5,..,m})
    E_ = [v for v in range(2, m) if v % 2 == 1]       # 3,5,...,m-2
    # H = join of stable set Oprime with (stable set E_ ∪ edge {0,1})
    H = {(0, 1)} | {tuple(sorted((a, b))) for a in Oprime for b in E_ + [0, 1]}
    return A, R, H

def construct_heavy(A):
    m = len(A); k = max(range(m), key=lambda i: sum(A[i]))
    J = [j for j in range(m) if A[k][j]]; K = [l for l in range(m) if not A[k][l]]
    col = [set(i for i in range(m) if A[i][j]) for j in range(m)]
    nonedges = set()
    for l in K:
        js = [j for j in J if not (col[j] & col[l])]
        assert js, "Helly argument failed"
        nonedges.add(tuple(sorted((l, js[0]))))
    H = {p for p in itertools.combinations(range(m), 2) if p not in nonedges}
    return [i for i in range(m) if i != k], H

def construct_wm1(A):
    m = len(A); k = next(i for i in range(m) if sum(A[i]) == m - 1)
    l0 = next(j for j in range(m) if not A[k][j])
    col = [set(i for i in range(m) if A[i][j]) for j in range(m)]
    N = {j for j in range(m) if j != l0 and col[j] & col[l0]}
    d = next(i for i in range(m) if all(A[i][j] for j in N | {l0}))
    H = {p for p in itertools.combinations(range(m), 2)
         if not (l0 in p and (p[0] if p[1] == l0 else p[1]) not in N)}
    return [i for i in range(m) if i not in (k, d)], H

def construct_r0(A):
    m = len(A); x = [sum(r) for r in inverse_frac(A)]
    S = {j for j in range(m) if x[j] == 1}
    H = {p for p in itertools.combinations(range(m), 2) if not (p[0] in S and p[1] in S)}
    return [], H

def check(A, R, H):
    M, nG, EG = build_extension(A, R, H)
    ok, msg = verify_face(M, nG, EG)
    return ok, is_perfect(nG, EG), msg

if __name__ == "__main__":
    for m in (3, 5, 7, 9, 11):
        A, R, H = construct_cycle(m)
        print("C_%d" % m, "mnTU", is_minimally_nonTU(A) if m <= 9 else "(skip)", "r=3 construction:", check(A, R, H))
    for m in range(4, 8):
        for line in open("../data/mntu_dlex_%d.txt" % m):
            A = [list(r) for r in parse_line(line)]
            R, H = construct_heavy(A); c = check(A, R, H)
            assert c[0] and c[1], (A, c)
            if max(map(sum, A)) == m - 1:
                R, H = construct_wm1(A); c = check(A, R, H); assert c[0] and c[1] and len(R) == m - 2, (A, c)
            if all(sum(r) in (0, 1) for r in inverse_frac(A)):
                R, H = construct_r0(A); c = check(A, R, H); assert c[0] and c[1], (A, c)
        print("m=%d: constructions (b),(c),(d) verified on all enumerated matrices" % m)

def construct_cycle_II(m):
    """Interpretation-II-valid r=3 extension of C_m (m odd >= 5): R = edges {0,1},{1,2},{2,3}
    (rows 0,1,2), H = C_m + chord {0,2}."""
    A = cycle_matrix(m); n, E = column_graph(A)
    return A, [0, 1, 2], set(E) | {(0, 2)}
