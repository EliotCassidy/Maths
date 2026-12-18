"""Conjecture K tools (prefix conjK_).  Builds on k4f_lib / k4f_clean."""
import random
from k4f_lib import *
from k4f_clean import odd_clique_cycles, is_clean


def has_odd_hole(n, adj):
    """induced odd cycle of length >= 5"""
    for s in range(n):
        # paths starting at s with all other vertices > s
        def dfs(path, last, forb_mask, length):
            # forb_mask: vertices adjacent to internal path vertices (can't be used)
            nb = adj[last] & ~forb_mask
            while nb:
                b = nb & -nb; w = b.bit_length() - 1; nb ^= b
                if w <= s: continue
                if adj[w] >> s & 1:
                    L = len(path) + 1
                    if L >= 5 and L % 2 == 1:
                        return True
                    continue
                # w not adjacent to s; extend
                newforb = forb_mask | adj[last] | (1 << last)
                if dfs(path + [w], w, newforb, length + 1): return True
            return False
        # first step: neighbours u > s
        nb = adj[s]
        while nb:
            b = nb & -nb; u = b.bit_length() - 1; nb ^= b
            if u <= s: continue
            if dfs([s, u], u, (1 << s), 1): return True
    return False


def complement(n, adj):
    full = (1 << n) - 1
    return [(full ^ adj[v]) & ~(1 << v) for v in range(n)]


def is_perfect(n, adj):
    return not has_odd_hole(n, adj) and not has_odd_hole(n, complement(n, adj))


def is_k4free(n, adj):
    for a in range(n):
        for b in range(a + 1, n):
            if not adj[a] >> b & 1: continue
            c = adj[a] & adj[b]
            while c:
                x = c & -c; c ^= x
                if adj[x.bit_length() - 1] & c: return False
    return True


def face_tight(S, Q, face_mask):
    face = [S[i] for i in range(len(S)) if face_mask >> i & 1]
    return [j for j, q in enumerate(Q) if all(popcount(s & q) == 1 for s in face)], face


def odd_cycles_in(n, Qsub):
    """odd cycles of the partial hypergraph Qsub (list of bitmasks) -> list of (X, idx tuple)"""
    rows = [frozenset(v for v in range(n) if q >> v & 1) for q in Qsub]
    m = len(rows); out = set()
    def dfs(cols, rws, colset):
        last = cols[-1]
        for i in range(m):
            if i in rws or last not in rows[i]: continue
            R = rows[i]; inter = R & colset
            if len(cols) >= 3 and len(cols) % 2 == 1 and inter == {last, cols[0]}:
                out.add((frozenset(cols), frozenset(rws + [i])))
            if inter != {last}: continue
            for c in R - colset:
                if c < cols[0]: continue
                if any(c in rows[j] for j in rws): continue
                dfs(cols + [c], rws + [i], colset | {c})
    for c0 in range(n): dfs([c0], [], frozenset([c0]))
    return [(tuple(sorted(X)), tuple(sorted(C))) for X, C in out]


def maximal_bad_faces(n, adj, S=None, Q=None):
    if S is None: S = stable_masks(n, adj)
    if Q is None: Q = maximal_cliques(n, adj)
    bad = bad_clique_faces(n, adj, first_only=False, S=S, Q=Q)
    masks = [b[0] for b in bad]
    out = []
    for cl, T in bad:
        if not any(m != cl and (m & cl) == cl for m in masks): out.append((cl, T))
    return out, bad


def random_k4f_perfect_ext(n, adj, extra, tries=200, rng=random):
    """add `extra` vertices with random neighbourhoods keeping K4-free and perfect"""
    for _ in range(tries):
        N, A = n, list(adj)
        ok = True
        for _e in range(extra):
            for _t in range(50):
                k = rng.randint(1, min(4, N))
                nb = rng.sample(range(N), k)
                A2 = A + [0]
                for u in nb: A2[u] |= 1 << N; A2[N] |= 1 << u
                if is_k4free(N + 1, A2) and is_perfect(N + 1, A2):
                    A, N = A2, N + 1; break
            else:
                ok = False; break
        if ok: return N, A
    return None
