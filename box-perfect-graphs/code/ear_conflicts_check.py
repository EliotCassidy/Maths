"""[COMPUTED] Independent tests of the Section 10 characterization and reduction."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from random import Random

from ear_conflicts import nx, edge, host, detect, reduce_sat, compatible, host_oracle, find_pair
from conjK_lib import is_perfect, from_edges
from I_K_exact import inspect, det
from intrinsic import Tests
from incidence import verify_pair


def matchings(E):
    if not E:
        yield []
        return
    a, *rest = E
    yield from matchings(rest)
    for i, b in enumerate(rest):
        for M in matchings(rest[:i]+rest[i+1:]):
            yield [(a, b)] + M


@lru_cache(maxsize=50000)
def fails(rows):
    return inspect(rows)[1]


def exact_faces(t, stats):
    """Every nonempty face. Project away forced zeros before comparing minors."""
    allsets = (1 << len(t.S))-1
    zero = [allsets ^ x for x in t.at]
    faces = {allsets}
    for cut in t.hit+zero:
        faces |= {f & cut for f in faces if f & cut}
    stats['faces'] += len(faces)
    bad = False
    for f in faces:
        if f.bit_count() < 4:  # affine dimension at most two
            continue
        U = sum(1 << i for i, a in enumerate(t.at) if a & f)
        tight = tuple(sorted({q & U for q, h in zip(t.Q, t.hit) if f & h == f}))
        if len(tight) >= 3 and fails(tight):
            bad = True
            stats['bad faces'] += 1
    return bad


def check(J, M, stats, faces):
    H, labels = host(J, M)
    n, a = from_edges(len(H), H.edges)
    assert is_perfect(n, a)
    result = detect(J, M)
    pair = find_pair(J, M)
    assert bool(result) == bool(pair)
    mwss = host_oracle(J, M)
    if pair:
        assert verify_pair(H, *pair, mwss)
    stats['hosts'] += 1
    t = Tests(n, a)
    rng = Random(n*10000+stats['hosts'])
    for _ in range(10):
        w = [rng.randint(-10, 10) for _ in H]
        value = lambda S: sum(x for i, x in enumerate(w) if S >> i & 1)
        answer = mwss(w)
        assert answer in t.S and value(answer) == max(map(value, t.S))
    has = next(t.patterns(), None) is not None
    assert has == bool(result), (J.edges, M, has, result)
    if faces:
        assert has == exact_faces(t, stats), (J.edges, M)
    if result:
        kind, edges = result
        stats[kind] += 1
        assert compatible(edges, M)
        c = sum(1 << u for u in set().union(*edges))
        R = [(1 << labels[e]) + sum(1 << u for u in e) for e in edges]
        if kind == 'claw':
            R.append((1 << len(J))-1)
        assert t.evaluate(c, [t.Q.index(r) for r in R]) is not None


def sat(clauses):
    n = max(abs(x) for c in clauses for x in c)
    return any(all(any(A[abs(x)-1] == (x > 0) for x in c) for c in clauses)
               for A in product([False, True], repeat=n))


def reduction(clauses, stats):
    J, M, (s, t), back = reduce_sat(clauses)
    paired = [e for p in M for e in p]
    assert len(set(paired)) == len(paired) and all(J.has_edge(*e) for e in paired)
    assert max(dict(J.degree()).values()) <= 3
    for u in J:
        if J.degree(u) == 3:
            assert any(u in a and u in b for a, b in M)
    assert not any(nx.triangles(J).values())
    J.remove_edges_from(back)
    assert nx.is_bipartite(J)
    possible = False
    distance = nx.shortest_path_length(J, s, t)
    for path in nx.all_simple_paths(J, s, t):
        assert len(path) % 2 == 1 and len(path) == distance+1
        stats['paths'] += 1
        E = {edge(u, v) for u, v in zip(path, path[1:])}
        possible |= compatible(E, M)
    assert possible == sat(clauses), clauses
    stats['sat' if possible else 'unsat'] += 1


def run():
    assert __debug__
    stats = Counter()
    for J in nx.graph_atlas_g():
        if 1 <= len(J) <= 5 and J.number_of_edges() <= 5:
            E = [edge(u, v) for u, v in J.edges]
            for M in matchings(E):
                check(J, M, stats, True)
    print('small graphs', stats, flush=True)
    stats = Counter()
    rng = Random(10021)
    for _ in range(150):
        n = rng.randint(4, 7)
        J = nx.empty_graph(n)
        E = rng.sample(list(combinations(range(n), 2)), rng.randint(3, min(6, 12-n)))
        J.add_edges_from(E)
        k = rng.randint(0, len(E)//2)
        M = [(E[2*j], E[2*j+1]) for j in range(k)]
        check(J, M, stats, False)
    print('random', stats, flush=True)
    stats = Counter()
    clauses = list(combinations_with_replacement([-2, -1, 1, 2], 3))
    for k in range(1, 4):
        for formula in combinations_with_replacement(clauses, k):
            reduction(formula, stats)
    print('formula multisets', stats, flush=True)
    stats = Counter()
    for _ in range(100):
        formula = [tuple(rng.choices([-3, -2, -1, 1, 2, 3], k=3))
                   for _ in range(rng.randint(1, 5))]
        reduction(formula, stats)
    print('random formulas', stats, flush=True)
    print('inspect cache', fails.cache_info(), det.cache_info())


if __name__ == '__main__':
    run()
