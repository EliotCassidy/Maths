"""Section 10: a K4-free 3-SAT reduction, plus a graph-only SAT detector.

The reduction accepts nonempty clauses of one to three signed nonzero literals.
The detector assumes a K4-free perfect graph. The detector never sees the
formula or the construction. All node labels can be arbitrary hashables.
"""
from itertools import combinations
import networkx as nx
from pysat.formula import IDPool
from pysat.solvers import Solver


def layout(clauses):
    assert clauses and all(1 <= len(d) <= 3 and all(d) for d in clauses)
    occ = {}
    for i, d in enumerate(clauses):
        for k, lit in enumerate(d):
            occ.setdefault(lit, []).append(('w', i, k))
    variables = sorted({abs(lit) for lit in occ})
    U = [('u', i) for i in range(len(clauses)+1)]
    V = [('v', j) for j in range(len(variables)+1)]
    rails, conflicts = {}, []
    for j, var in enumerate(variables):
        length = max(len(occ.get(lit, [])) for lit in (var, -var))
        for lit in (var, -var):
            # Literal lit is made true. Use one distinct left vertex per
            # false occurrence. The two paths have equal even length.
            path = [V[j]]
            for d in range(length):
                path.extend([('y', lit, d), ('z', lit, d)])
            path[-1] = V[j+1]
            conflicts.extend(zip(occ.get(-lit, []), path[1::2]))
            rails[lit] = path
    return U, V, rails, conflicts


def construct(clauses):
    U, V, rails, conflicts = layout(clauses)
    s, a, b, t = U[0], U[-1], V[0], V[-1]
    G = nx.Graph()
    G.add_edges_from([(s, t), (a, b), ('c', s), ('c', t), ('c', 'q'),
                      ('p', s), ('p', 'c'), ('r', a), ('r', b)])
    for path in rails.values():
        nx.add_path(G, path)
        G.add_edges_from(('q', x) for x in path[::2])
    for i, d in enumerate(clauses):
        for k in range(len(d)):
            nx.add_path(G, [U[i], ('w', i, k), U[i+1]])
    G.add_edges_from(conflicts)
    return G


def witness(clauses, assignment, choices):
    """Cycle order, selected cliques and four stable sets for a solution.
    assignment is the set of signed true literals, choices are occurrence indices.
    """
    assert all(d[k] in assignment for k, d in zip(choices, clauses, strict=True))
    U, V, rails, _ = layout(clauses)
    P = [U[0]]
    for i, k in enumerate(choices):
        P.extend([('w', i, k), U[i+1]])
    Q = [V[0]]
    for lit in sorted(assignment, key=abs):
        Q.extend(rails[lit][1:])
    cycle = ['c'] + P + Q
    rows = [{'c', P[0], 'p'}, {'c', Q[-1], 'q'}, {P[-1], Q[0], 'r'}]
    rows.extend({u, v} for chain in (P, Q) for u, v in zip(chain, chain[1:]))
    U, W, V, Y = (set(chain[j::2]) for chain in (P, Q) for j in (0, 1))
    stable = [W | Y | {'p', 'q', 'r'}, U | Y | {'q'},
              W | V | {'p'}, W | Y | {'c', 'r'}]
    return cycle, rows, stable


def parity_pair(G, *, full=False):
    """Return a parity witness or None by exact SAT on a K4-free perfect G.
    Return (cycle, row sets, stable sets) certifying the parity obstruction.
    The cycle need not be clean in G. The even list of transversals has
    symmetric difference equal to the cycle marks.
    full=True avoids the four-triangle shortcut. Exponential worst-case time.
    """
    cliques = list(nx.find_cliques(G))
    if any(len(K) > 3 for K in cliques):
        raise ValueError('K4-free graphs only')
    rows = [K for K in cliques if len(K) >= 2]
    triangles = sum(len(K) == 3 for K in rows)
    if not rows or (not full and triangles < 4):
        return None
    h = 4 if not full and triangles == 4 else 2*((len(G)+1)//2)
    pool = IDPool()
    with Solver(name='cadical195') as solver:
        add = solver.add_clause

        def xor(xs):
            # Tseitin encoding, with the result false for an empty list.
            acc = pool.id()
            add([-acc])
            for x in xs:
                z = pool.id()
                add([-acc, -x, -z])
                add([acc, x, -z])
                add([-acc, x, z])
                add([acc, -x, z])
                acc = z
            return acc

        chosen = [pool.id() for _ in rows]
        add([xor(chosen)])
        stable = [{v: pool.id() for v in G} for _ in range(h)]
        for S in stable:
            for u, v in G.edges:
                add([-S[u], -S[v]])
            for y, K in zip(chosen, rows):
                add([-y] + [S[v] for v in K])
        mark = {v: xor([S[v] for S in stable]) for v in G}
        for v in G:
            degree = xor([y for y, K in zip(chosen, rows) if v in K])
            add([-mark[v], -degree])
        for y, K in zip(chosen, rows):
            # A selected clique hits all h sets, so its trace is even.
            # Requiring a nonempty trace now forces exactly two marks.
            add([-y] + [mark[v] for v in K])
        if not solver.solve():
            return None
        model = set(solver.get_model())
        sets = [{v for v in G if S[v] in model} for S in stable]
        C = {v for v in G if mark[v] in model}
        R = [set(K) for y, K in zip(chosen, rows) if y in model]
    # The odd Eulerian multigraph contains an odd simple cycle. Choose
    # one row per edge and retain just its marks and incident rows.
    graph = nx.Graph()
    for K in R:
        u, v = K & C
        graph.add_edge(u, v, row=K)
    cycle = next(c for c in nx.cycle_basis(graph) if len(c)%2)
    selected = [graph[u][v]['row'] for u, v in zip(cycle, cycle[1:]+cycle[:1])]
    support = set().union(*selected)
    return cycle, selected, [S & support for S in sets]


if __name__ == '__main__':
    import argparse
    import json
    from conjK_lib import g6_decode, is_perfect, to_nx
    parser = argparse.ArgumentParser(description='Test K4-free perfect graphs (short graph6).')
    parser.add_argument('graphs', nargs='+')
    parser.add_argument('--full', action='store_true', help='disable the triangle shortcut')
    args = parser.parse_args()
    for graph in args.graphs:
        if graph[0] == '~':
            parser.error('expected short graph6')
        n, adj = g6_decode(graph)
        if not is_perfect(n, adj):
            parser.error('expected a perfect graph')
        G = to_nx(n, adj)
        cert = parity_pair(G, full=args.full)
        out = dict(graph6=graph, box_perfect=(cert is None))
        if cert:
            cycle, rows, sets = cert
            out.update(cycle=cycle, cliques=list(map(sorted, rows)),
                       stable_sets=list(map(sorted, sets)))
        print(json.dumps(out))
