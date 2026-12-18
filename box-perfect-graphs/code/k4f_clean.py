"""Clean odd clique cycles.

An odd clique cycle of G is (x_1,K_1,...,x_k,K_k), k odd >= 3, distinct vertices x_i, distinct maximal cliques
K_i, with K_i ∩ X = {x_i, x_{i+1}} (X = {x_1..x_k}, indices mod k).  It is CLEAN if the face
F_C = STAB(G) ∩ {x(K_i) = 1 for all i} is non-empty, every x_i lies in some vertex (stable set) of F_C, and no
maximal clique other than K_1..K_k is tight on all of F_C.
Odd Cycle Face Lemma (k4free_REPORT.md): a perfect graph with a clean odd clique cycle is not box-perfect.
"""
import sys
from k4f_lib import *


def odd_clique_cycles(n, adj, Q=None):
    """yield (X tuple, clique-index tuple) for all odd clique cycles (each cyclic sequence possibly several times)."""
    if Q is None: Q = maximal_cliques(n, adj)
    rows = [frozenset(v for v in range(n) if q >> v & 1) for q in Q]
    m = len(rows)
    out = set()
    def dfs(cols, rws, colset):
        last = cols[-1]
        for i in range(m):
            if i in rws or last not in rows[i]: continue
            R = rows[i]; inter = R & colset
            if len(cols) >= 3 and len(cols) % 2 == 1 and inter == {last, cols[0]}:
                # check cols[0] lies in no row other than first and this one
                key = (frozenset(cols), frozenset(rws + [i]))
                out.add(key)
            if inter != {last}: continue
            for c in R - colset:
                if c < cols[0]: continue          # x_1 = minimum vertex of X
                if any(c in rows[j] for j in rws): continue
                dfs(cols + [c], rws + [i], colset | {c})
    for c0 in range(n):
        dfs([c0], [], frozenset([c0]))
    return [(tuple(sorted(X)), tuple(sorted(C))) for X, C in out]


def is_clean(n, adj, X, C, S, Q):
    full_tight = None
    face = [s for s in S if all(popcount(s & Q[c]) == 1 for c in C)]
    if not face: return False
    U = 0
    for s in face: U |= s
    if any(not (U >> x & 1) for x in X): return False
    for j, q in enumerate(Q):
        if j in C: continue
        if all(popcount(s & q) == 1 for s in face): return False
    return True


def clean_cycles(n, adj, first_only=True):
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    res = []
    seenC = {}
    for X, C in odd_clique_cycles(n, adj, Q):
        if C not in seenC: seenC[C] = None
        if is_clean(n, adj, X, C, S, Q):
            res.append((X, [[v for v in range(n) if Q[c] >> v & 1] for c in C]))
            if first_only: return res
    return res


if __name__ == "__main__":
    for line in open(sys.argv[1]):
        if not line.strip(): continue
        s = line.split()[0]; n, adj = g6_decode(s)
        r = clean_cycles(n, adj)
        print(s, "CLEAN" if r else "none", r[:1])
