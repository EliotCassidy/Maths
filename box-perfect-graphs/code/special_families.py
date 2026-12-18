"""Labelled models of the special graphs and their realisation spaces.

ZIGZAG face (type tau1, from the 3-sun by splits).  For k >= 1:
  vertices a1..ak, b1..bk, w, c, p, q
  forced edges: path a1-b1-a2-b2-...-ak-bk; w ~ every a_i, b_i; c ~ a1, bk; p ~ a1, c; q ~ bk, c
  tight cliques (2k+1 + 2 = 2k+3 rows... see below):  {a_i,b_i,w} (i=1..k), {b_i,a_{i+1},w} (i=1..k-1),
     {a1,c,p}, {bk,c,q}      -> 2k+1 rows, rank 2k+1, n = 2k+4, face dimension 3
  face stable sets: {a_1..a_k, q}, {b_1..b_k, p}, {c, w}, {w, p, q}
  face-defining matrix = [C_{2k+1} (cycle c-a1-b1-...-bk-c) | e_p | e_q | w-column of weight 2k-1].
Z_k := forced edges + c ~ a_2..a_k  (Z_1 = 3-sun, Z_2 = GCpe^g),  Z'_k := Z_k + c ~ b_1..b_{k-1} (Z'_2 = GCpe^w),
Z''_k := Z_k + q ~ b_1..b_{k-1}  (Z''_2 = GCZNNo).

NET-SPLIT face (type tau2, from co-3-sun + dominating vertex by splitting the dominating vertex):
  net = triangle x,y,z with pendants px~x, py~y, pz~z; d_1..d_m pairwise non-adjacent, each complete to {x,y,z}.
"""
import itertools, networkx as nx
from special_lib import *


def zig_forced(k):
    G = nx.Graph()
    P = []
    for i in range(1, k + 1):
        P += ["a%d" % i, "b%d" % i]
    G.add_nodes_from(P + ["w", "c", "p", "q"])
    G.add_edges_from(zip(P, P[1:]))
    G.add_edges_from(("w", u) for u in P)
    G.add_edges_from([("c", "a1"), ("c", "b%d" % k), ("p", "a1"), ("p", "c"), ("q", "b%d" % k), ("q", "c")])
    tight = [{"a%d" % i, "b%d" % i, "w"} for i in range(1, k + 1)] + [{"b%d" % i, "a%d" % (i + 1), "w"} for i in range(1, k)] \
        + [{"a1", "c", "p"}, {"b%d" % k, "c", "q"}]
    stab = [{"a%d" % i for i in range(1, k + 1)} | {"q"}, {"b%d" % i for i in range(1, k + 1)} | {"p"}, {"c", "w"}, {"w", "p", "q"}]
    return G, tight, stab


def Z(k, variant=""):
    G, _, _ = zig_forced(k)
    G.add_edges_from(("c", "a%d" % i) for i in range(2, k + 1))
    if "'" in variant:
        G.add_edges_from(("c", "b%d" % i) for i in range(1, k))
    if '"' in variant:
        G.add_edges_from(("q", "b%d" % i) for i in range(1, k))
    return G


def net_split(m, dnbrs):
    """dnbrs[i] = set of pendants (subset of {'px','py','pz'}) adjacent to d_i"""
    G = nx.Graph()
    G.add_edges_from([("x", "y"), ("y", "z"), ("x", "z"), ("px", "x"), ("py", "y"), ("pz", "z")])
    for i in range(m):
        d = "d%d" % (i + 1)
        G.add_edges_from((d, t) for t in ("x", "y", "z"))
        G.add_edges_from((d, p) for p in dnbrs[i])
    return G


def realisation_space(G0, tight, stab):
    """all graphs on V(G0) in which every set of `tight` is a clique and every set of `stab` is stable.
    Each such graph has the same face (rows `tight`, vertices `stab`) in STAB; returns (forced edges, free pairs)."""
    V = list(G0)
    forced = set()
    for K in tight:
        forced |= {frozenset(e) for e in itertools.combinations(K, 2)}
    forbidden = set()
    for S in stab:
        forbidden |= {frozenset(e) for e in itertools.combinations(S, 2)}
    assert not forced & forbidden
    free = [frozenset(e) for e in itertools.combinations(V, 2) if frozenset(e) not in forced | forbidden]
    return forced, free


def check_face(G, tight, stab):
    """verify directly: rows = cliques, full row rank, stable sets affinely independent, |stab| = n-rank+1,
    and report the set of |maximal minors| of the clique matrix."""
    V = list(G); idx = {v: i for i, v in enumerate(V)}; n = len(V)
    assert all(G.has_edge(a, b) for K in tight for a, b in itertools.combinations(K, 2))
    assert all(not G.has_edge(a, b) for S in stab for a, b in itertools.combinations(S, 2))
    M = np.array([[1 if v in K else 0 for v in V] for K in tight])
    P = np.array([[1 if v in S else 0 for v in V] for S in stab])
    assert (P @ M.T == 1).all()
    r = np.linalg.matrix_rank(M)
    ar = np.linalg.matrix_rank(P[1:] - P[0]); assert ar == len(stab) - 1 == n - r
    return sorted(maxminor_values(M[row_basis(M)]))
