"""Exact example for three ideal intervals missing their joint zero."""
from fractions import Fraction
from collections import Counter
from pathlib import Path
import sys

CODE = Path(__file__).resolve().parents[1]
for folder in ('lanes', 'ngam', 'crossing'):
    sys.path.insert(0, str(CODE / folder))
from inputs import A, B, column, dot, facets, groups
from mlib import saturated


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
    s = min(min(b), 50-max(b))
    excess = [max(0, dot(bits(t, 4), b)-50) for t in tags]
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


# The first column is the anchor tag. Tags 4,5 are high and low.
def table(free, cap, excess, low):
    return [[58]+[29]*(cap-low)+[54]*(free-1-cap),
            [80]+[48]*(free-1-low), [], [], [52]*(low+excess), [25]*low]


tables = [table(12, 1, 0, 0), table(21, 10, 8, 4),
          table(24, 10, 2, 0), table(24, 10, 2, 0)]
tables[0][1] += [48]*26
words = ['0411']*12+['1540']*2+['1504']*2
words += ['1000']*17+['1100']*5+['1111']*12
rows, margins = [], []
for word in words:
    row, p = (), ()
    for h, j in enumerate(map(int, word)):
        d = tables[h][j].pop()
        assert d in G[j]
        y = tags[j] ^ 10
        assert not d & y and d | (y & 5) in A and d | (y & 10) in B
        assert d.bit_count()+(y & 5).bit_count() == 4
        assert d.bit_count()+(y & 10).bit_count() == 4
        block = bits(d, 9)+bits(y, 4)+bits(tags[j], 4)[1::2]
        assert block[10]+block[13] == block[12]+block[14] == 1
        row += block
        p += (block[9], block[13], block[11], block[14])
    assert len(row) == 60 and sum(row) == 24
    assert sum(p[l] for l in (1, 6, 7, 10, 11, 14, 15)) == 3 and sum(p) == 8
    rows.append(row)
    margins.append(p)
assert not any(l for t in tables for l in t)
totals = add(rows)
print('target', *totals)
b = add(margins)
assert b == (38, 12, 38, 12, 29, 29, 21, 21)+(26, 26, 24, 24)*2
cost = Fraction(0)
for i in range(4):
    p = b[4*i:4*i+4]
    x = totals[15*i:15*i+9]
    c = caps(x, p)
    print(i, p, x, *c)
    assert c == [(12, 11, Fraction(3, 2)), (21, 11, Fraction(21, 2)),
                 (24, 14, Fraction(21, 2)), (24, 14, Fraction(21, 2))][i]
    if i:
        e = p[0]+p[1]-50
        cost += Fraction(e, e+int(c[2]))
assert cost == Fraction(7, 9)
print('budget', cost, 'first totals', add(margins[:12]))
support = Counter(sum(w << i for i, w in enumerate(row)) for row in rows)
print('support', len(support), saturated(sorted(support), 60), sorted(support.items()))
assert saturated(sorted(support), 60) == (True, 1)
