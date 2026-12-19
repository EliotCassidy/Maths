"""Section 10. Simple graph J with a matching M on its edges.
Use edge names (smaller endpoint, larger endpoint). Vertex names are integers.
"""
from itertools import combinations, product
import networkx as nx


def edge(u, v):
    return min(u, v), max(u, v)


def host(J, M):
    """Build the perfect graph in the reduction. Ear labels follow the core."""
    E = sorted(edge(u, v) for u, v in J.edges)
    labels = {e: max(J)+1+i for i, e in enumerate(E)}
    H = nx.complete_graph(list(J))
    H.add_edges_from((labels[e], u) for e in E for u in e)
    H.add_edges_from((labels[e], labels[f]) for e, f in M)
    return H, labels


def compatible(E, M):
    return not any(e in E and f in E for e, f in M)


def detect(J, M):
    """Return a compatible claw or odd cycle, or None. Exponential in |M|."""
    for u in J:
        for triple in combinations(J[u], 3):
            E = {edge(u, v) for v in triple}
            if compatible(E, M):
                return 'claw', E
    for omit in product(*M):
        F = J.copy()
        F.remove_edges_from(omit)
        if not nx.is_bipartite(F):
            for cycle in nx.cycle_basis(F):
                if len(cycle) % 2:
                    return 'cycle', {edge(u, v) for u, v in
                                     zip(cycle, cycle[1:] + cycle[:1])}
    return None


def reduce_sat(clauses):
    """3-CNF on nonzero signed variable indices, with repetitions allowed.
    Return J, M, terminals and edges of the odd return path.
    All odd cycles have the same length.
    """
    assert clauses and all(len(c) == 3 and all(c) for c in clauses)
    J = nx.Graph()
    M = []

    def node():
        i = len(J)
        J.add_node(i)
        return i

    def path(u, v, length):
        seq = [u] + [node() for _ in range(length-1)] + [v]
        edges = [edge(i, j) for i, j in zip(seq, seq[1:])]
        J.add_edges_from(edges)
        return edges

    def fork(u, v, left, right):
        # Each arm has two length-two connectors outside its own network.
        first, last = [], []
        for build in (left, right):
            a, b = node(), node()
            first.append(path(u, a, 2)[0])
            last.append(path(b, v, 2)[-1])
            build(a, b)
        M.extend([tuple(first), tuple(last)])

    occurrences = {}
    for i, clause in enumerate(clauses):
        for j, lit in enumerate(clause):
            occurrences.setdefault(lit, []).append((i, j))
    markers = {}

    def rail(lit):
        def build(u, v):
            keys = occurrences.get(lit, [])
            cap = max(len(keys), len(occurrences.get(-lit, [])))
            edges = path(u, v, 2*cap+4)
            for k, key in enumerate(keys):
                markers[key] = edges[2*k+1]
        return build

    def literal(i, j):
        def build(u, v):
            M.append((markers[i, j], path(u, v, 8 if j == 0 else 4)[1]))
        return build

    start = end = node()
    for x in sorted({abs(k) for k in occurrences}):
        u, v = node(), node()
        path(end, u, 2)
        fork(u, v, rail(-x), rail(x))  # True then False, mark false literals
        end = v
    for i in range(len(clauses)):
        u, v = node(), node()
        path(end, u, 2)
        fork(u, v, literal(i, 0),
             lambda a, b: fork(a, b, literal(i, 1), literal(i, 2)))
        end = v
    finish = node()
    path(end, finish, 2)
    back = path(finish, start, 3)
    return J, M, (start, finish), back


def host_oracle(J, M):
    """Polynomial-time MWSS callback for verify_pair on host(J,M).
    No stable set listing. Requires J on vertices 0 through |J|-1.
    """
    assert set(J) == set(range(len(J)))
    _, labels = host(J, M)
    paired = {e for pair in M for e in pair}
    parts = list(M) + [(e,) for e in labels if e not in paired]

    def mwss(weights):
        best = mask = 0
        for u in [None, *J]:
            value, S = (0, 0) if u is None else (weights[u], 1 << u)
            for part in parts:
                gain, bit = max([(0, 0)] + [(weights[labels[e]], 1 << labels[e])
                                            for e in part if u not in e])
                value += gain
                S |= bit
            if value > best:
                best, mask = value, S
        return mask
    return mwss


def find_pair(J, M):
    """Return marked bitmask and clique bitmasks in the host, or None.
    J has vertex set range(len(J)). Exponential in the number of conflicts.
    """
    assert set(J) == set(range(len(J)))
    result = detect(J, M)
    if result is None:
        return None
    kind, edges = result
    _, labels = host(J, M)
    c = sum(1 << v for v in set().union(*edges))
    rows = [sum(1 << v for v in e) | (1 << labels[e]) for e in sorted(edges)]
    if kind == 'claw':
        rows.append((1 << len(J))-1)
    return c, rows


if __name__ == '__main__':
    from incidence import verify_pair
    for J, M in [(nx.cycle_graph(5), []),
                 (nx.cycle_graph(5), [((0, 1), (2, 3))]),
                 (nx.star_graph(3), [])]:
        H, _ = host(J, M)
        pair = find_pair(J, M)
        if pair:
            assert verify_pair(H, *pair, host_oracle(J, M))
        print('core edges', list(J.edges), 'conflicts', M, 'pair', pair)
