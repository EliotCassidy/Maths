"""Two charged hub rows in a degree-32 JT example."""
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
    terminals = [(1-a, m, n, 1-b), (c, 1-e, 1-g, d), (h, 1-j, 1-l, i)]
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
        assert int(a == 3) <= int(b == 2)+int(c == 2)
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
    assert add(blocks) == (2, 1, 2, 1)


def caps(x, b):
    s = min(min(b), 32-max(b))
    excess = [max(0, dot(bits(t, 4), b)-32) for t in tags]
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
    [[29]*4+[54]*8, [48]*12, [56, 52, 52, 52], [82, 50, 50, 50], [], []],
    [[29]*5, [48]*23, [56], [82], [], [25]*2],
    [[29]*5, [48]*19, [56, 52, 52], [82, 50, 50], [52]*2, []],
]
rows, splits = [], []
weights = [1, 3, 0, 5, 2, 0, 0, 5, 0, 0, 0, 0, 12, 3, 1]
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
assert len(rows) == 32
totals = add(rows)
expected = [(16, 12, Fraction(9, 2)), (6, 1, Fraction(11, 2)), (8, 3, Fraction(11, 2))]
for h, target in enumerate(expected):
    x = totals[15*h:15*h+9]
    b = add(bits(tags[t[h]], 4) for t, f in splits)
    c = caps(x, b)
    assert c == target
    print('hub', h, 'diagonal totals', x, 'terminal totals', b, 'caps', *c)
support = sorted({sum(x << i for i, x in enumerate(v)) for v in rows})
assert len(support) == 11 and saturated(support, 45) == (True, 1)
print('target', *totals)
print('saturated support with weights', [(v, rows.count(bits(v, 45))) for v in support])

y = add(f for t, f in splits)
group = [f for t, f in splits if t[0] == 3]
assert len(group) == 4
w = add(group)
print('arc totals', y, 'first totals', w)
for tag in (2, 3):
    assert [sum(t[h] == tag for t, f in splits) for h in range(3)] == [4, 1, 3]
assert w[2]+w[3]-4 == 1 and w[6]+w[7]-4 == 3
assert all(t[0] == 3 or (t[1] != 2 and t[2] != 2) for t, f in splits)
active = {tuple(int(i == j)-int(l == j) for i, l in arcs) for j in range(7)}
active.update(tuple(int(i == j) for i in range(12))
              for j in range(12) if w[j] in (0, 4) or y[j]-w[j] in (0, 28))
before = rank(frozenset(active))
active.update(tuple(int(i in p) for i in range(12)) for p in [(2, 3), (6, 7)])
print('first ranks', before, rank(frozenset(active)))
assert before == 11 and rank(frozenset(active)) == 12

# Separate abstract orientation test, with B's type 1 now omitted.
# Exchange five pairs of flow patterns while preserving the arc totals.
assert add((flows[3], flows[12])) == add((flows[0], flows[14]))
changed = weights.copy()
for i, delta in [(3, -5), (12, -5), (0, 5), (14, 5)]:
    changed[i] += delta
new = [(states(f), f) for f, n in zip(flows, changed) for _ in range(n)]
assert min(changed) >= 0 and len(new) == 32 and add(f for t, f in new) == y
for h, limits in enumerate([(16, 12, 4), (6, 6, 5), (8, 3, 5)]):
    remainders = tuple(min(sum(t[h] == j for t, f in new) for j in (i, i+1))
                       for i in (0, 2, 4))
    assert all(a <= b for a, b in zip(remainders, limits))
    assert remainders[1] == (9, 6, 3)[h]
print('abstract change of omission at B, relaxed maximum 9, actual 4')
