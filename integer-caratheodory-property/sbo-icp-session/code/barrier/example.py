"""A degree-44 target with no passing KB state. Gate checks adapted from KB."""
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

# 0=A, 1,2=u_1,u_2, 3=B, 4=C, 5,6=v_1,v_2
arcs = [(0,1), (0,2), (1,3), (2,3), (3,5), (3,6),
        (1,4), (2,4), (4,5), (4,6), (5,0), (6,0)]
tags = [10, 5, 9, 6, 3, 12]
G = groups()
H = facets([column(d, j) for j, g in enumerate(G) for d in g])
assert len(H) == 97 and sum(map(len, G)) == 198


def bits(x, n):
    return tuple((x >> j) & 1 for j in range(n))


def add(seq):
    return tuple(map(sum, zip(*seq)))


def states(f):
    a, b, c, d, e, g, h, i, j, l, m, n = f
    terminals = [(1-a, m, n, 1-b), (c, d, 1-g, 1-e), (h, 1-j, 1-l, i)]
    return tuple(tags.index(sum(v << r for r, v in enumerate(p))) for p in terminals)


flows = []
for f in product(range(2), repeat=12):
    bal = [0]*7
    for bit, (i, j) in zip(f, arcs):
        bal[i] += bit
        bal[j] -= bit
    if bal == [0, 1, 0, 0, 0, -1, 0]:
        flows.append(f)
        a, b, c = states(f)
        assert int(a == 3) <= int(b == 4)+int(c == 2)
assert len(flows) == 15


def base(row):
    # Check against both direct sums, recovering p from the coordinates.
    assert len(row) == 45 and sum(row) == 18
    blocks = []
    for h in range(3):
        part = row[15*h:15*h+15]
        d = sum(v << i for i, v in enumerate(part[:9]))
        y = sum(v << i for i, v in enumerate(part[9:13]))
        assert not d & y and d | (y & 5) in A and d | (y & 10) in B
        assert d.bit_count()+(y & 5).bit_count() == 4
        assert d.bit_count()+(y & 10).bit_count() == 4
        assert part[10]+part[13] == part[12]+part[14] == 1
        blocks.append((part[9], part[13], part[11], part[14]))
    blocks[1] = tuple(blocks[1][i] for i in [0, 3, 2, 1])
    assert add(blocks) == (2, 1, 2, 1)


def caps(x, b):
    s = min(min(b), 44-max(b))
    excess = [max(0, dot(bits(t, 4), b)-44) for t in tags]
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


tables = [
    [[29]+[54]*4, [48]*19, [56]+[52]*14, [82, 50, 50], [52, 52], []],
    [[58, 29]+[54]*10, [80]+[48]*19, [], [], [], [25]*12],
    [[29]*7, [48]*29, [56, 52, 52], [82, 50, 50], [], [25, 25]],
]
rows, splits = [], []
weights = [12, 3, 0, 12, 0, 0, 0, 7, 2, 0, 0, 0, 5, 3, 0]
for f, count in zip(flows, weights, strict=True):
    types = states(f)
    if count:
        print('flow', ''.join(map(str, f)), 'tags', *types, 'weight', count)
    for _ in range(count):
        row = ()
        for h, t in enumerate(types):
            d = tables[h][t].pop()
            assert d in G[t]
            p = tags[t]
            row += bits(d, 9)+bits(p ^ 10, 4)+bits(p, 4)[1::2]
        base(row)
        rows.append(row)
        splits.append((types, f))
assert not any(q for table in tables for q in table)
assert len(rows) == 44
totals = add(rows)
expected = [(8, 7, Fraction(3, 2)), (12, 11, Fraction(3, 2)), (10, 3, Fraction(15, 2))]
P = []
for h, target in enumerate(expected):
    x = totals[15*h:15*h+9]
    b = add(bits(tags[t[h]], 4) for t, f in splits)
    P.append(b)
    c = caps(x, b)
    assert c == target
    print('hub', h, 'diagonal totals', x, 'terminal totals', b, 'caps', *c)
support = sorted({sum(x << i for i, x in enumerate(v)) for v in rows})
assert len(support) == 12 and saturated(support, 45) == (True, 1)
print('target', *totals)
print('saturated support with weights', [(v, rows.count(bits(v, 45))) for v in support])

y = add(f for t, f in splits)
assert P == [(36, 10, 22, 20), (20, 12, 32, 24), (32, 10, 34, 12)]
first = [(t, f) for t, f in splits if f[0]]
assert len(first) == 8
w = add(f for t, f in first)
print('totals', y, 'first', w)
for h, target in enumerate(expected):
    v = add(bits(tags[t[h]], 4) for t, f in first)
    b = P[h]
    loss = []
    for j in (2, 3, 1):
        d = v[0]+v[j]-8
        D = b[0]+b[j]-44
        loss.append(max(0, d-max(0, D), min(0, D)-d))
    assert all(x <= int(c) for x, c in zip(loss, target))
    print('first terminals', v, 'losses', loss)
active = {tuple(int(i == j)-int(l == j) for i, l in arcs) for j in range(7)}
active.update(tuple(int(i == j) for i in range(12))
              for j in range(12) if w[j] in (0, 8) or y[j]-w[j] in (0, 36))
before = rank(frozenset(active))
assert y[6]+y[7] == 44 and w[6]+w[7]-8 == 3
active.add(tuple(int(i in (6, 7)) for i in range(12)))
print('split ranks', before, rank(frozenset(active)))
assert before == 11 and rank(frozenset(active)) == 12
