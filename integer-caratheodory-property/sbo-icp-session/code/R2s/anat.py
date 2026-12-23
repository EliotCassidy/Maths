"""Anatomy of split vertices (G0,G1) at e for a matroid pair (B1,B2) on n elements: face-matroid components of
the four face matroids N_j^i, the face graphs, and the common mod-l flows (face-graph criterion, ssproof Prop 2)."""
from lib9 import *
from math import gcd

def tight_sets(Bj, verts, n, e, side, rj):
    """tight sets S subset E' (bitmask) of the face spanned by verts (common bases, all with e in / not in)
    for M_j\\e (side 0) or M_j/e (side 1)"""
    Ep = ((1 << n) - 1) & ~(1 << e)
    out = []
    S = Ep
    while True:
        if side == 0: rr = rj[S]
        else: rr = rj[S | (1 << e)] - 1
        if all(pc(v & S) == rr for v in verts): out.append(S)
        if S == 0: break
        S = (S - 1) & Ep
    return out

def components(T, n, e):
    """classes of: every tight set contains both or neither"""
    Ep = [f for f in range(n) if f != e]
    sig = {f: tuple((S >> f) & 1 for S in T) for f in Ep}
    cl = {}
    for f in Ep: cl.setdefault(sig[f], []).append(f)
    return sorted(cl.values())

def modl_kernel(rows, cols, l):
    """basis of {y in F_l^cols : sum_{f in R} y_f = 0 for each row R}"""
    idx = {f: i for i, f in enumerate(cols)}; k = len(cols)
    M = [[(1 if f in R else 0) for f in cols] for R in rows]
    # rref mod l
    piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, len(M)) if M[i][c] % l), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = pow(M[r][c], -1, l); M[r] = [(x * inv) % l for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % l:
                fct = M[i][c]; M[i] = [(a - fct * b) % l for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(k) if c not in piv]; out = []
    for fc in free:
        y = [0] * k; y[fc] = 1
        for i, c in enumerate(piv): y[c] = (-M[i][fc]) % l
        out.append({cols[j]: y[j] for j in range(k) if y[j]})
    return out

def anatomy(n, B1, B2, C, e, G0, G1, r1=None, r2=None, primes=(2, 3, 5, 7)):
    """G0,G1: lists of common bases (bitmasks). Returns dict with components and common mod-l flows."""
    r1 = r1 or rank_fn(B1, n); r2 = r2 or rank_fn(B2, n)
    comps = {}
    for side, G in ((0, G0), (1, G1)):
        for j, (Bj, rj) in enumerate(((B1, r1), (B2, r2))):
            T = tight_sets(Bj, G, n, e, side, rj)
            comps[(side, j)] = components(T, n, e)
    rows = [set(c) for k in comps for c in comps[k]]
    cols = [f for f in range(n) if f != e]
    ker = {l: modl_kernel(rows, cols, l) for l in primes}
    return comps, ker
