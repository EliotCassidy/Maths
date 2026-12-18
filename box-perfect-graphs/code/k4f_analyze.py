"""Structural analysis of minimal obstructions: holes, classes, bad faces (dimension, simplex?, minors)."""
import sys, itertools
import numpy as np, networkx as nx
from k4f_lib import *


def holes(n, adj):
    """lengths of induced cycles of length >= 4 (brute force over vertex subsets; fine for n <= 12)"""
    G = to_nx(n, adj); out = set()
    for k in range(4, n + 1):
        for S in itertools.combinations(range(n), k):
            H = G.subgraph(S)
            if H.number_of_edges() == k and all(d == 2 for _, d in H.degree()) and nx.is_connected(H):
                out.add(k)
    return sorted(out)


def complement_holes(n, adj):
    full = (1 << n) - 1
    cadj = [(full ^ adj[v]) & ~(1 << v) for v in range(n)]
    return holes(n, cadj)


def face_info(n, adj, cl, T, S, Q):
    verts = [S[i] for i in range(len(S)) if cl >> i & 1]
    P = np.array([[(s >> v) & 1 for v in range(n)] for s in verts])
    dim = np.linalg.matrix_rank(P[1:] - P[0]) if len(P) > 1 else 0
    M = np.array([[(Q[c] >> v) & 1 for v in range(n)] for c in T])
    B = row_basis(M)
    mins = maximal_minors(B)
    return dict(nverts=len(verts), dim=int(dim), simplex=(len(verts) == dim + 1), rank=B.shape[0],
                minors=sorted(mins), cliques=[[v for v in range(n) if Q[c] >> v & 1] for c in T],
                stable=[[v for v in range(n) if s >> v & 1] for s in verts])


def analyze(s, verbose=True):
    n, adj = g6_decode(s)
    G = to_nx(n, adj)
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    bad = bad_clique_faces(n, adj, first_only=False, S=S, Q=Q)
    info = dict(g6=s, n=n, m=G.number_of_edges(), chordal=nx.is_chordal(G), holes=holes(n, adj),
                coholes=complement_holes(n, adj), simplicial=[v for v in G if all(G.has_edge(a, b) for a, b in itertools.combinations(G[v], 2))],
                nbad=len(bad))
    info["faces"] = [face_info(n, adj, cl, T, S, Q) for cl, T in bad]
    if verbose:
        print("== %s n=%d m=%d chordal=%s holes=%s co-holes=%s simplicial=%s #badfaces=%d" % (
            s, n, info["m"], info["chordal"], info["holes"], info["coholes"], info["simplicial"], len(bad)))
        print("   edges:", sorted(G.edges()))
        for f in info["faces"]:
            print("   face: nverts=%d dim=%d simplex=%s rank=%d minors=%s" % (f["nverts"], f["dim"], f["simplex"], f["rank"], f["minors"]))
            print("     cliques:", f["cliques"]); print("     stable:", f["stable"])
    return info


if __name__ == "__main__":
    for line in open(sys.argv[1]):
        if line.strip(): analyze(line.split()[0])
