"""Two return arcs crossing every hub. Compare physical and labelled counts."""
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path
import sys
from inputs import groups

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "switch"))
from verify import C, D, compatible, raw_outputs, bridge_sets, star, lookup

if not __debug__:
    raise RuntimeError("Enable assertions")


def graph(h):
    n = 9*h
    arcs, classes, labels = {}, [], []
    for side, P in enumerate((C, D)):
        adj = defaultdict(list)
        for i in range(h):
            for j, (u, v) in enumerate(P):
                a, b = 9*i+u, (9*i + v + (9 if v == 0 else 0)) % n
                arcs[side, i, j] = a, b
                adj[a].append(b)
                adj[b].append(a)
        assert all(len(adj[v]) == 2 for v in range(n))
        prev, cur, seen = -1, 0, set()
        parts = [set(), set()]
        while cur not in seen:
            seen.add(cur)
            nxt = next(w for w in adj[cur] if w != prev)
            e, = [e for e, ends in arcs.items() if e[0] == side and set(ends) == {cur, nxt}]
            parts[int(arcs[e][0] == cur)].add(e)
            prev, cur = cur, nxt
        assert cur == 0 and len(seen) == n
        assert sorted(map(len, parts)) == [2*h, 7*h]
        classes.extend(parts)
    layer = (0, 1, 1, 4, 4, 2, 3, 2, 3)
    order = [5*(v//9)+layer[v % 9] for v in range(n)]
    assert sum(order[u] >= order[v] for u, v in arcs.values()) == 2
    for v in range(n):
        inc = sorted(e for e in arcs if arcs[e][1] == v)
        out = sorted(e for e in arcs if arcs[e][0] == v)
        if v % 9 == 0:
            assert len(inc) == len(out) == 2
            g = dict(zip(out+inc, [0, 2, 3, 1]))
        elif len(inc) == 1:
            g = dict(zip(inc+out, [1, 0, 2, 3]))
        else:
            assert len(out) == 1
            g = dict(zip(out+inc, [0, 1, 2, 3]))
        assert set(g.values()) == set(range(4))
        labels.append(g)
    return arcs, classes, labels


def turns(g, v, active, arcs):
    I = {g[e] for e in g if e in active and arcs[e][1] == v}
    O = {g[e] for e in g if e in active and arcs[e][0] == v}
    assert len(I) == len(O)
    return I, O


def lanes(gates):
    return sum(1 << (a//2) for a in gates)


G = groups()
stars = {}
for high in (False, True):
    E, (M, N), _ = star(high)
    stars[high] = lookup(E, M & N)
tag = {(0, 0): 0, (3, 3): 1, (1, 1): 2, (2, 2): 3, (2, 1): 4, (1, 2): 5}


def diagonals(v, g, I, O, arcs):
    if v % 9 == 0:
        return G[tag[lanes(I), lanes(O)]]
    assert len(I) <= 1
    return stars[sum(arcs[e][1] == v for e in g) == 1][frozenset(product(O, I))]


def matrix():
    arcs, _, gs = graph(1)
    types, moves = bridge_sets()
    T = [[0]*4 for _ in range(4)]
    for bridges in moves:
        bit = {(s, 0, j) for s, j in bridges}
        # Complete the trees by conservation. The incoming legs at block 0
        # are supplied by the preceding module, independently of this one.
        for v in (5, 7, 1, 2, 6, 8, 3, 4):
            single = int(v in (1, 2, 5, 7))
            e, = [e for e in gs[v] if arcs[e][single] == v]
            if any(f in bit for f in gs[v] if f != e):
                bit.add(e)
        I, O = turns(gs[0], 0, bit, arcs)
        assert moves[bridges][0] == frozenset(types[e] for e in bridges)
        assert I == {types[e][1] for e in bridges} and O == {types[e][0] for e in bridges}
        weight = prod(len(diagonals(v, gs[v], *turns(gs[v], v, bit, arcs), arcs))
                      for v in range(1, 9))
        for start in range(4):
            if start.bit_count() == len(I):
                T[start][lanes(I)] += weight * len(G[tag[start, lanes(O)]])
    return T


def check(h, T):
    n = 9*h
    arcs, classes, gs = graph(h)
    changes, seen = set(), set()
    types, moves = bridge_sets()
    counts = [0]*3
    for delta, active in compatible(n, arcs):
        assert delta not in changes and all(g - active for g in classes)
        changes.add(delta)
        key = tuple(frozenset((s, j) for s, m, j in active if m == i and (s, j) in types)
                    for i in range(h))
        assert key not in seen and all(b in moves and len(b) == len(key[0]) for b in key)
        seen.add(key)
        sizes = []
        for v, g in enumerate(gs):
            I, O = turns(g, v, active, arcs)
            if v % 9 == 0:
                assert I == {types[e][1] for e in key[v//9-1]}
                assert O == {types[e][0] for e in key[v//9]}
            diag = diagonals(v, g, I, O, arcs)
            added = sum(1 << a for e, a in g.items() if e in active and arcs[e][e[0]] != v)
            raw = raw_outputs(v, g, active, arcs)
            assert raw and raw == {x | added for x in diag}
            assert all(x.bit_count() == 4+delta[v] for x in raw)
            sizes.append(len(raw))
        counts[len(key[0])] += prod(sizes)
    assert len(seen) == 1 + 10**h + 17**h
    power = T
    for _ in range(h-1):
        power = [[sum(a*b for a, b in zip(row, col)) for col in zip(*T)] for row in power]
    assert counts == [power[0][0], power[1][1]+power[2][2], power[3][3]]
    print('modules', h, 'states', len(seen), 'by throughput', *counts, 'total', sum(counts))


if __name__ == '__main__':
    T = matrix()
    for row in T:
        print(*row)
    check(1, T)
    check(2, T)
