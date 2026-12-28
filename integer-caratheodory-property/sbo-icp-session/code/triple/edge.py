"""Exact example for three interval constraints. Built from the KD example."""
from fractions import Fraction
from collections import Counter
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
    s = min(min(b), 42-max(b))
    excess = [max(0, dot(bits(t, 4), b)-42) for t in tags]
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
    [[58, 29]+[54]*10, [80]+[48]*17, [52]*6, [], [], [25]*6],
    [[29], [48], [56]+[52]*15, [82]+[50]*15, [52]*7, [25]],
    [[], [], [56]+[52]*15, [82]+[50]*15, [52]*8, [25]*2],
]

# Three tags, followed by T,U,R,S. Use ascending order when matching tags.
patterns = {
    '1231000': 9, '0430000': 7, '2320100': 6, '0340000': 5,
    '5320100': 4, '1221100': 3, '1241100': 3, '1051010': 1,
    '1251000': 1, '1320100': 1, '5121001': 1, '5520100': 1,
}

# D differs from C on a single term in the group of mass 30.
tables.append([[], [], [56]+[52]*15, [82]+[50]*14, [52]*9, [25]*2])
rows, orientations = [], []
for word, n in sorted(patterns.items()):
    a, b, c, t, u, r, s = map(int, word)
    for it in range(n):
        v = int(word == '1231000' and it == 0)
        dtag = 4 if v else c
        row = ()
        terminals = ()
        for h, j in enumerate((a, b, c, dtag)):
            d = tables[h][j].pop()
            assert d in G[j]
            y = tags[j] ^ 10
            row += bits(d, 9)+bits(y, 4)+bits(tags[j], 4)[1::2]
        row += sum(((l, 1-l) for l in (t, u, r, s, v)), ())
        # Direct membership in both rank-29 partners.
        assert len(row) == 70 and sum(row) == 29
        for h in range(4):
            block = row[15*h:15*h+15]
            d = sum(w << j for j, w in enumerate(block[:9]))
            y = sum(w << j for j, w in enumerate(block[9:13]))
            assert not d & y and d | (y & 5) in A and d | (y & 10) in B
            assert d.bit_count()+(y & 5).bit_count() == 4
            assert d.bit_count()+(y & 10).bit_count() == 4
            assert block[10]+block[13] == block[12]+block[14] == 1
            terminals += (block[9], block[13], block[11], block[14])
        assert all(sum(row[j:j+2]) == 1 for j in range(60, 70, 2))
        assert terminals[1]+terminals[6]+terminals[10]+t+u == 2
        assert terminals[5]+terminals[7]+1-r+s == 2
        assert terminals[9]+terminals[11] == terminals[13]+terminals[15] == 1
        assert terminals[8]+terminals[14]+v == 1
        assert sum(terminals[j] for j in (0, 2, 3, 4, 12))+4-t-u+r-s-v == 6
        rows.append(row)
        orientations.append(terminals+(t, u, r, s, v))
assert len(rows) == 42 and not any(l for tab in tables for l in tab)
totals = add(rows)
p = add(orientations)
print('target', *totals)
print('margins', *p)
assert p == (24, 12, 24, 24)+(24, 24, 18, 18)*2+(25, 24, 17, 18)+(18, 18, 1, 1, 1)
expected = [(12, 11, Fraction(3, 2))]+[(18, 16, Fraction(5, 2))]*2+[(17, 15, Fraction(5, 2))]
for h in range(4):
    diag = totals[15*h:15*h+9]
    c = caps(diag, p[4*h:4*h+4])
    print('hub', h, diag, *c)
    assert c == expected[h]

support = Counter(sum(w << i for i, w in enumerate(row)) for row in rows)
print('support', len(support), saturated(sorted(support), 70), sorted(support.items()))
assert saturated(sorted(support), 70) == (True, 1)
aug = sorted({sum(w << i for i, w in enumerate(o+tuple(o[h]*o[h+3] for h in (4, 8, 12))))
              for o in orientations})
print('augmented orientations', len(aug), saturated(aug, 24))
assert saturated(aug, 24) == (True, 1)
left = [o for o in orientations if o[1]]
right = [o for o in orientations if not o[1]]
print('H', add(left), 'G', add(right))
for h in (4, 8, 12):
    def remainders(group):
        return [sum(o[h]*o[h+j] for o in group)-max(0, sum(
            o[h]+o[h+j]-1 for o in group)) for j in (2, 3, 1)]
    print(h//4, remainders(left), remainders(right), remainders(orientations))
    assert remainders(orientations) == {4: [1, 16, 1], 8: [0, 16, 2], 12: [0, 15, 2]}[h]
assert all(o[5]*o[7] == o[18] and not o[4]*o[5] for o in right)
assert all(not o[4]*o[7] for o in left)

# Outer split rank on the specified one-dimensional face. Eliminate
# complementary coordinates, so the five wire variables occur with signs.
def normal(ids, neg=()):
    return tuple(int(i in ids)-int(i in neg) for i in range(21))


active = {normal(range(i, i+4)) for i in range(0, 16, 4)}
active.update((normal((1, 6, 10, 16, 17)), normal((5, 7, 19), (18,)),
               normal((9, 11)), normal((13, 15)), normal((8, 14, 20)),
               normal((0, 2, 3, 4, 12, 18), (16, 17, 19, 20))))
active.update(normal((i,)) for i, a in enumerate(add(left)) if a in (0, 12))
assert rank(frozenset(active)) == 20
assert rank(frozenset(active | {normal((6,))})) == 21
for x in range(-6, 7):
    loss = []
    for h, sign in ((1, 1), (2, -1), (3, -1)):
        w = (6+sign*x, 12, 6-sign*x, 0)
        b = p[4*h:4*h+4]
        assert all(0 <= a <= 12 and 0 <= t-a <= 30 for a, t in zip(w, b))
        for j, l in enumerate((2, 3, 1)):
            d, D = w[0]+w[l]-12, b[0]+b[l]-42
            m = max(0, d-max(0, D), min(0, D)-d)
            if j < 2:
                assert m <= expected[h][j]
            else:
                loss.append(m)
    assert loss == [max(0, x), max(0, -x), max(0, -1-x)]
    assert (max(loss) <= 2) == (-2 <= x <= 2)
print('split ranks 20 21, rounded feasible integer parameters -2 through 2')
