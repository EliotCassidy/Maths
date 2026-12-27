"""Two connected plane extensions outside both H2 count bounds and a direct reconstruction of the common bases."""

import sys
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import ag23, affdim, components, minor, product_sep, transversal, twosum

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "oct"))
from local import is_sbo

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(bases, n):
    sets = {frozenset(i for i in range(n) if b >> i & 1) for b in bases}
    for x in sets:
        for y in sets:
            assert all(any((x - {a}) | {b} in sets for b in y - x) for a in x - y)
    assert is_sbo(sets)


def swap(w):
    return ((w & 255) << 8) | ((w >> 8) & 255) | (w & (3 << 16))


def seps(bases):
    order = list(bases)
    Random(7).shuffle(order)
    for S in range(1, 1 << 17):
        if not 2 <= S.bit_count() <= 16:
            continue
        if not quick_test(S, bases, order):
            continue
        if product_sep(18, order, S):
            yield S


def quick_test(S, bases, order):
    # A missing recombination at equal level rules out a product.
    first = {}
    for b in order:
        level = (b & S).bit_count()
        a = first.setdefault(level, b)
        if (a & S) | (b & ~S) not in bases or (b & S) | (a & ~S) not in bases:
            return False
    return True


plane = ag23()
ends = [{i % 4, (i + 1) % 4} for i in range(8)] + [{0, 2}, {1, 3}, {0, 1}]
gamma = transversal([[i for i, pair in enumerate(ends) if j in pair] for j in range(4)])
check(plane, 9)
check(gamma, 11)
n, L = twosum(9, plane, 8, 11, gamma, 10)
assert n == 18
L = set(L)
R = {swap(w) for w in L}
assert components(n, sorted(L)) == components(n, sorted(R)) == 1
# Keep point 3 of the transversal in place of its glue point.
assert 7 | (1 << 10) in gamma and 15 in gamma
for bases, shift in [(L, 8), (R, 0)]:
    _, extracted = minor(n, bases, 7 << shift, (240 << shift) | (3 << 16))
    if shift == 0:
        # The replacement is labelled first in the second minor.
        extracted = sorted((b >> 1) | ((b & 1) << 8) for b in extracted)
    assert extracted == plane
common = L & R
print(
    "Transversal bases",
    len(gamma),
    "2-sum bases",
    len(L),
    "common",
    len(common),
    "dimension",
    affdim(sorted(common), 18),
    flush=True,
)
SL = set(seps(L))
SR = {swap(s) for s in SL}
print("Product separations", len(SL), "common", sorted(SL & SR), flush=True)
assert not SL & SR
unrestricted = set()
restored = set()
for p in gamma:
    for q in gamma:
        if (p ^ q) & 768:
            continue
        left = (q & 255) | ((1 - (p >> 10)) << 8)
        right = (p & 255) | ((1 - (q >> 10)) << 8)
        unrestricted.add(left.bit_count())
        if left in plane and right in plane:
            restored.add((left & 255) | ((right & 255) << 8) | ((p & 768) << 8))
assert restored == common and unrestricted == set(range(1, 6))
print("Unrestricted left counts", sorted(unrestricted))
