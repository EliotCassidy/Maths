"""Enumerate transfer subsets by partner and compare with compressed matchings."""
from collections import Counter, defaultdict
from itertools import product
from math import prod
from hub import A, B, instance, edges
from seed import star
from mlib import affdim, saturated

if not __debug__:
    raise RuntimeError("Enable assertions")

# Combined directions, indexed locally in traversal order.
C = [(0, 1), (1, 5), (5, 6), (6, 3), (2, 3), (2, 8), (7, 8), (7, 4), (4, 0)]
D = [(0, 2), (2, 7), (7, 8), (8, 4), (1, 4), (1, 6), (5, 6), (5, 3), (3, 0)]


def graph(h):
    n = 9*h
    arcs, groups, labels = {}, [], []
    for side, P in enumerate((C, D)):
        adj = defaultdict(list)
        for i in range(h):
            for j, (u, v) in enumerate(P):
                a, b = 9*i+u, 9*((i+int((u, v) == (5, 6))) % h)+v
                arcs[side, i, j] = a, b
                adj[a].append(b)
                adj[b].append(a)
        assert all(len(adj[v]) == 2 for v in range(n))
        prev, cur, seen = -1, 0, set()
        classes = [set(), set()]
        while cur not in seen:
            seen.add(cur)
            nxt = next(w for w in adj[cur] if w != prev)
            e, = [e for e, ends in arcs.items() if e[0] == side and set(ends) == {cur, nxt}]
            classes[arcs[e][0] == cur].add(e)
            prev, cur = cur, nxt
        assert cur == 0 and len(seen) == n and min(map(len, classes)) == 2*h
        groups.extend(classes)
    for v in range(n):
        inc = sorted((e for e in arcs if arcs[e][1] == v), key=lambda e: (e[0], e[2]))
        out = sorted((e for e in arcs if arcs[e][0] == v), key=lambda e: (e[0], e[2]))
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
    return arcs, groups, labels


def subsets(n, arcs, side):
    keys = [e for e in arcs if e[0] == side]
    assert len(keys) == n
    delta = [0]*n
    active = set()

    def rec(j):
        if j == n:
            yield tuple(delta), frozenset(active)
            return
        yield from rec(j+1)
        e = keys[j]
        a, b = reversed(arcs[e]) if side else arcs[e]
        delta[a] -= 1
        delta[b] += 1
        active.add(e)
        yield from rec(j+1)
        active.remove(e)
        delta[b] -= 1
        delta[a] += 1

    yield from rec(0)


def compatible(n, arcs):
    # Store only one side. Subsets are encoded by bit index to save memory.
    keys = [e for e in arcs if e[0] == 0]
    codes = {e: 1 << j for j, e in enumerate(keys)}
    table = defaultdict(list)
    for d, p in subsets(n, arcs, 0):
        table[d].append(sum(codes[e] for e in p))
    for d, q in subsets(n, arcs, 1):
        for mask in table.get(d, ()):
            yield d, q.union(e for e in keys if mask & codes[e])


def lookup(E, common):
    table = defaultdict(set)
    for w in common:
        turns = [e for j, e in enumerate(E) if e[0] != e[1] and w >> j & 1]
        table[frozenset(turns)].add(w & 511)
    return table


def bridge_sets():
    # Bridges, labelled by colour and template index, between the two trees.
    types = {(0, 2): (0, 1), (1, 6): (0, 1), (1, 5): (0, 1), (1, 7): (0, 1),
             (1, 4): (0, 3), (0, 4): (2, 1),
             (0, 5): (2, 3), (0, 6): (2, 3), (0, 7): (2, 3), (1, 2): (2, 3)}
    moves = {}
    for mask in range(1 << len(types)):
        chosen = frozenset(e for j, e in enumerate(types) if mask >> j & 1)
        if all(len({types[e][s] for e in chosen}) == len(chosen) for s in (0, 1)):
            moves[chosen] = (frozenset(types[e] for e in chosen),
                             int(bool(chosen & {(0, 2), (1, 6)})))
    return types, moves


def raw_outputs(v, g, active, arcs):
    out = []
    for side, F in enumerate((A, B)):
        remove = add = 0
        for e, a in g.items():
            if e in active and e[0] == side:
                if arcs[e][side] == v:
                    remove |= 1 << a
                else:
                    add |= 1 << a
        out.append({(b ^ remove) | add for b in F if b & remove == remove and not b & add})
    return out[0] & out[1]


def verify(h, previous=None):
    n = 9*h
    arcs, groups, labels = graph(h)
    (M, N), _ = instance()
    hub = lookup(edges, M & N)
    stars = {}
    for high in (False, True):
        E, (M, N), _ = star(high)
        stars[high] = lookup(E, M & N)
    types, moves = bridge_sets()
    expected = {p for p in product(moves, repeat=h) if len({moves[z][1] for z in p}) == 1}
    counts = Counter()
    seen, changes = set(), set()
    witness = {}
    for delta, active in compatible(n, arcs):
        assert delta not in changes and all(g - active for g in groups)
        changes.add(delta)
        key = tuple(frozenset((s, j) for s, m, j in active if m == i and (s, j) in types)
                    for i in range(h))
        assert key in expected and key not in seen
        seen.add(key)
        local, diagonals = [], []
        for v, g in enumerate(labels):
            I = {g[e] for e in g if e in active and arcs[e][1] == v}
            O = {g[e] for e in g if e in active and arcs[e][0] == v}
            assert len(I) == len(O)
            if v % 9 == 0:
                turns = moves[key[v//9]][0]
                assert I == {b for a, b in turns} and O == {a for a, b in turns}
                diag = hub[turns]
            else:
                assert len(I) <= 1
                diag = stars[sum(arcs[e][1] == v for e in g) == 1][frozenset(product(O, I))]
            added = sum(1 << a for e, a in g.items() if e in active and arcs[e][e[0]] != v)
            raw = raw_outputs(v, g, active, arcs)
            assert raw and raw == {x | added for x in diag}
            assert all(x.bit_count() == 4+delta[v] for x in raw)
            local.append(raw)
            diagonals.append((diag, added))
        counts[moves[key[0]][1]] += prod(map(len, local))
        if h == 1 and len(key[0]) == 1:
            e, = key[0]
            if e in {(1, 5), (1, 4), (0, 4), (0, 5)}:
                diag, added = diagonals[0]
                assert 176 in diag
                word = sum((176 | added if i == 0 else min(X)) << (9*i)
                           for i, X in enumerate(local))
                witness[types[e]] = (word, active)
    assert seen == expected
    print('modules', h, 'states', len(seen), 'bases by link bit', counts[0], counts[1],
          'total', sum(counts.values()))
    if h == 1:
        print('hub diagonals per turn set', sorted(map(len, hub.values())))
        assert len(witness) == 4
        words = [witness[k][0] for k in sorted(witness)]
        assert all(g - set.union(set(), *(p for w, p in witness.values())) for g in groups)
        assert saturated(words, 81) == (True, 1)
        plain = [176 | (1 << (9+a)) | (1 << (9+b)) for a, b in sorted(witness)]
        assert affdim(plain, 13) == 2
        print('degree 4 masks', *words)
        print('hub dimension 2 global dimension 3 index 1')
    else:
        assert counts[0] == previous[0]**h and counts[1] == previous[1]**h
    return counts


if __name__ == '__main__':
    totals = verify(1)
    verify(2, totals)
