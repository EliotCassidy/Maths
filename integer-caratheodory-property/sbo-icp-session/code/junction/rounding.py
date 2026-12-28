"""Nonintegral caps at the original JT hub and exact rounding checks."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lanes'))
from inputs import column, facets, groups, dot

G = groups()
H = facets([column(w, i) for i, g in enumerate(G) for w in g])


def caps(x, s):
    # All four terminal margins equal s. Each type places t copies in each state.
    c = [Fraction(s)]*3
    assert sum(x) == 6*s
    for r in H:
        if not any(r[:8]):
            assert min(r) == 0 and sum(r) == 1
            continue
        u = [r[j]+r[j+1] for j in (8, 10, 12)]
        a = dot(r[:8], x[:8])+max(u)*s
        assert a >= 0
        if max(u) > min(u):
            assert u.count(max(u)) == 2
            j = u.index(min(u))
            gap = max(u)-min(u)
            assert gap == 1 or (j == 2 and gap == 2)
            c[j] = min(c[j], Fraction(a, gap))
    assert sum(c) >= 2*s
    return c


def pair(i, a, b):
    assert a in G[2*i] and b in G[2*i+1]
    return tuple((a >> j & 1)+(b >> j & 1) for j in range(9))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


half = pair(0, 58, 80)
assert half == pair(1, 56, 82)
assert add(half, half) == add(pair(0, 58, 48), pair(2, 82, 88))
both = pair(0, 29, 48)
assert both == pair(2, 52, 25)
for s, x in [(1, half), (2, add(half, both))]:
    assert caps(x, s) == [s, 1, Fraction(2*s-1, 2)]
    print('mass', 2*s, 'private', x, 'caps', *caps(x, s))

checks = 0
for s in range(1, 30):
    for a, b in product(range(s+1), repeat=2):
        for d in range(2*(2*s-a-b)+1, 2*s, 2):
            assert a+b+d//2 >= 2*s
            checks += 1
print('single half-integral triples through free mass 29', checks)
