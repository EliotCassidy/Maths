"""Minimal chordal graphs whose maximal-clique matrix is not TU (every vertex-deletion TU)."""
import sys, subprocess, itertools, networkx as nx, numpy as np
from multiprocessing import Pool
from chordal_test import tu
def cm(G):
    G = nx.convert_node_labels_to_integers(G); n = G.number_of_nodes()
    return [[1 if v in c else 0 for v in range(n)] for c in nx.find_cliques(G)]
def job(g6):
    G = nx.from_graph6_bytes(g6.encode())
    if not nx.is_chordal(G) or tu(cm(G)): return None
    if all(tu(cm(G.subgraph([u for u in G if u != v]))) for v in G): return g6
    return None
if __name__ == "__main__":
    n = int(sys.argv[1])
    gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
    with Pool(2) as p: res = [r for r in p.imap_unordered(job, gs, chunksize=256) if r]
    print("n=%d minimal non-TU chordal graphs: %d" % (n, len(res)))
    for g in res:
        G = nx.from_graph6_bytes(g.encode()); simp = [v for v in G if all(G.has_edge(a,b) for a,b in itertools.combinations(G[v],2))]
        print("  ", g, "edges", G.number_of_edges(), "#maxcliques", len(list(nx.find_cliques(G))), "#simplicial", len(simp),
              "split", nx.is_chordal(nx.complement(G)), "degseq", sorted(d for _, d in G.degree()))
