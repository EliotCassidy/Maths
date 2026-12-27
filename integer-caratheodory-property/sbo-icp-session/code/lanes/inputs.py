"""Facet enumeration and state slopes for the six-tag local system."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'switch'))
from hub import instance, A, B

if not __debug__:
    raise RuntimeError("Enable assertions")


def dot(r, x):
    return sum(u*v for u, v in zip(x, r, strict=True))


def eliminate(r, a, s, b):
    x = [a*j-b*i for i, j in zip(r, s, strict=True)]
    g = gcd(*x)
    return tuple(v//g for v in x)


def facets(rows):
    # Extreme rays of {h : row.h >= 0 for every row}.
    n = len(rows[0])
    basis, rays, later = [], [], []
    directions = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    for r in rows:
        pivot = next((x for x in directions if dot(r, x)), None)
        if pivot is None:
            later.append(r)
            continue
        directions.remove(pivot)
        a = dot(r, pivot)
        if a < 0:
            pivot, a = tuple(-i for i in pivot), -a
        directions = [eliminate(pivot, a, x, dot(r, x)) for x in directions]
        rays = [eliminate(pivot, a, x, dot(r, x)) for x in rays] + [pivot]
        basis.append(r)
    assert not directions
    # A mask marks the strict inequalities, starting with the dual basis.
    current = {x: 1 << i for i, x in enumerate(rays)}
    for t, r in enumerate(later, n):
        pos, neg, keep = [], [], {}
        for x, m in current.items():
            a = dot(r, x)
            if a < 0:
                neg.append((x, a, m))
            elif a > 0:
                pos.append((x, a, m))
                keep[x] = m | (1 << t)
            else:
                keep[x] = m
        for x, a, m in neg:
            for y, b, q in pos:
                z = m | q
                if t-z.bit_count() < n-2:
                    continue
                if any(k != m and k != q and not k & ~z for k in current.values()):
                    continue
                keep[eliminate(y, b, x, a)] = z
        current = keep
    for x, m in current.items():
        assert min(dot(r, x) for r in rows) == 0 and gcd(*x) == 1
        assert m == sum(1 << i for i, r in enumerate(basis+later) if dot(r, x))
    return list(current)


def groups():
    # Order: empty, double, 01, 23, 03, 21 (outgoing gate first).
    (M, N), _ = instance()
    out = []
    for mask, a, b in [(0, 0, 0), (9, 5, 10), (1, 1, 2), (8, 4, 8),
                       (2, 1, 8), (4, 4, 2)]:
        g = sorted({w & 511 for w in M & N if w >> 9 == mask})
        assert set(g) == {d for d in range(512) if not d & (a | b)
                          and d | a in A and d | b in B}
        if mask == 9:
            assert g == sorted({w & 511 for w in M & N if w >> 9 == 6})
        out.append(g)
    return out


def column(w, i):
    return tuple(w >> k & 1 for k in range(8)) + tuple(int(i == j) for j in range(6))


def audit(G, H):
    slopes = Counter()
    for r in H:
        if all(x == 0 for x in r[:8]):
            assert min(r) == 0 and sum(r) == 1
            continue
        s = [r[j]+r[j+1] for j in range(8, 14, 2)]
        u = tuple(x-min(s) for x in s)
        assert u in [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0), (2, 2, 0)]
        slopes[u] += 1
    print('tag sizes', *map(len, G), 'facets', len(H), file=sys.stderr)
    print('opposite slopes', sorted(slopes.items()), file=sys.stderr)
    # Half a copy of each of four columns. The indicated facet is tight.
    r = (0, -2, -1, -1, -2, -1, 0, 0, 6, 3, 4, 5, 4, 3)
    assert r in H
    for i, d in [(0, 58), (1, 48), (4, 82), (5, 88)]:
        assert d in G[i] and dot(r, column(d, i)) == 0
    target = (0, 1, 0, 1, 2, 1, 1, 0, 0)
    def total(*masks):
        return tuple(sum(w >> j & 1 for w in masks) for j in range(9))
    assert total(58, 48, 82, 88) == tuple(2*x for x in target)
    for i in (0, 2, 4):
        pairs = [(x, y) for x in G[i] for y in G[i+1] if total(x, y) == target]
        print('degree 2', i//2, pairs, file=sys.stderr)
        assert bool(pairs) == (i != 4)


def emit(V, H):
    print(len(V[0]), len(V), len(H))
    for x in V+H:
        print(*x)


if __name__ == '__main__':
    mode, = sys.argv[1:]
    if mode in ('graphic', 'ten'):
        d, masks = ((3, [0, 3, 5, 6]) if mode == 'graphic' else
                    (5, [0, 4, 7, 9, 10, 15, 18, 19, 21, 25]))
        V = [(1,) + tuple(m >> j & 1 for j in range(d)) for m in masks]
        emit(V, facets(V))
    else:
        assert mode in ('normal', 'reverse')
        G = groups()
        V = [column(w, i) for i, g in enumerate(G) for w in g]
        if mode == 'reverse':
            V.reverse()
        H = facets(V)
        audit(G, H)
        emit(V, H)
