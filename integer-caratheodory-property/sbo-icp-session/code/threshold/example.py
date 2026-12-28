"""Exact example for the moving cut threshold. Gate arithmetic as in KC."""
from fractions import Fraction
from collections import Counter
from pathlib import Path
import sys

CODE = Path(__file__).resolve().parents[1]
for folder in ('lanes', 'ngam'):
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
rows, orientations = [], []
for word, n in sorted(patterns.items()):
    a, b, c, t, u, r, s = map(int, word)
    for _ in range(n):
        row = ()
        terminals = ()
        for h, j in enumerate((a, b, c)):
            d = tables[h][j].pop()
            assert d in G[j]
            y = tags[j] ^ 10
            row += bits(d, 9)+bits(y, 4)+bits(tags[j], 4)[1::2]
        row += sum(((l, 1-l) for l in (t, u, r, s)), ())
        # Direct membership in both rank-22 partners.
        assert len(row) == 53 and sum(row) == 22
        for h in range(3):
            block = row[15*h:15*h+15]
            d = sum(w << j for j, w in enumerate(block[:9]))
            y = sum(w << j for j, w in enumerate(block[9:13]))
            assert not d & y and d | (y & 5) in A and d | (y & 10) in B
            assert d.bit_count()+(y & 5).bit_count() == 4
            assert d.bit_count()+(y & 10).bit_count() == 4
            assert block[10]+block[13] == block[12]+block[14] == 1
            terminals += (block[9], block[13], block[11], block[14])
        assert all(sum(row[j:j+2]) == 1 for j in range(45, 53, 2))
        assert terminals[1]+terminals[6]+terminals[10]+t+u == 2
        assert terminals[5]+terminals[7]+1-r+s == 2
        assert terminals[9]+terminals[11] == 1
        assert sum(terminals[j] for j in (0, 2, 3, 4, 8))+3-t-u+r-s == 5
        rows.append(row)
        orientations.append(terminals+(t, u, r, s))
assert len(rows) == 42 and not any(l for tab in tables for l in tab)
totals = add(rows)
p = add(orientations)
print('target', *totals)
print('margins', *p)
assert p == (24, 12, 24, 24)+(24, 24, 18, 18)*2+(18, 18, 1, 1)
for h in range(3):
    diag = totals[15*h:15*h+9]
    c = caps(diag, p[4*h:4*h+4])
    print('hub', h, diag, *c)
    assert c == ((12, 11, Fraction(3, 2)) if h == 0 else (18, 16, Fraction(5, 2)))

support = Counter(sum(w << i for i, w in enumerate(row)) for row in rows)
assert len(support) == 16 and saturated(sorted(support), 53) == (True, 1)
print('saturated support', sorted(support.items()))
# Augment orientation data by the two tight retained 03 rows at B,C.
aug = sorted({sum(w << i for i, w in enumerate(o+(o[4]*o[7], o[8]*o[11])))
              for o in orientations})
assert len(aug) == 12 and saturated(aug, 18) == (True, 1)
left = [o for o in orientations if o[1]]
right = [o for o in orientations if not o[1]]
assert add(left) == (0, 12, 0, 12, 7, 12, 5, 0, 5, 12, 7, 0, 0, 0, 0, 0)
print('H', add(left), 'G', add(right))
for h in (4, 8):
    def remainders(group):
        return [sum(o[h]*o[h+j] for o in group)-max(0, sum(
            o[h]+o[h+j]-1 for o in group)) for j in (2, 3, 1)]
    print(h//4, remainders(left), remainders(right), remainders(orientations))
    assert remainders(orientations) == ([1, 16, 1] if h == 4 else [0, 16, 2])
assert remainders(right) == [0, 9, 2]
# In G, B's state ab (indices 13) occurs exactly on R. The low omitted
# state ib (23) is the only low/high imbalance used at B in G.
assert all(o[5]*o[7] == o[14] and not o[4]*o[5] for o in right)
assert all(not o[4]*o[7] for o in left)
