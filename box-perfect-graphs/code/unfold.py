"""Compare the 8-vertex minimal non-box-perfect graphs with (i) extension graphs (general
face test) and (ii) unfoldings of the 3-sun (CGR Lemma 6.4: delete v, add x~X, y~Y, z~{x,y},
with X ∪ Y = N(v) and no edge between X∖Y and Y∖X)."""
import itertools, networkx as nx
from ext_face import has_extension_face
def unfoldings(G):
    out = []
    for v in G:
        N = set(G[v])
        for X in map(set, (s for k in range(len(N) + 1) for s in itertools.combinations(sorted(N), k))):
            for Y in map(set, (s for k in range(len(N) + 1) for s in itertools.combinations(sorted(N), k))):
                if X | Y != N or not X or not Y: continue
                if any(G.has_edge(a, b) for a in X - Y for b in Y - X): continue
                H = G.copy(); H.remove_node(v)
                H.add_edges_from(("x", a) for a in X); H.add_edges_from(("y", b) for b in Y); H.add_edges_from([("z", "x"), ("z", "y")])
                out.append(H)
    return out
sun = nx.from_graph6_bytes(b"EyuG")
U = unfoldings(sun)
hits = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
for g6 in hits:
    G = nx.from_graph6_bytes(g6.encode())
    ext = has_extension_face(G)[0]
    unf = any(nx.is_isomorphic(G, H) for H in U)
    print("%-8s e=%2d  extension-face=%-5s  unfolding of 3-sun=%s" % (g6, G.number_of_edges(), ext, unf), flush=True)
