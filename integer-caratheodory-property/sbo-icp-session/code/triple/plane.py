"""An abstract offset example with no feasible edge of the relaxed split."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")


def add(rows):
    return tuple(map(sum, zip(*rows)))


def pair(i, j):
    return tuple(int(t in (i, j)) for t in range(4))


def rem(rows, j):
    b = add(rows)
    return tuple(sum(o[j]*o[j+i] for o in rows)-max(0, b[j]+b[j+i]-len(rows))
                 for i in (2, 3, 1))


# A selects 13 in H. Each of B,C,D uses 01 six times and 02 twelve times.
H = [pair(1, 3)+sum((pair(0, 1 if i == h else 2) for i in range(3)), ())
     for h in range(3) for _ in range(6)]
G = [pair(0, 2)+b*3 for b in [pair(0, 2)]*14+[pair(1, 3)]*26+[pair(0, 3), pair(1, 2)]]
rows = H+G
assert add(rows) == (42, 18, 42, 18)+(33, 33, 27, 27)*3
assert all(sum(o[i] for i in (1, 6, 7, 10, 11, 14, 15)) == 3 and sum(o) == 8
           for o in rows)
assert rem(rows, 0) == (18, 0, 0)
for i in (4, 8, 12):
    assert rem(rows, i) == (26, 1, 0)
    assert rem(G, i) == (14, 1, 0)
aug = Counter(sum(w << i for i, w in enumerate(o+tuple(o[h]*o[h+2] for h in (4, 8, 12))))
              for o in rows)
assert saturated(sorted(aug), 19) == (True, 1)
print('augmented support', sorted(aug.items()))
for x in permutations((6, 18)):
    for y in permutations((0, 12)):
        w = x+y
        b = (33, 33, 27, 27)
        r = tuple(a-u for a, u in zip(b, w))
        free = min(min(r), 42-max(r))
        loss = tuple(abs(w[0]+w[j]-18) for j in (2, 3))
        assert free == 15 and max(loss)+free > 26
        print('H', w, 'G', r, 'retained losses', loss, 'G free mass', free)
