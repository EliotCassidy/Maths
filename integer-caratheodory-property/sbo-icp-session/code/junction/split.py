"""Small exact regression for the capped orientation recursion."""
from collections import Counter
from functools import lru_cache
from itertools import combinations as choose, combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")


def add(xs):
    return tuple(map(sum, zip(*xs)))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def check(n, edges, last):
    ports = [[(i, int(b == v)) for i, (a, b) in enumerate(edges) if v in (a, b)]
             for v in range(n)]
    assert all(len(p) == 4 for p in ports)
    width = len(edges)
    stats = Counter()

    def local(y, k):
        return [[k-y[i] if flip else y[i] for i, flip in p] for p in ports]

    @lru_cache(None)
    def data(y, k):
        excess, sizes = [], []
        for b in local(y, k):
            assert sum(b) == 2*k
            e = [max(0, b[0]+x-k) for x in b[1:]]
            excess.extend(e)
            s = b[0]-sum(e)
            assert s == min(min(b), k-max(b))
            sizes.append(s)
        return tuple(excess), tuple(sizes)

    # All aggregate vectors for each mass, without caps.
    cols = [y for y in product(range(2), repeat=width)
            if all(sum(b) == 2 for b in local(y, 1))]
    totals = [None] + [sorted({add(t) for t in combinations_with_replacement(cols, k)})
                       for k in range(1, last+1)]

    def remainders(y, k, terms):
        assert len(terms) == k and add(terms) == y
        return sub(add(data(v, 1)[0] for v in terms), data(y, k)[0])

    def clamp(sizes, caps):
        return tuple(min(sizes[i//3], a) for i, a in enumerate(caps))

    @lru_cache(None)
    def splits(y, k, f):
        e, s = data(y, k)
        z = y[f]
        answers = []
        residuals = set(totals[k-z])
        for w in totals[z]:
            r = sub(y, w)
            if w[f] != z or r not in residuals:
                continue
            a, p = data(w, z)
            b, q = data(r, k-z)
            m = sub(add([a, b]), e)
            assert min(m) >= 0
            assert all(sum(m[3*i:3*i+3])+p[i]+q[i] == s[i] for i in range(n))
            answers.append((w, r, m))
        return answers

    @lru_cache(None)
    def solve(y, k, caps, skip):
        e, s = data(y, k)
        assert all(0 <= c <= s[j//3] for j, c in enumerate(caps))
        assert all(sum(caps[j*3:j*3+3]) >= 2*x for j, x in enumerate(s))
        stats['calls'] += 1
        if all(a in (0, k) for a in y):
            return (tuple(a//k for a in y),)*k
        f = next(i for i, a in enumerate(y) if 0 < a < k)
        if skip >= 0:
            assert s[skip//3] > 0
            f = ports[skip//3][0][0]
        z = y[f]
        # Lex first, minimizing the exceptional coordinate first if present.
        def objective(t):
            return (t[2][skip] if skip >= 0 else 0, t[0])
        w, r, m = min((t for t in splits(y, k, f)
                       if all(j == skip or a <= caps[j] for j, a in enumerate(t[2]))),
                      key=objective)
        assert all(a <= b for a, b in zip(m, caps))
        if skip >= 0:
            assert data(w, z)[1][skip//3] == data(r, k-z)[1][skip//3] == 0
        left = sub(caps, m)
        L = solve(w, z, clamp(data(w, z)[1], left), -1)
        left = sub(left, remainders(w, z, L))
        R = solve(r, k-z, clamp(data(r, k-z)[1], left), -1)
        t = remainders(y, k, L+R)
        assert all(a <= b for a, b in zip(t, caps))
        # Test independence and saturation with just the allowed tight rows.
        active = [j for j, a in enumerate(t) if a == caps[j] and j != skip
                  and a < s[j//3]]
        def mask(v):
            row = v + tuple(data(v, 1)[0][j] for j in active)
            return sum(a << i for i, a in enumerate(row))
        vs = [mask(v) for v in sorted(set(L+R))]
        assert saturated(vs, width+len(active)) == (True, 1)
        if not saturated([v % (1 << width) for v in vs], width)[0]:
            stats['needs rows'] += 1
        return L+R

    def triples(s):
        return [v for v in product(range(s+1), repeat=3) if sum(v) >= 2*s]

    for k in range(2, last+1):
        for y in totals[k]:
            s = data(y, k)[1]
            for bounds in product(*(triples(a) for a in s)):
                caps = sum(bounds, ())
                solve(y, k, caps, -1)
                stats['targets'] += 1
                for j, a in enumerate(caps):
                    if a < s[j//3]:
                        solve(y, k, caps, j)
                        stats['exceptions'] += 1
    print('nodes', n, 'through', last, 'orientations', len(cols), sorted(stats.items()))


if __name__ == '__main__':
    check(3, list(choose(range(3), 2))*2, 5)
    check(5, list(choose(range(5), 2)), 3)
