"""Graph operations used to explain the special graphs."""
import itertools, networkx as nx
from special_lib import *


def subsets(S, nonempty=False):
    S = sorted(S)
    for k in range(1 if nonempty else 0, len(S) + 1):
        for c in itertools.combinations(S, k):
            yield set(c)


def split(G, v, X, Y):
    """'split' v: delete v, add non-adjacent x ~ X, y ~ Y (X, Y subsets of N(v)).  (Unfolding without z.)"""
    H = G.copy(); H.remove_node(v)
    x, y = ("x", v), ("y", v)
    H.add_node(x); H.add_node(y)
    H.add_edges_from((x, a) for a in X); H.add_edges_from((y, b) for b in Y)
    return nx.convert_node_labels_to_integers(H)


def all_splits(G, require_cover=False, require_nocross=False, proper=True):
    """yield (v, X, Y, H) over v and unordered pairs {X, Y} of subsets of N(v).
    proper: X, Y both != N(v) (otherwise H contains G)."""
    for v in G:
        N = set(G[v])
        subs = list(subsets(N))
        for i, X in enumerate(subs):
            for Y in subs[i:]:
                if proper and (X == N or Y == N):
                    continue
                if require_cover and X | Y != N:
                    continue
                if require_nocross and any(G.has_edge(a, b) for a in X - Y for b in Y - X):
                    continue
                yield v, X, Y, split(G, v, X, Y)


def unfold(G, v, X, Y):
    H = G.copy(); H.remove_node(v)
    x, y, z = ("x", v), ("y", v), ("z", v)
    H.add_edges_from((x, a) for a in X); H.add_edges_from((y, b) for b in Y)
    H.add_edges_from([(z, x), (z, y)])
    return nx.convert_node_labels_to_integers(H)


def all_unfoldings(G, strict=True):
    for v in G:
        N = set(G[v])
        subs = list(subsets(N, nonempty=True))
        for i, X in enumerate(subs):
            for Y in subs[i:]:
                if strict and (X | Y != N or any(G.has_edge(a, b) for a in X - Y for b in Y - X)):
                    continue
                yield v, X, Y, unfold(G, v, X, Y)


def plus(G):
    H = nx.convert_node_labels_to_integers(G); n = H.number_of_nodes()
    H.add_edges_from((n, v) for v in range(n)); return H
