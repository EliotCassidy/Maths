"""Census of minimally non-box-perfect graphs on n <= 7 vertices (networkx graph atlas),
and test whether each is an 'extension graph': V = C ∪ T, T a stable set of simplicial
vertices, and there is a square mnTU 0/1 matrix A on C whose rows are N(t) (t in T) plus
|C|-|T| further cliques of G[C], such that [A | I_T] describes a face of STAB(G)."""
import itertools, sys, networkx as nx, numpy as np
from boxperfect import box_perfect
from mntu import is_perfect, is_minimally_nonTU, verify_face

def E_of(G):
    G = nx.convert_node_labels_to_integers(G); return G.number_of_nodes(), {tuple(sorted(e)) for e in G.edges()}, G

def is_extension_graph(G):
    n = G.number_of_nodes(); nodes = list(G)
    simp = [v for v in nodes if all(G.has_edge(a, b) for a, b in itertools.combinations(G[v], 2))]
    cliques_all = list(nx.enumerate_all_cliques(G))
    for k in range(1, len(simp) + 1):
        for T in itertools.combinations(simp, k):
            if any(G.has_edge(a, b) for a, b in itertools.combinations(T, 2)): continue
            C = [v for v in nodes if v not in T]; idx = {v: i for i, v in enumerate(C)}
            if any(not set(G[t]) <= set(C) for t in T): continue
            trow = [frozenset(G[t]) for t in T]
            if any(len(r) < 2 for r in trow): continue
            Cl = [frozenset(c) for c in cliques_all if set(c) <= set(C) and len(c) >= 2]
            Cl = [c for c in set(Cl) if c not in trow]
            need = len(C) - len(T)
            if need < 0: continue
            for extra in itertools.combinations(Cl, need):
                rows = trow + list(extra)
                A = [[1 if v in r else 0 for v in C] for r in rows]
                if abs(round(np.linalg.det(np.array(A)))) != 2: continue
                if not is_minimally_nonTU(A): continue
                # M = [A | I_T] on vertex order C + T ; G restricted accordingly
                order = C + list(T); pos = {v: i for i, v in enumerate(order)}
                M = np.zeros((len(rows), n), dtype=int)
                for i, r in enumerate(rows):
                    for v in r: M[i, pos[v]] = 1
                for i, t in enumerate(T): M[i, pos[t]] = 1
                EG = {tuple(sorted((pos[a], pos[b]))) for a, b in G.edges()}
                ok, _ = verify_face(M, n, EG)
                if ok: return True, (len(C), len(T))
    return False, None

if __name__ == "__main__":
    res = []; bp_cache = {}
    atlas = nx.graph_atlas_g()
    for G in atlas:
        n = G.number_of_nodes()
        if n < 5 or not nx.is_connected(G): continue
        n, E, Gi = E_of(G)
        if not is_perfect(n, E): continue
        if box_perfect(n, E): continue
        minimal = all(box_perfect(*E_of(Gi.subgraph([u for u in Gi if u != v]))[:2]) for v in Gi)
        if not minimal: continue
        ext, info = is_extension_graph(Gi)
        g6 = nx.to_graph6_bytes(Gi, header=False).decode().strip()
        print("n=%d e=%d graph6=%s chordal=%s split=%s extension-graph=%s %s" % (n, Gi.number_of_edges(), g6, nx.is_chordal(Gi),
              nx.is_chordal(Gi) and nx.is_chordal(nx.complement(Gi)), ext, info), flush=True)
