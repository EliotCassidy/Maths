"""Uncovered-set family U(A) = { U(P) : P a packing of columns } where a packing
is a set of columns with pairwise disjoint supports and U(P) = rows not hit.
Theorem (notebook §4): when G(A) is perfect, r(A) = rho(A) := min{|R| :
{chi_U : U in U(A), U ⊆ R} affinely spans R^R}; in general r(A) >= rho(A)."""
import itertools
from mntu import *

def packings(A):
    m = len(A); n = len(A[0])
    cols = [frozenset(i for i in range(m) if A[i][j]) for j in range(n)]
    out = []
    def bt(j, used, P):
        if j == n: out.append((tuple(P), frozenset(range(m)) - used)); return
        bt(j + 1, used, P)
        if not (cols[j] & used): P.append(j); bt(j + 1, used | cols[j], P); P.pop()
    bt(0, frozenset(), [])
    return out

def rho(A, start=0):
    m = len(A)
    fam = [U for _, U in packings(A)]
    for r in range(start, m + 1):
        for R in itertools.combinations(range(m), r):
            Rs = set(R)
            pts = [[1 if i in U else 0 for i in R] for U in fam if U <= Rs]
            if pts and affine_dim_exact(pts) == r: return r, R
    return None
