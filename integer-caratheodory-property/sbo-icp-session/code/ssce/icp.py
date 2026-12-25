"""(i) saturated lattice simplex with vertices in V containing p ; (ii) ICP decomposition of w (= k p)."""
from fractions import Fraction as Fr
from itertools import combinations
from gx import rref, hnf_rows, delta, rank
def bary(S, p):
    """barycentric coords of p w.r.t. affinely independent S (list of tuples), or None if p not in aff S"""
    n = len(p); m = len(S)
    rows = [[Fr(S[j][i]) for j in range(m)] + [Fr(p[i])] for i in range(n)] + [[Fr(1)] * m + [Fr(1)]]
    R, piv = rref(rows, m + 1)
    if m in piv: return None
    lam = [Fr(0)] * m
    for i, c in enumerate(piv): lam[c] = R[i][m]
    return lam
def affinely_independent(S):
    D = [[a - b for a, b in zip(s, S[0])] for s in S[1:]]
    return not D or rank(D, len(S[0])) == len(D)
def saturated_simplex(V, p, maxsize=None):
    d = len(V[0]); maxsize = maxsize or d + 1
    for sz in range(1, maxsize + 1):
        for S in combinations(V, sz):
            if not affinely_independent(list(S)): continue
            lam = bary(list(S), p)
            if lam is None or any(l < 0 for l in lam): continue
            D = [[a - b for a, b in zip(s, S[0])] for s in S[1:]]
            if delta(hnf_rows(D) if D else []) == 1 and (not D or len(hnf_rows(D)) == len(D)):
                # saturation: Z<D> = Z^n ∩ span D  <=> gcd of maximal minors of D is 1 (D independent)
                return S, lam
    return None
def icp_decomp(V, w, k):
    d = len(V[0])
    p = [Fr(x, k) for x in w]
    dimQ = len(hnf_rows([[a - b for a, b in zip(v, V[0])] for v in V[1:]]))
    for S in combinations(V, dimQ + 1):
        if not affinely_independent(list(S)): continue
        lam = bary(list(S), p)
        if lam is None or any(l < 0 for l in lam): continue
        n = [l * k for l in lam]
        if all(x.denominator == 1 for x in n): return S, [int(x) for x in n]
    return None
