"""Task 1a: structural properties of the special graphs (and, for comparison, of all 11 minimal
obstructions on <= 8 vertices).  All tests are brute force (n <= 8)."""
import itertools, sys, networkx as nx
from pysat.solvers import Minisat22
from special_lib import *
from boxperfect import box_perfect
from mntu import is_perfect

def has_hole(G, kmin=5):
    n = G.number_of_nodes()
    for k in range(kmin, n + 1):
        for S in itertools.combinations(G, k):
            H = G.subgraph(S)
            if all(d == 2 for _, d in H.degree()) and nx.is_connected(H):
                return True
    return False

def weakly_chordal(G):
    return not has_hole(G) and not has_hole(nx.complement(G))

def comparability(G):
    """transitive orientation via SAT: var(u,v)=True means u->v (u<v index order)."""
    Es = sorted(tuple(sorted(e)) for e in G.edges())
    if not Es: return True
    idx = {e: i + 1 for i, e in enumerate(Es)}
    def lit(u, v):   # literal "u -> v"
        return idx[(u, v)] if u < v else -idx[(v, u)]
    s = Minisat22()
    for b in G:
        for a, c in itertools.permutations(G[b], 2):
            # a->b and b->c  implies  a~c and a->c
            if G.has_edge(a, c):
                s.add_clause([-lit(a, b), -lit(b, c), lit(a, c)])
            else:
                s.add_clause([-lit(a, b), -lit(b, c)])
    r = s.solve(); s.delete(); return r

def induced_paths(G, u, v):
    """lengths (#edges) of all induced u-v paths"""
    out = set()
    def dfs(path, pset):
        x = path[-1]
        for y in G[x]:
            if y in pset: continue
            # y must not be adjacent to any earlier path vertex except x
            if any(G.has_edge(y, p) for p in path[:-1]): continue
            if y == v: out.add(len(path)); continue
            path.append(y); pset.add(y); dfs(path, pset); path.pop(); pset.discard(y)
    dfs([u], {u}); return out

def parity_info(G):
    even_pairs, odd_pairs, mixed = [], [], []
    for u, v in itertools.combinations(G, 2):
        if G.has_edge(u, v): continue
        L = induced_paths(G, u, v)
        if not L: continue
        if all(l % 2 == 0 for l in L): even_pairs.append((u, v))
        elif all(l % 2 == 1 for l in L): odd_pairs.append((u, v))
        else: mixed.append((u, v))
    # parity graph: for every pair (adjacent or not) all induced paths have the same parity
    parity = True
    for u, v in itertools.combinations(G, 2):
        L = induced_paths(G, u, v)
        if len({l % 2 for l in L}) > 1: parity = False; break
    return parity, even_pairs, odd_pairs

def clique_cutsets(G):
    out = []
    for c in nx.enumerate_all_cliques(G):
        H = G.copy(); H.remove_nodes_from(c)
        if H.number_of_nodes() and not nx.is_connected(H): out.append(tuple(sorted(c)))
    return out

def modules(G):
    n = G.number_of_nodes(); out = []
    for k in range(2, n):
        for M in itertools.combinations(G, k):
            Ms = set(M)
            if all(len(set(G[x]) & Ms) in (0, len(Ms)) for x in G if x not in Ms): out.append(M)
    return out

def star_cutsets(G):
    out = []
    for v in G:
        N = sorted(G[v])
        for k in range(0, len(N) + 1):
            for T in itertools.combinations(N, k):
                S = set(T) | {v}
                H = G.copy(); H.remove_nodes_from(S)
                if H.number_of_nodes() and not nx.is_connected(H): out.append((v, tuple(sorted(T))))
    # keep inclusion-minimal cutsets
    sets = sorted({frozenset((v,) + T) for v, T in out}, key=len)
    mins = [s for s in sets if not any(t < s for t in sets)]
    return [tuple(sorted(s)) for s in mins]

def two_joins(G):
    """Cornuejols-Cunningham 2-joins (V1,V2): |V1|,|V2|>=3, nonempty disjoint A1,B1 in V1, A2,B2 in V2,
    A1-A2 and B1-B2 complete, no other V1-V2 edges.  Returns list of (V1, A1, B1, V2, A2, B2)."""
    nodes = list(G); n = len(nodes); out = []
    for k in range(3, n - 2):
        for V1 in itertools.combinations(nodes, k):
            if nodes[0] not in V1: continue
            V1s = set(V1); V2s = set(nodes) - V1s
            cross = [(a, b) for a in V1s for b in V2s if G.has_edge(a, b)]
            if not cross: continue
            # vertices of V1 with V2-neighbours, grouped by their V2-neighbourhood
            nb1 = {a: frozenset(b for b in V2s if G.has_edge(a, b)) for a in V1s}
            groups1 = {}
            for a, s in nb1.items():
                if s: groups1.setdefault(s, set()).add(a)
            if len(groups1) != 2: continue
            (S1, A1), (S2, B1) = groups1.items()
            if S1 & S2: continue
            # A2 = S1, B2 = S2 must be complete to A1/B1 resp. and have no other cross neighbours
            ok = all(set(G[b]) & V1s == A1 for b in S1) and all(set(G[b]) & V1s == B1 for b in S2)
            if ok: out.append((tuple(sorted(V1)), tuple(sorted(A1)), tuple(sorted(B1)), tuple(sorted(V2s)), tuple(sorted(S1)), tuple(sorted(S2))))
    return out

def report(s):
    G = g6(s); n = G.number_of_nodes(); C = nx.complement(G)
    lines = []
    P = lambda *a: lines.append(" ".join(str(x) for x in a))
    P("### %s  (n=%d, e=%d)" % (s, n, G.number_of_edges()))
    P("edges:", sorted(edges(G)))
    P("degrees:", dict(G.degree()))
    P("maximal cliques:", sorted(tuple(sorted(c)) for c in nx.find_cliques(G)), " omega =", max(len(c) for c in nx.find_cliques(G)))
    P("complement: graph6", to_g6(C), "edges", sorted(edges(C)))
    P("perfect:", is_perfect(n, edges(G)))
    P("chordal:", nx.is_chordal(G), "| co-chordal:", nx.is_chordal(C), "| weakly chordal:", weakly_chordal(G))
    P("holes (len>=5) in G:", has_hole(G), "| in complement:", has_hole(C), "| induced C4 in G:", any(all(d == 2 for _, d in G.subgraph(S).degree()) and nx.is_connected(G.subgraph(S)) for S in itertools.combinations(G, 4)))
    P("comparability:", comparability(G), "| co-comparability:", comparability(C))
    par, ev, od = parity_info(G)
    P("parity graph:", par, "| even pairs:", ev, "| odd pairs:", od)
    par2, ev2, od2 = parity_info(C)
    P("complement: parity:", par2, "| even pairs of complement:", ev2)
    P("clique cutsets:", clique_cutsets(G) or "none")
    P("modules (homogeneous sets, 2<=|M|<n):", modules(G) or "none")
    P("minimal star cutsets:", star_cutsets(G) or "none")
    P("2-joins of G:", two_joins(G) or "none")
    P("2-joins of complement:", two_joins(C) or "none")
    P("universal vertex:", [v for v in G if G.degree(v) == n - 1] or "none", "| complete join (complement disconnected):", not nx.is_connected(C))
    P("simplicial vertices:", [v for v in G if all(G.has_edge(a, b) for a, b in itertools.combinations(G[v], 2))])
    P("complement box-perfect:", box_perfect(n, edges(C)), "(complement is perfect by Lovasz)")
    P("diameter:", nx.diameter(G), "| bipartite:", nx.is_bipartite(G), "| planar:", nx.check_planarity(G)[0])
    return "\n".join(lines)

if __name__ == "__main__":
    names = sys.argv[1:] or SPECIAL
    for s in names:
        print(report(s)); print()
