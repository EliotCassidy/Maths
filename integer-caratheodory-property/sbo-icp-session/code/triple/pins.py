"""Exact example for three necessary first-group equations in a fixed split."""
from fractions import Fraction
from collections import Counter
from itertools import product
from pathlib import Path
import sys

CODE = Path(__file__).resolve().parents[1]
for folder in ('lanes', 'ngam', 'crossing'):
    sys.path.insert(0, str(CODE / folder))
from inputs import A, B, column, dot, facets, groups
from mlib import saturated
from two import rank


if not __debug__:
    raise RuntimeError("Enable assertions")

tags = [10, 5, 9, 6, 3, 12]
G = groups()
H = facets([column(d, j) for j, g in enumerate(G) for d in g])
assert len(H) == 97 and sum(map(len, G)) == 198


def bits(x, n):
    return tuple((x >> j) & 1 for j in range(n))


def add(seq):
    return tuple(map(sum, zip(*seq)))


def caps(x, b):
    s = min(min(b), 20-max(b))
    excess = [max(0, dot(bits(t, 4), b)-20) for t in tags]
    c = [Fraction(s)]*3
    for row in H:
        if not any(row[:8]):
            assert min(row) == 0 and sum(row) == 1
            continue
        sums = [row[i]+row[i+1] for i in [8, 10, 12]]
        rhs = dot(x[:8], row[:8])+dot(row[8:], excess)+s*max(sums)
        assert rhs >= 0
        if min(sums) != max(sums):
            assert sums.count(max(sums)) == 2
            i = sums.index(min(sums))
            c[i] = min(c[i], Fraction(rhs, max(sums)-min(sums)))
    return tuple(c)


# Left-to-right bits on five successive doubled links.
paths = [(1,)*5]*6+[(1, 0, 0, 0, 0)]*4+[(0, 1, 1, 1, 1)]*3+[(0,)*5]*5
paths += [(0, 1, 0, 1, 0), (0, 0, 1, 0, 1)]
assert add(paths) == (10,)*5 and add(paths[:10]) == (10, 6, 6, 6, 6)
tables = [[[], [], [56]+[52]*(9-a), [82]+[50]*(9-a), [52]*a, [25]*a]
          for a in (4, 1, 1, 1)]
rows = []
for route in paths:
    row = ()
    for h, (x, y) in enumerate(zip(route, route[1:])):
        p = 1-x+2*y+4*x+8*(1-y)
        j = tags.index(p)
        d = tables[h][j].pop()
        assert d in G[j]
        row += bits(d, 9)+bits(p ^ 10, 4)+bits(p, 4)[1::2]
    assert len(row) == 60 and sum(row) == 24
    pp = []
    for h in range(4):
        b = row[15*h:15*h+15]
        d = sum(w << j for j, w in enumerate(b[:9]))
        y = sum(w << j for j, w in enumerate(b[9:13]))
        assert not d & y and d | (y & 5) in A and d | (y & 10) in B
        assert d.bit_count()+(y & 5).bit_count() == 4
        assert d.bit_count()+(y & 10).bit_count() == 4
        assert b[10]+b[13] == b[12]+b[14] == 1
        pp.append((b[9], b[13], b[11], b[14]))
    assert pp[0][0]+pp[0][2] == pp[3][1]+pp[3][3] == 1
    assert all(pp[h][l+1]+pp[h+1][l] == 1 for l in (0, 2) for h in range(3))
    rows.append(row)
assert not any(l for table in tables for l in table)
totals = add(rows)
print('target', *totals)
for h, a in enumerate((4, 1, 1, 1)):
    diag = totals[15*h:15*h+9]
    c = caps(diag, (10,)*4)
    print('hub', h, diag, *c)
    assert c == (10, 10-a, Fraction(2*a+1, 2))
support = Counter(sum(w << i for i, w in enumerate(row)) for row in rows)
print('support', len(support), saturated(sorted(support), 60), sorted(support.items()))
assert saturated(sorted(support), 60) == (True, 1)

# Every feasible first total at A is six. At the other hubs the two
# retained rows have no chance of equality in the feasible region.
stats = Counter()
for x, y, u, v in product(range(11), repeat=4):
    if x > 6 or 10-x > 4:
        continue
    seq = (x, y, u, v)
    if any(abs(a-b) > 1 for a, b in zip(seq, seq[1:])):
        continue
    assert min(seq) > 0 and max(seq) < 10
    assert all(abs(a+b-10) < 9 for a, b in zip(seq, seq[1:]))
    stats[sum(a == b for a, b in zip(seq, seq[1:]))] += 1
rows = [(1, 0, 0, 0), (1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1)]
assert rank(frozenset(rows)) == 4 and stats[3] == 1
print('integer split counts by equalities', sorted(stats.items()))
