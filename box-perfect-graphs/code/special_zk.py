"""Zigzag family Z_k, Z'_k, Z''_k: perfection, non-box-perfection (proved via the face), minimality (computed)."""
import sys, time, networkx as nx
from multiprocessing import Pool
from special_lib import *
from special_families import *
from boxperfect import box_perfect
from mntu import is_perfect
def bp_del(args):
    G, v = args
    H = nx.convert_node_labels_to_integers(G.subgraph([u for u in G if u != v]))
    t = time.time(); r = box_perfect(H.number_of_nodes(), edges(H)); return v, r, time.time() - t
if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1:]] or [3]
    for k in ks:
        for var in ("", "'", '"', "'\""):
            G = Z(k, var); Gi = nx.convert_node_labels_to_integers(G, label_attribute="lab"); n = Gi.number_of_nodes()
            perf = is_perfect(n, edges(Gi))
            _, tight, stab = zig_forced(k)
            mm = check_face(G, tight, stab)
            print("Z%s_%d: n=%d e=%d graph6=%s perfect=%s face |max minors|=%s" % (var, k, n, Gi.number_of_edges(), to_g6(Gi), perf, mm), flush=True)
            if not perf: continue
            t = time.time()
            with Pool(2) as p:
                res = p.map(bp_del, [(G, v) for v in G])
            bad = [v for v, r, _ in res if not r]
            print("    deletions non-box-perfect: %s  -> %s  [%.0fs]" % (bad, "MINIMAL" if not bad else "not minimal", time.time() - t), flush=True)
