"""Candidate infinite families.
F1(n): n odd >= 3, m = n+1:  A = [[1, 1^T], [1, J - C_n]]  (all-ones row + complemented odd cycle)
F2(n): rows of F1 with ... (see notebook)"""
import itertools, sys, numpy as np
from mntu import *
from constructions import cycle_matrix
def F1(n):
    C = cycle_matrix(n)
    return [[1] * (n + 1)] + [[1] + [1 - C[i][j] for j in range(n)] for i in range(n)]
def fast_mntu(A):
    """all proper square minors in {0,±1} and |det|=2, via numpy (exact for small ints)."""
    A = np.array(A); m = len(A)
    for t in range(2, m):
        for R in itertools.combinations(range(m), t):
            sub = A[list(R)]
            for C in itertools.combinations(range(m), t):
                d = round(np.linalg.det(sub[:, list(C)]))
                if abs(d) > 1: return False
    return round(abs(np.linalg.det(A))) == 2
if __name__ == "__main__":
    for n in (3, 5, 7):
        A = F1(n); print("F1(%d)" % n, ["".join(map(str, r)) for r in A], "mnTU:", fast_mntu(A))

def F2(n):
    """n odd >= 3, m = n+1. Columns 0..n; cycle on 1..n with edges e_i={i,i+1}, e_n={n,1}.
    Rows: all-ones; {0} ∪ ({1..n} \\ e_n); e_1..e_{n-1}."""
    rows = [[1] * (n + 1)]
    rows.append([1] + [0 if j in (n, 1) else 1 for j in range(1, n + 1)])
    for i in range(1, n):
        rows.append([0] + [1 if j in (i, i + 1) else 0 for j in range(1, n + 1)])
    return rows

def F3(t):
    """t >= 2, m = 2t+1. Columns: path v_1..v_{2t} (indices 0..2t-1) and u (index 2t).
    Rows: all but v_1; all but v_{2t}; path edges {v_i, v_{i+1}}."""
    m = 2 * t + 1
    rows = [[0 if j == 0 else 1 for j in range(m)], [0 if j == 2 * t - 1 else 1 for j in range(m)]]
    for i in range(2 * t - 1):
        rows.append([1 if j in (i, i + 1) else 0 for j in range(m)])
    return rows
