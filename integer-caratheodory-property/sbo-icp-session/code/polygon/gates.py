"""A polygon of first-group splits for three separated JT hubs."""
from fractions import Fraction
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

G = groups()
H = facets([column(d, j) for j, g in enumerate(G) for d in g])
assert len(H) == 97 and sum(map(len, G)) == 198
tags = [10, 5, 9, 6, 3, 12]
order = [(0, 1, 2, 3), (0, 2, 1, 3), (0, 2, 1, 3)]


def bits(x, n):
    return tuple((x >> j) & 1 for j in range(n))


def add(seq):
    return tuple(map(sum, zip(*seq)))


def caps(x):
    # All four terminal totals are 12 at mass 24, all excesses zero.
    c = [Fraction(12)]*3
    for row in H:
        if not any(row[:8]):
            assert min(row) == 0 and sum(row) == 1
            continue
        s = [row[i]+row[i+1] for i in [8, 10, 12]]
        rhs = dot(x[:8], row[:8])+12*max(s)
        assert rhs >= 0
        if min(s) != max(s):
            assert s.count(max(s)) == 2
            i = s.index(min(s))
            c[i] = min(c[i], Fraction(rhs, max(s)-min(s)))
    return c


def pair(v):
    return (v, 1-v)


def states(a, x, y, u):
    p = [(a, x), (1-x, y), (1-y, u)]
    return [tags.index(sum(v << j for j, v in zip(o, pair(l)+pair(r))))
            for o, (l, r) in zip(order, p)]


def witness():
    # Build paired private choices. For each type give the two queues
    # for its opposite states, using one entry of each per replacement.
    tables = []
    for h, n in enumerate((4, 6, 1)):
        table = [[] for _ in tags]
        for j, a, b in ([(2, 56, 82)]+[(2, 52, 50)]*(11-n)
                        +([(4, 52, 25)] if h else [(0, 29, 48)])*n):
            table[j].append(a)
            table[j+1].append(b)
        tables.append(table)

    rows = []
    for i in range(24):
        a = int(i < 12)
        x = int(i % 12 < 4) ^ (1-a)
        y = int(4 <= i % 12 < 6) ^ (1-a)
        u = y ^ int(i in (12, 16))
        row = ()
        for t, table in zip(states(a, x, y, u), tables):
            d = table[t].pop()
            assert d in G[t]
            active = tags[t] ^ 10
            row += bits(d, 9)+bits(active, 4)+bits(tags[t], 4)[1::2]
        row += pair(1-a)+pair(1-u)+pair(a)*8
        rows.append(row)
    assert not any(q for table in tables for q in table)
    return rows


def check(row):
    assert len(row) == 65 and sum(row) == 28 and set(row) == {0, 1}
    ends = row[45:47]
    for h, o in enumerate(order):
        part = row[15*h:15*h+15]
        d = sum(v << i for i, v in enumerate(part[:9]))
        y = sum(v << i for i, v in enumerate(part[9:13]))
        assert not d & y and d | (y & 5) in A and d | (y & 10) in B
        assert d.bit_count()+(y & 5).bit_count() == 4
        assert d.bit_count()+(y & 10).bit_count() == 4
        assert part[10]+part[13] == part[12]+part[14] == 1
        p = (part[9], part[13], part[11], part[14])
        ends += tuple(p[j] for j in o)
    ends += row[47:49]
    assert sum(ends[:2]) == sum(ends[-2:]) == 1
    ring = row[49:]
    for i in range(8):
        assert sum(ring[2*i:2*i+2]) == 1
        assert ends[4*(i//2)+i%2]+ends[4*(i//2)+2+i%2]+ring[2*i]+ring[2*i-1] == 2
    return ends+ring


rows = witness()
edges = [check(v) for v in rows]
assert add(edges) == (12,)*32
totals = add(rows)
for h, n in enumerate((4, 6, 1)):
    x = totals[15*h:15*h+9]
    c = caps(x)
    assert c == [12, 12-n, Fraction(2*n+1, 2)]
    print('hub', h, 'diagonal totals', x, 'caps', *c)
support = sorted({sum(x << i for i, x in enumerate(v)) for v in rows})
print('target', *totals)
print('support with weights', [(v, rows.count(bits(v, 65))) for v in support])
assert saturated(support, 65) == (True, 1)
print('saturated and independent', len(support))


def system(x, y, u):
    def sides(v):
        return v, 12-v
    w = ((0, 12, 12, 0)+sides(x)+sides(12-x)+sides(y)+sides(12-y)
         +sides(u)+sides(12-u)+(12, 0)*8)
    def normal(*ids):
        return tuple(int(i in ids) for i in range(32))
    active = {normal(0, 1), normal(14, 15)}
    for i in range(8):
        j = 4*(i//2)+i%2
        active.add(normal(j, j+2, 16+2*i, 16+(2*i-1)%16))
        active.add(normal(16+2*i, 17+2*i))
    active.update(normal(i) for i, v in enumerate(w) if v in (0, 12))
    pins = []
    losses = []
    for h, n in enumerate((4, 6, 1)):
        l = 2+4*h
        active.add(normal(*range(l, l+4)))
        p = [l+order[h].index(i) for i in range(4)]
        free = min(min(w[i], 12-w[i]) for i in p)
        m = [abs(w[p[0]]+w[p[j]]-12) for j in (2, 3, 1)]
        losses.append(m)
        for j, limit in zip((2, 3), (12, 12-n)):
            loss = abs(w[p[0]]+w[p[j]]-12)
            assert loss <= limit
            if loss == limit:
                active.add(normal(p[0], p[j]))
        if free and not m[2] and m[0]+free <= 12 and m[1]+free <= 12-n:
            pins.append((h, normal(p[0], p[1])))
    before = rank(frozenset(active))
    after = rank(frozenset(active | {row for h, row in pins}))
    return w, losses, [h for h, row in pins], before, after


corners = []
for y, u in product(range(13), repeat=2):
    if not (2 <= y <= 12 and 1 <= y+u <= 23):
        continue
    w, m, pins, r, s = system(4, y, u)
    assert m == [[4, 8, 0], [0, abs(y-8), abs(y-4)], [0, abs(y+u-12), abs(u-y)]]
    if r == 32:
        assert m[1][2] > Fraction(13, 2) or m[2][2] > Fraction(3, 2)
        corners.append((y, u))
print('corners', corners)
assert corners == [(2, 0), (2, 12), (11, 12), (12, 0), (12, 11)]
w, m, pins, r, s = system(4, 4, 4)
assert (pins, r, s) == ([2], 30, 31)
print('origin', (4, 4), 'losses', m, 'usable hubs', pins, 'ranks', r, s)
w, m, pins, r, s = system(4, 2, 2)
assert w == add(edges[:12]) and (pins, r, s) == ([2], 31, 32)
print('boundary', (2, 2), 'losses', m, 'usable hubs', pins, 'ranks', r, s)
