"""Enumerate integer splits, check active ranks, and verify final lattices."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")


def add(rows):
    return tuple(map(sum, zip(*rows)))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


@lru_cache(maxsize=50000)
def rank(rows):
    pivots = {}
    for r in rows:
        for i in range(len(r)):
            x = r[i]
            if x:
                if i not in pivots:
                    pivots[i] = r
                    break
                p = pivots[i]
                r = tuple(a*p[i]-x*b for a, b in zip(r, p))
    return len(pivots)


def run(edges, last, special=False, exceptions=2):
    n = max(max(e) for e in edges)+1
    width = len(edges)
    ports = [[(j, int(v == b)) for j, (a, b) in enumerate(edges) if v in (a, b)]
             for v in range(n)]
    assert all(len(p) in (2, 4) for p in ports)
    hubs = [p for p in ports if len(p) == 4]
    nh = len(hubs)
    stats = Counter()
    units = [tuple(int(i == j) for j in range(width)) for i in range(width)]
    def normal(p):
        return add(tuple((-1 if rev else 1)*x for x in units[j]) for j, rev in p)
    nodes = frozenset(normal(p) for p in ports)
    pairs = [normal((p[0], e)) for p in hubs for e in p[1:]]

    @lru_cache(None)
    def data(y, k):
        d, sizes = [], []
        for p in hubs:
            b = [k-y[i] if rev else y[i] for i, rev in p]
            assert sum(b) == 2*k
            d.extend(b[0]+a-k for a in b[1:])
            sizes.append(min(min(b), k-max(b)))
        return tuple(d), tuple(sizes)

    def e(y, k):
        return tuple(max(0, a) for a in data(y, k)[0])

    cols = [y for y in product(range(2), repeat=width)
            if all(2*sum(y[i]^rev for i, rev in p) == len(p) for p in ports)]
    totals = [{(0,)*width}]
    for k in range(last):
        totals.append({add((v, w)) for v in cols for w in totals[-1]})

    @lru_cache(None)
    def candidates(y, k, f, z):
        ans = []
        for w in sorted(totals[z]):
            r = sub(y, w)
            if w[f] != (z if y[f] == z else 0) or r not in totals[k-z]:
                continue
            tight = nodes | {units[i] for i in range(width)
                             if w[i] in (0, z) or r[i] in (0, k-z)}
            d = data(w, z)[0]
            m = sub(add([e(w, z), e(r, k-z)]), e(y, k))
            assert min(m) >= 0
            ans.append((w, r, m, tight, d))
        return ans

    def choose(y, k, caps, omit):
        sizes = data(y, k)[1]
        h = min((j//3 for j in omit), key=lambda i: (sizes[i], i), default=None)
        search = hubs[h] if h is not None else [(i, 0) for i in range(width)]
        z, f = min((min(y[i], k-y[i]), i) for i, _ in search if 0 < y[i] < k)
        if h is not None:
            assert z == sizes[h]
        ordinary, inside = [], []
        dif = data(y, k)[0]
        for w, r, m, tight, d in candidates(y, k, f, z):
            if any(a > caps[j] and j not in omit for j, a in enumerate(m)):
                continue
            act = tight | {pairs[j] for j, a in enumerate(d) if j not in omit and
                           (a == max(0, dif[j])+caps[j] or -a == max(0, -dif[j])+caps[j])}
            if rank(act) == width:
                ordinary.append((w, r, m, d, act))
                if all(m[j] <= caps[j] for j in omit):
                    return z, w, r, m, ()
            elif all(m[j] <= caps[j] for j in omit):
                inside.append((w, r, m, d, act))
        if len(omit) > 2:
            for w, r, m, d, act in inside:
                free = data(w, z)[1]
                usable = []
                for j in omit:
                    i = j//3
                    if d[j] or not free[i]:
                        continue
                    if all(m[l]+free[i] <= caps[l] for l in range(3*i, 3*i+3) if l != j):
                        usable.append(j)
                missing = width-rank(act)
                for subset in combinations(usable, missing):
                    if rank(act | {pairs[j] for j in subset}) == width:
                        stats['simultaneous rows '+str(missing)] += 1
                        return z, w, r, m, subset
            raise AssertionError((y, k, caps, omit))
        assert len(omit) == 2
        a, = [j for j in omit if j//3 == h]
        b, = [j for j in omit if j != a]
        for u, v in combinations(ordinary, 2):
            if max(u[2][a], v[2][a]) > caps[a]:
                continue
            if min(u[2][b], v[2][b]) <= caps[b] or u[3][b]*v[3][b] >= 0:
                continue
            # Test adjacency at the interpolated point below. A normal may
            # belong to parallel bounds tight with different signs.
            for w, r, m, d, act in inside:
                if d[b] or rank(act) != width-1 or rank(act | {pairs[b]}) != width:
                    continue
                x, t = u[3][b], v[3][b]
                if all((t-x)*i == t*l-x*j for i, l, j in zip(w, u[0], v[0])):
                    stats['crossings'] += 1
                    if special:
                        print('crossing endpoints', u[0], v[0], 'split', w)
                    return z, w, r, m, (b,)
        raise AssertionError((y, k, caps, omit))

    def rem(y, k, terms):
        assert len(terms) == k and add(terms) == y
        return sub(add(e(v, 1) for v in terms), e(y, k))

    @lru_cache(None)
    def solve(y, k, caps, omit):
        s = data(y, k)[1]
        for i, size in enumerate(s):
            c = caps[3*i:3*i+3]
            assert min(c) >= 0 and max(c) <= size and sum(c) >= 2*size
        if all(a in (0, k) for a in y):
            return (tuple(a//k for a in y),)*k
        stats['splits'] += 1
        z, w, r, m, pins = choose(y, k, caps, omit)
        p, q = data(w, z)[1], data(r, k-z)[1]
        assert all(p[i]+q[i]+sum(m[3*i:3*i+3]) == s[i] for i in range(nh))
        left = sub(caps, m)
        L = [min(p[j//3], a) for j, a in enumerate(left)]
        for pin in pins:
            i = pin//3
            if len(omit) == 2:
                assert p[i] >= caps[pin] and q[i] >= p[i]
            assert all(L[j] == p[i] for j in range(3*i, 3*i+3) if j != pin)
            L[pin] = 0
        first = solve(w, z, tuple(L), tuple(j for j in omit if L[j] < p[j//3]))
        left = sub(left, rem(w, z, first))
        R = tuple(min(q[j//3], a) for j, a in enumerate(left))
        second = solve(r, k-z, R, tuple(j for j in omit if R[j] < q[j//3]))
        out = first+second
        t = rem(y, k, out)
        assert all(a <= b for a, b in zip(t, caps))
        rows = [j for j, a in enumerate(t) if j not in omit and a == caps[j] < s[j//3]]
        def mask(v):
            return sum(x << i for i, x in enumerate(v+tuple(e(v, 1)[j] for j in rows)))
        assert saturated([mask(v) for v in set(out)], width+len(rows)) == (True, 1)
        return out

    if special and exceptions == 3:
        ans = solve((10,)*width, 20, (8, 6, 6, 10, 1, 9, 10, 1, 9), (0, 4, 7))
        assert stats['simultaneous rows 2'] == 1
        print('support', sorted(Counter(ans).items()))
    elif special:
        # A, B and two ordinary degree-two nodes. Both hubs have S = 6.
        ans = solve((6,)*width, 12, (4, 4, 4, 6, 1, 5), (0, 4))
        assert stats['crossings'] == 1
        print('support', sorted(Counter(ans).items()))
    else:
        for k in range(2, last+1):
            for y in sorted(totals[k]):
                sizes = data(y, k)[1]
                if sum(x > 0 for x in sizes) < 2:
                    continue
                choices = [[c for c in product(range(s+1), repeat=3) if sum(c) >= 2*s]
                           for s in sizes]
                for bounds in product(*choices):
                    caps = sum(bounds, ())
                    short = [j for j, a in enumerate(caps) if a < sizes[j//3]]
                    for skipped in combinations(short, exceptions):
                        if len({j//3 for j in skipped}) < exceptions:
                            continue
                        solve(y, k, caps, skipped)
                        stats['cases'] += 1
    print('nodes', n, 'hubs', nh, 'degree', last, 'orientations', len(cols), sorted(stats.items()))


if __name__ == '__main__':
    run([(0, 2)]*2+[(0, 1)]*2+[(1, 3)]*2, 12, True)
    run(list(combinations(range(3), 2))*2, 4)
    run(list(combinations(range(5), 2)), 3)
