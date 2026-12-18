"""Compute r(A) for 0/1 minimally non-TU A under two interpretations.

r_free(A):  G may be ANY perfect graph on the columns of M=[A|I_R] in which
            every row of M is a clique.
r_strict(A): G must be the column-intersection graph G(M) (no extra edges).

Reduction (Theorem 2 in notebook): for R ⊆ rows, the face is parametrised by
s ∈ {0,1}^R (s_i=1 iff t_i is chosen), x_s = A^{-1}(1-s); and M works iff
there is a perfect H ⊇ G(A) such that {s : x_s ∈{0,1}^n, supp(x_s) stable in H}
affinely spans R^R.  Every success is re-verified end-to-end by brute force
(verify_face + is_perfect on the actual graph G)."""
import itertools, sys, json
from fractions import Fraction
import numpy as np
from pysat.solvers import Minisat22
from mntu import *

def xs_vectors(A, Ainv, R):
    m = len(A); res = {}
    for bits in itertools.product((0, 1), repeat=len(R)):
        b = [1] * m
        for i, bi in zip(R, bits):
            if bi: b[i] = 0
        x = [sum(Ainv[j][i] * b[i] for i in range(m)) for j in range(m)]
        if all(v in (0, 1) for v in x):
            res[bits] = tuple(int(v) for v in x)
    return res

def perfect_sandwich(n, forced, forbidden):
    """SAT: find H with forced ⊆ E(H), E(H) ∩ forbidden = ∅, H perfect (SPGT)."""
    pairs = list(itertools.combinations(range(n), 2))
    var = {p: k + 1 for k, p in enumerate(pairs)}
    def v(a, b): return var[(a, b) if a < b else (b, a)]
    S = Minisat22()
    for p in forced:
        if p in forbidden or (p[1], p[0]) in forbidden: return None
        S.add_clause([v(*p)])
    for p in forbidden: S.add_clause([-v(*p)])
    for k in range(5, n + 1, 2):
        for sub in itertools.combinations(range(n), k):
            first = sub[0]
            for perm in itertools.permutations(sub[1:]):
                if perm[0] > perm[-1]: continue   # fix direction
                cyc = (first,) + perm
                cedges = {tuple(sorted((cyc[i], cyc[(i + 1) % k]))) for i in range(k)}
                others = [q for q in itertools.combinations(sub, 2) if q not in cedges]
                # forbid induced odd hole
                S.add_clause([-v(*e) for e in cedges] + [v(*q) for q in others])
                # forbid induced odd antihole
                S.add_clause([v(*e) for e in cedges] + [-v(*q) for q in others])
    if not S.solve(): return None
    model = set(l for l in S.get_model() if l > 0)
    return {p for p in pairs if var[p] in model}

def affinely_independent(pts):
    return affine_dim_exact([list(p) for p in pts]) == len(pts) - 1

def r_values(A, maxr=None, want_free=True):
    A = [list(r) for r in A]; m = len(A); n = len(A[0])
    Ainv = inverse_frac(A)
    nG, EA = column_graph(A)
    GA_perfect = is_perfect(n, EA)
    res = {"GA_perfect": GA_perfect, "r_strict": None, "r_free": None}
    for r in range(0, (maxr or m) + 1):
        for R in itertools.combinations(range(m), r):
            X = xs_vectors(A, Ainv, R)
            pts = list(X.keys())
            if affine_dim_exact([list(p) for p in pts]) < r: continue
            if GA_perfect and res["r_strict"] is None:
                res["r_strict"] = r; res["strict_R"] = R
            if want_free and res["r_free"] is None:
                # search affine bases of the valid points; perfect sandwich for each
                found = None
                for B in itertools.combinations(pts, r + 1):
                    if not affinely_independent(B): continue
                    forbidden = set()
                    for s in B:
                        sup = [j for j in range(n) if X[s][j]]
                        forbidden |= set(itertools.combinations(sup, 2))
                    H = perfect_sandwich(n, EA, forbidden)
                    if H is not None: found = (B, H); break
                if found:
                    res["r_free"] = r; res["free_R"] = R
                    res["free_H"] = sorted(found[1]); res["free_basis"] = found[0]
            if res["r_free"] is not None and (res["r_strict"] is not None or not GA_perfect):
                return res
    return res

def verify_result(A, R, H):
    M, nG, EG = build_extension(A, R, H)
    ok, msg = verify_face(M, nG, EG)
    return ok and is_perfect(nG, EG), msg, is_equimodular(M)[0]
