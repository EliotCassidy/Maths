"""[COMPUTED] Checks for the four-triangle reduction. Python 3.10+."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import Random

import networkx as nx

from conjK_lib import g6_decode, to_nx
from k4_hard import construct, witness, layout, parity_pair


def verify(G, cert, clean=False):
    cycle, rows, sets = cert
    X = set(cycle)
    assert len(X) == len(cycle) == len(rows) and len(X)%2
    edges = {frozenset([x, y]) for x, y in zip(cycle, cycle[1:] + cycle[:1])}
    assert {frozenset(R & X) for R in rows} == edges
    maximal = {frozenset(K) for K in nx.find_cliques(G)}
    assert all(R in maximal for R in rows)
    parity = set()
    for S in sets:
        assert not any(u in S and v in S for u, v in G.edges)
        assert all(len(R & S) == 1 for R in rows)
        parity ^= S
    assert parity == X
    if clean:
        assert set(map(frozenset, rows)) == {K for K in maximal if all(K & S for S in sets)}
        assert set().union(*sets) == X | {'p', 'q', 'r'}


def solutions(clauses):
    variables = sorted({abs(lit) for d in clauses for lit in d})
    for signs in product([-1, 1], repeat=len(variables)):
        assignment = {s*x for s, x in zip(signs, variables)}
        options = [[k for k, lit in enumerate(d) if lit in assignment] for d in clauses]
        for choice in product(*options):
            yield assignment, choice


def direct_paths(G, s, t):
    """Exhaust simple paths with a stable transversal missing c,s,t.
    Prune unstable prefixes. Assume no path order or assignment structure.
    """
    base = G.subgraph(set(G)-{'p','q','r','c'}).copy()
    base.remove_edge(s, t)
    out = set()
    prefixes = 0

    def visit(path, u, S):
        nonlocal prefixes
        prefixes += 1
        if u == t:
            if u not in S:
                out.add(frozenset(path))
            return
        for v in base[u]:
            if v in path:
                continue
            hits = int(u in S) + int('r' in S and u in G['r'] and v in G['r'])
            if hits > 1 or (not hits and any(z in S for z in G[v])):
                continue
            visit(path | {v}, v, S if hits else S | {v})

    for S in ({'p','q'}, {'p','q','r'}):
        visit({s}, s, S)
    return prefixes, out


def check(clauses, stats, *, paths=True, sat=False, full=False):
    G = construct(clauses)
    U, V, rails, conflicts = layout(clauses)
    s, a, b, t = U[0], U[-1], V[0], V[-1]
    cliques = list(nx.find_cliques(G))
    assert max(map(len, cliques)) == 3
    assert {frozenset(K) for K in cliques if len(K) == 3} == {
        frozenset(K) for K in [('c',s,t), ('c',s,'p'), ('c',t,'q'), (a,b,'r')]}
    assert nx.is_bipartite(G.subgraph(set(G)-{'p','r','c'}))
    assert len(set().union(*conflicts)) == 2*len(conflicts)
    assert set(G['q']) == {'c'} | {x for rail in rails.values() for x in rail[::2]}
    expected = set()
    for A, choices in solutions(clauses):
        cert = witness(clauses, A, choices)
        verify(G, cert, clean=True)
        support = frozenset(cert[0][1:])
        assert support not in expected
        expected.add(support)
        if not paths:
            break
    if paths:
        count, actual = direct_paths(G, s, t)
        assert actual == expected, (clauses, actual ^ expected)
        stats['prefixes'] += count
        stats['valid supports'] += len(actual)
    if sat:
        cert = parity_pair(G, full=full)
        assert bool(cert) == bool(expected), clauses
        if cert:
            verify(G, cert, clean=not full)
            if paths:
                assert frozenset(set(cert[0])-{'c'}) in expected
        stats['full SAT' if full else 'four sets'] += 1
    stats['sat' if expected else 'unsat'] += 1
    stats['max order'] = max(stats['max order'], len(G))


def census():
    data = Path(__file__).resolve().parents[1]/'data'
    stats = Counter()
    for group, sizes in [('minimal', (6, 8, 10)), ('good', range(1, 9))]:
        for n in sizes:
            for line in (data / f'k4f_{group}_{n}.txt').read_text().splitlines():
                G = to_nx(*g6_decode(line.strip()))
                triangles = sum(nx.triangles(G).values())//3
                if group == 'minimal':
                    stats['min triangles', triangles] += 1
                    assert triangles >= 4
                for full in (True, False):
                    cert = parity_pair(G, full=full)
                    assert bool(cert) == (group == 'minimal'), (line, full)
                    if cert:
                        verify(G, cert)
                stats[group] += 1
    print('census', stats, flush=True)


def triangle_check():
    data = Path(__file__).resolve().parents[1]/'data'
    stats = Counter()
    for n in (6, 8, 10):
        for line in (data / f'k4f_minimal_{n}.txt').read_text().splitlines():
            G = to_nx(*g6_decode(line.strip()))
            triangles = [set(K) for K in nx.find_cliques(G) if len(K) == 3]
            assert len(triangles) >= 4 and not set.intersection(*triangles)
            if len(triangles) == 4:
                C, R, T = parity_pair(G)
                assert len(C) == n-3 and set().union(*R) == set(G)
                assert len(set(map(frozenset,T))) == 4
                stats[n] += 1
    print('four triangles by order', stats, flush=True)


def regression():
    F = [(1,2), (1,-2), (-1,2), (-1,-2)]
    # Incorrect earlier shortcut: merge all conflict vertices for each sign.
    old = construct(F)
    for u in list(old):
        if isinstance(u, tuple) and u[0] == 'z':
            old.remove_node(u)
    old = nx.relabel_nodes(old, {u: ('y', u[1], 0) for u in old
                                      if isinstance(u, tuple) and u[0] == 'y'})
    assert not list(solutions(F))
    verify(old, parity_pair(old))
    for mode in (False, True):
        assert parity_pair(construct(F), full=mode) is None
    print('shared-token shortcut refuted, corrected construction rejects', flush=True)


def formulas():
    rng = Random(10404)
    stats = Counter()
    # All unordered triples with repetition, in multisets of 1, 2, 3 clauses.
    clauses = list(combinations_with_replacement([-2, -1, 1, 2], 3))
    for m in range(1,4):
        for i, F in enumerate(combinations_with_replacement(clauses, m)):
            check(F, stats, sat=(m == 1 or i%13 == 0 or not any(solutions(F))))
    print('formula multisets', stats, flush=True)
    stats = Counter()
    for i in range(100):
        F = [tuple(rng.choices([-3,-2,-1,1,2,3], k=rng.randint(1,3)))
             for _ in range(rng.randint(1,4))]
        if i%4 == 0:
            F += [(1,),(-1,)]
        rng.shuffle(F)
        check(F, stats, paths=True, sat=True, full=i<10)
    print('random', stats, flush=True)


def projected_faces(t, stats):
    """Intersect all defining faces. Eliminate forced zero columns first."""
    from functools import lru_cache
    from I_K_exact import inspect, det

    @lru_cache(maxsize=50000)
    def bad(rows):
        return inspect(rows)[1]

    det.cache_clear()
    full = (1 << len(t.S))-1
    faces = {full}
    for cut in t.hit + [full ^ x for x in t.at]:
        faces |= {f & cut for f in faces if f & cut}
    stats['faces'] = len(faces)
    out = set()
    for f in faces:
        if f.bit_count() <= 3:
            continue
        U = sum(1 << i for i, mask in enumerate(t.at) if mask & f)
        tight = tuple(sorted({K & U for K,h in zip(t.Q, t.hit) if f & h == f}))
        if len(tight) >= 3 and bad(tight):
            out.add(U)
            stats['bad'] += 1
    return out


def supports():
    from intrinsic import Tests
    from conjK_lib import from_edges, is_perfect
    for F in [[(1,)], [(1,),(-1,)]]:
        G = construct(F)
        index = {x:i for i,x in enumerate(G)}
        n,a = from_edges(len(G), [(index[x],index[y]) for x,y in G.edges])
        assert is_perfect(n,a)
        stats = Counter()
        actual = projected_faces(Tests(n,a), stats)
        expected = []
        for A, choices in solutions(F):
            _,_,S = witness(F,A,choices)
            expected.append(sum(1 << index[x] for x in set().union(*S)))
        assert all(any(e & b == e for e in expected) for b in actual)
        assert set(expected) <= actual
        print('exact', F, stats, flush=True)
    for m,n in [(1,1),(1,2),(2,1),(2,2),(2,3)]:
        A = set(range(1,n+1))
        F = [tuple(sorted(A))]*m
        _,_,S = witness(F,A,[0]*m)
        H = construct(F).subgraph(set().union(*S)).copy()
        assert parity_pair(H)
        assert all(parity_pair(H.subgraph(set(H)-{v})) is None for v in H)
        print('minimal support', m,n,len(H), flush=True)


if __name__ == '__main__':
    assert __debug__
    regression()
    triangle_check()
    supports()
    census()
    formulas()
