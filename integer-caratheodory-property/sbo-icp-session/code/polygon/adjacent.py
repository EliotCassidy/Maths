"""Test nonminimal shared-edge splits on the doubled triangle."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'crossing'))
from two import rank

if not __debug__:
    raise RuntimeError("Enable assertions")


# Edge variables are selections at the first endpoints of AB, BC, CA.
def vector(x, k):
    return [x[2*h:2*h+2]+tuple(k-x[(2*h+j) % 6] for j in (-2, -1))
            for h in range(3)]


def data(x, k):
    return [(min(min(v), k-max(v)), tuple(v[0]+t-k for t in v[1:]))
            for v in vector(x, k)]


def feasible(k, minimum):
    pairs = list(product(range(minimum, k-minimum+1), repeat=2))
    for a, b, c in product(pairs, repeat=3):
        if sum(a) == sum(b) == sum(c):
            yield a+b+c


def choices(s):
    # Positive strict omission, and exactly one unit of deficit per
    # unit of omitted cap distributed over the two retained types.
    for i, t in product(range(3), range(1, s)):
        for a in range(t+1):
            c = [s-a, s-t+a]
            c.insert(i, t)
            yield i, tuple(c)


def unit(i):
    return tuple(int(i == j) for j in range(6))


def difference(a, b):
    return tuple(v-w for v, w in zip(a, b))


nodes = {difference((1, 1, 0, 0, 0, 0), v)
         for v in [(0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1)]}
pairs = [[tuple(x+y for x, y in zip(unit(2*h), unit(2*h+1)))]
         +[difference(unit(2*h), unit((2*h-2+j) % 6)) for j in range(2)]
         for h in range(3)]


def trial(k, x, stats):
    z = x[0]
    parent = data(x, k)
    if z <= parent[2][0]:
        return
    stats['margins'] += 1
    splits = []
    for w in feasible(z, 0):
        r = difference(x, w)
        if w[0] != z or min(r) < 0 or max(r) > k-z:
            continue
        fixed = {unit(i) for i in range(6) if w[i] in (0, z) or r[i] in (0, k-z)}
        first, second = data(w, z), data(r, k-z)
        loss = []
        for (s, D), (p, d), (q, f) in zip(parent, first, second):
            m = tuple(max(0, a)-max(0, b)+max(0, c) for a, b, c in zip(d, D, f))
            assert min(m) >= 0 and sum(m)+p+q == s
            loss.append(m)
        splits.append((nodes | fixed, first, second, loss))
    for test in product(*(choices(s) for s, d in parent)):
        stats['cases'] += 1
        found = False
        for rows, first, second, loss in splits:
            if any(max(difference(m, c)) > 0 for m, (i, c) in zip(loss, test)):
                continue
            active = rows | {pairs[h][j] for h, (i, c) in enumerate(test)
                             for j in range(3) if j != i and loss[h][j] == c[j]}
            # All retained caps are positive, so equality of losses is a tight row.
            if rank(frozenset(active)) == 6:
                found = True
                stats['vertex'] += 1
                break
            i, c = test[2]
            p, d = first[2]
            if (not d[i] and min(p, second[2][0]) >= c[i]
                    and all(loss[2][j]+p <= c[j] for j in range(3) if j != i)
                    and rank(frozenset(active | {pairs[2][i]})) == 6):
                found = True
                stats['pin'] += 1
                break
        assert found, (k, x, test)


for k in range(5, 8):
    stats = Counter()
    for x in feasible(k, 2):
        trial(k, x, stats)
    print(k, sorted(stats.items()), flush=True)
