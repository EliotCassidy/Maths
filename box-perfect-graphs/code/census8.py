"""All minimally non-box-perfect graphs on 8 vertices (connected).  By the n<=7 census
(census.py) the only minimal obstructions on <=7 vertices are the 3-sun and
co-3-sun+dominating vertex, so an 8-vertex perfect graph avoiding both as induced
subgraphs is minimally non-box-perfect iff it is non-box-perfect."""
import sys, subprocess, networkx as nx
from multiprocessing import Pool
from networkx.algorithms.isomorphism import GraphMatcher
from boxperfect import box_perfect
from mntu import is_perfect
from census import is_extension_graph
from in_R import in_R
SUN = nx.from_graph6_bytes(b"EyuG"); COSUN_DOM = nx.from_graph6_bytes(b"F@d^w")
def job(g6):
    G = nx.from_graph6_bytes(g6.encode()); n = 8
    E = {tuple(sorted(e)) for e in G.edges()}
    if not is_perfect(n, E): return None
    for F in (SUN, COSUN_DOM):
        if GraphMatcher(G, F).subgraph_is_isomorphic(): return None
    if box_perfect(n, E): return None
    ext, info = is_extension_graph(G)
    return (g6, G.number_of_edges(), nx.is_chordal(G), nx.is_chordal(G) and nx.is_chordal(nx.complement(G)), ext, info, in_R(G)[0])
if __name__ == "__main__":
    gs = subprocess.run(["nauty-geng", "-c", "-q", "8"], capture_output=True, text=True).stdout.split()
    with Pool(4) as p:
        for r in p.imap_unordered(job, gs, chunksize=32):
            if r: print("graph6=%s e=%d chordal=%s split=%s extension-graph=%s %s inR=%s" % r, flush=True)
    print("done:", len(gs), "connected 8-vertex graphs scanned", flush=True)
