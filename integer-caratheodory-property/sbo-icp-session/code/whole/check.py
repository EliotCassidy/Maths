"""Exact supplementary tests for whole-state removal. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from functools import lru_cache

assert __debug__


@lru_cache(None)
def partitions(n):
    if n == 0:
        return ((),)
    return tuple(p+(i,) for p in partitions(n-1) for i in range(max(p, default=-1)+2))


def line_lists(n, first=0, used=frozenset()):
    # Simple rank-three matroids are specified by their lines of size >=3.
    yield ()
    for line in range(first, (1 << n)-1):
        if line.bit_count() < 3:
            continue
        pairs = frozenset(combinations((j for j in range(n) if line >> j & 1), 2))
        if not pairs & used:
            for tail in line_lists(n, line+1, used | pairs):
                yield (line,)+tail


def rank_three():
    lines = {n: list(line_lists(n)) for n in range(3, 7)}
    # Extra point number 0 marks the loops. Remaining parts are parallel classes.
    for p in partitions(7):
        n = max(p)
        if n < 3:
            continue
        coords = [0 if i == 0 else 1 << (i-1) for i in p[1:]]
        image = [0]
        for c in coords:
            image += [m | c for m in image]
        for ls in lines[n]:
            rank = tuple(m.bit_count() if m.bit_count() < 2 else
                         2 if m.bit_count() == 2 or any(m & l == m for l in ls)
                         else 3 for m in image)
            assert rank[63] == 3
            # Verify rank axioms locally, independently of the generation.
            for a in range(64):
                for i in range(6):
                    if a >> i & 1:
                        continue
                    u = a | 1 << i
                    assert 0 <= rank[u]-rank[a] <= 1
                    for j in range(i+1, 6):
                        assert rank[u]+rank[a | 1 << j] >= rank[a]+rank[u | 1 << j]
            # Six points: K4 iff simple with four lines of size three.
            k4 = n == 6 and len(ls) == 4 and all(l.bit_count() == 3 for l in ls)
            yield rank, k4


def four():
    # One side, 4 labels and two private elements. Unit label degrees, q=2.
    # Enumerate actual pairs of bases first, then compare the largest removable
    # edge mass with all the rank-slack quotients. No rounding of quotients.
    count = Counter()
    seen = set()
    for r, k4 in rank_three():
        assert r not in seen
        seen.add(r)
        count['matroids'] += 1
        count['K4'] += k4
        avail = {e: [a for a in (16, 32) if r[a | e] == 3]
                 for e in range(16) if e.bit_count() == 2}
        intervals = {}
        for e in (3, 5, 9):
            counts = [(a == 16)+(b == 16)
                      for a in avail[e] for b in avail[15 ^ e]]
            if counts:
                intervals[e] = min(counts), max(counts)
        for t in (0, 1, 2):
            ok = [e for e, (lo, hi) in intervals.items() if lo <= t <= hi]
            if not ok:
                continue
            count['feasible'] += 1
            if len(ok) < 2:
                assert k4
                count['failed switches'] += 1
            for e in avail:
                key = e if e & 1 else 15 ^ e
                if key not in intervals:
                    continue
                # Along the matching simplex, feasible private counts range
                # from the weighted sum of minima to that of maxima.
                lo, hi = intervals[key]
                direct = F(1)
                if lo > t:
                    m = min(x for x, _ in intervals.values())
                    direct = F(t-m, lo-m)
                if hi < t:
                    m = max(x for _, x in intervals.values())
                    direct = F(m-t, m-hi)
                ratio = F(1)
                unit = F(1)
                for s in (0, 16, 32, 48):
                    y = t*bool(s & 16)+(2-t)*bool(s & 32)
                    for w in range(16):
                        slack = 2*r[s | w]-y-w.bit_count()
                        delta = r[s | w]-r[s | e]+(e & ~w).bit_count()
                        assert slack >= 0 and delta >= 0
                        if delta:
                            ratio = min(ratio, F(slack, delta))
                            if delta == 1:
                                unit = min(unit, F(slack))
                assert ratio == direct
                count['ratios'] += 1
                if ratio < unit:
                    assert any(r[s | e] == r[s]+1 == r[s | (15 ^ e)]
                               and r[s | 15] == r[s]+2
                               and all(r[s | (1 << i)] > r[s] for i in range(4))
                               for s in (0, 16, 32, 48))
                    count['strict doubles'] += 1
    assert count['failed switches'] and count['strict doubles']
    print('rank 3 on 6, four fixed labels', dict(sorted(count.items())))


def caps():
    cases = 0
    for t in range(9):
        # Doubled coordinates. At most one odd cap per side.
        options = [p for p in product(range(2*t+1), repeat=3)
                   if sum(x % 2 for x in p) <= 1 and sum(p)-max(p) >= 2*t]
        for a, b in product(options, repeat=2):
            c = [min(x, y) for x, y in zip(a, b)]
            side = [x > y for x, y in zip(a, b)]
            i, j = next((i, j) for i, j in combinations(range(3), 2)
                        if side[i] == side[j])
            if c[i] % 2:
                i, j = j, i
            assert c[i] % 2 == 0 and 0 <= 2*t-c[i] <= c[j]
            cases += 1
    print('ordered cap pairs, T=0..8', cases)


def graphs():
    total = disconnected = 0
    for n in range(2, 8):
        for p, r in product(partitions(n), repeat=2):
            total += 1
            adj = [{j for j in range(n) if p[i] != p[j] and r[i] != r[j]}
                   for i in range(n)]
            if not all(adj):
                continue
            reached = {0}
            while True:
                more = reached.union(*(adj[i] for i in reached))
                if more == reached:
                    break
                reached = more
            if len(reached) != n:
                assert max(p) == max(r) == 1 and len(set(zip(p, r))) == 4
                disconnected += 1
    print('ordered partitions on 2..7 labels', total, 'disconnected without isolates', disconnected)


def matchings(nodes):
    if not nodes:
        yield frozenset()
    else:
        a, *tail = nodes
        for b in tail:
            for m in matchings([v for v in tail if v != b]):
                yield m | {(a, b)}


def coupled():
    # Realise the two 3-point lines by integer vectors. The first 8
    # elements are labels, the last two are p and h.
    points = [(1, 0, 1), (1, 0, 2), (0, 1, 1), (0, 1, 2)]
    p = (0, 0, 1)
    def det(x, y, z):
        a, b, c = x
        d, e, f = y
        g, h, i = z
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    for t in range(3, 100):
        v = (1, t, t*t)
        if all(det(a, b, v) for a, b in combinations(points+[p], 2)):
            points.append(v)
        if len(points) == 9:
            break
    h = points.pop()
    assert len(points) == 8
    all_m = list(matchings(list(range(8))))
    good = []
    for m in all_m:
        actual = sum(all(det(points[a], points[b], h if (a, b) == e else p)
                         for a, b in m) for e in m)
        assert bool(actual) == (len(m & {(0, 1), (2, 3)}) <= 1)
        if actual:
            good.append(m)
    assert len(set.union(set(), *good)) == 28 and len(good) < len(all_m)
    print('two lines, feasible matchings', len(good), 'of', len(all_m), 'all 28 edges attained')


if __name__ == '__main__':
    four()
    caps()
    graphs()
    coupled()
