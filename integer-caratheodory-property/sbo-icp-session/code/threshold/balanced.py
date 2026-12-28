"""Repair the fixed split of JY section 7 by imposing a nontrivial overlap."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")

tags = [10, 5, 9, 6, 3, 12]


def bits(j):
    return tuple((tags[j] >> i) & 1 for i in range(4))


def totals(group):
    return tuple(map(sum, zip(*group)))


def rem(group, j):
    b = totals(group)
    return tuple(sum(o[j]*o[j+i] for o in group)-max(0, b[j]+b[j+i]-len(group))
                 for i in (2, 3, 1))


# The G tables have type 0 excess six on state 13 and zero otherwise.
H = [(0, 1, 4)]*6+[(0, 4, 1)]*6
V = [0]*17+[1]*11+[2, 3]
G = list(zip([1]*18+[2]*6+[5]*6, V, V))
print('tag triples', sorted(Counter(H+G).items()))
rows = [bits(a)+bits(b)+bits(c) for a, b, c in H+G]
assert all(sum(o[i] for i in (1, 6, 7, 10, 11)) == 2 for o in rows)
assert totals(rows) == (24, 12, 24, 24)+(24, 24, 18, 18)*2
assert all(o[1] == (i < 12) for i, o in enumerate(rows))
assert rem(rows, 0) == (12, 0, 0)
for j in (4, 8):
    assert rem(rows, j) == (17, 1, 0)
    assert rem(rows[12:], j) == (11, 1, 0)
    assert all(o[j]+o[j+1] == 1 for o in rows[12:])
    p = totals(rows[12:])[j:j+4]
    assert p == (12, 18, 12, 18)
    assert 6+min(p) > 17
    print(j//4, 'H', totals(rows[:12])[j:j+4], 'G', p, 'G remainders',
          rem(rows[12:], j), 'parent', rem(rows, j))
aug = sorted({sum(w << i for i, w in enumerate(o+(o[4]*o[6], o[8]*o[10])))
              for o in rows})
print('augmented support', len(aug), saturated(aug, 14))
assert saturated(aug, 14) == (True, 1)
