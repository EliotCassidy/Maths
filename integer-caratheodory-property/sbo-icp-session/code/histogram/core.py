"""A connected non-gammoid pair with incompatible independent local state weights."""

from itertools import combinations as choose, combinations_with_replacement
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import affdim, components, minor, product_sep, relabel, saturated, uniform

if not __debug__:
    raise RuntimeError("Enable assertions")


def mask(I):
    return sum(1 << int(i) for i in I)


def ids(x):
    return tuple(i for i in range(x.bit_length()) if x >> i & 1)


def check(A):
    from itertools import permutations, product

    for a, b in choose(A, 2):
        X, Y = ids(a & ~b), ids(b & ~a)
        assert any(
            all((a & b) | mask(v) in A for v in product(*zip(X, order)))
            for order in permutations(Y)
        )


def seps(n, bases):
    # Discard a cut if a single equal-level recombination is missing.
    for S in range(1, 1 << (n - 1)):
        if not 2 <= S.bit_count() <= n - 2:
            continue
        first = {}
        for b in bases:
            a = first.setdefault((b & S).bit_count(), b)
            if ((a & S) | (b & ~S)) not in bases or ((b & S) | (a & ~S)) not in bases:
                break
        else:
            if product_sep(n, bases, S):
                yield S


flats = ["0145", "2345", "0247", "1357", "0167", "2367", "4567", "01238", "1468", "2568"]
D = set(
    b for b in uniform(4, 9) if b & mask("038") != mask("038") and all(b & ~mask(h) for h in flats)
)
assert len(D) == 108
check(D)
for W in (D, {511 ^ a for a in D}):
    assert all(
        any(((a & ~(1 << j)) | 1 << i) not in W for a in W if not (a >> i) & 1 for j in ids(a))
        for i in range(9)
    )
assert components(9, list(D)) == 1 and not list(seps(9, D))
# Non-gammoid certificate on retaining labels 0,3,4,5,6,7,8.
labels, plane = minor(9, list(D), 1 << 1, 1 << 2)
lines = [mask(labels.index(int(x)) for x in h) for h in ["045", "067", "038", "357", "468"]]
assert set(plane) == set(uniform(3, 7)) - set(lines)
assert len(lines) == 5 and all((a & b).bit_count() <= 1 for a, b in choose(lines, 2))


# Order of the old labels after relabelling to private six, shared two, glue.
def arranged(order):
    return set(relabel(list(D), [order.index(i) for i in range(9)]))


A = arranged([0, 1, 3, 5, 7, 8, 2, 4, 6])
B = arranged([0, 6, 4, 5, 7, 8, 1, 2, 3])


def extend(A, shift):
    return {
        ((v & 63) << shift) | ((v & 192) << 6) | (u << (6 - shift))
        for v in A
        for u in uniform(2 + (v >> 8), 6)
    }


M = extend(A, 0)
N = extend(B, 6)
Q = M & N
for L, shift, orig in [(M, 0, A), (N, 6, B)]:
    assert components(14, list(L)) == 1
    # Keep one representative for glue in the uniform attachment.
    labels, C = minor(14, list(L), 3 << (6 - shift), 56 << (6 - shift))
    order = list(range(shift, shift + 6)) + [12, 13, 8 - shift]
    assert set(relabel(C, [order.index(i) for i in labels])) == orig
SM, SN = set(seps(14, M)), set(seps(14, N))
assert not SM & SN
assert (len(M), len(N), len(Q), affdim(sorted(Q), 14), len(SM), len(SN)) == (
    1870,
    1845,
    1349,
    13,
    57,
    57,
)
print(
    "bases",
    len(M),
    len(N),
    "common",
    len(Q),
    "dim",
    affdim(sorted(Q), 14),
    "product cuts",
    len(SM),
    len(SN),
    "shared",
    len(SM & SN),
)


def state(v):
    # two common elements and the two upper count bits
    return (
        (v >> 12) | ((((v & 63).bit_count()) - 2) << 2) | ((((v >> 6) & 63).bit_count() - 2) << 3)
    )


def local(v, shift):
    return ((v >> shift) & 63) | (state(v) << 6)


assert {state(v) for v in Q} == set(uniform(2, 4))


def joint(X, Y):
    return {
        (a & 63) | ((b & 63) << 6) | (((a >> 6) & 3) << 12)
        for a in X
        for b in Y
        if a >> 6 == b >> 6
    }


L, R = [{local(v, k) for v in Q} for k in (0, 6)]
assert joint(L, R) == Q
w = (6, 6, 1, 1, 1, 0, 6, 6, 3, 0, 0, 0, 3, 3)


def total(seq, n):
    return tuple(sum((v >> i) & 1 for v in seq) for i in range(n))


def compatible(V, target):
    return sorted(
        v for v in V if all(t != 0 if v >> i & 1 else t != 6 for i, t in enumerate(target))
    )


def counts(V, shift):
    target = w[shift : shift + 6] + (3, 3, 3, 3)
    valid = compatible(V, target)
    ans = set()
    for seq in combinations_with_replacement(valid, 6):
        if total(seq, 10) != target:
            continue
        ok, index = saturated(sorted(set(seq)), 10)
        if ok:
            ans.add(tuple(sorted(v >> 6 for v in seq)))
    return ans


left, right = counts(L, 0), counts(R, 6)
print("saturated distributions", len(left), len(right), "shared", len(left & right))
assert len(left) == 7 and len(right) == 3 and not left & right
for seq in combinations_with_replacement(compatible(Q, w), 6):
    if total(seq, 14) == w and saturated(sorted(set(seq)), 14)[0]:
        print("degree six global witness", seq)
        break
else:
    raise RuntimeError("No global witness")

# The right projection has one private choice per clean state.

assert Counter(v >> 6 for v in compatible(R, w[6:12] + (3,) * 4)) == Counter(uniform(2, 4))
assert all((v & 63) == 3 + (4 if v >> 9 else 0) for v in compatible(R, w[6:12] + (3,) * 4))
for j in range(3):
    assert all(
        not (v >> (2 + j) & 1 and v >> (6 + [0, 1, 3][j]) & 1)
        for v in compatible(L, w[:6] + (3,) * 4)
    )
# Complete the five-vertex support to a saturated simplex of full dimension.
extra = [461, 462, 483, 711, 839, 903, 1223, 2439, 4547]
basis = sorted(set(seq) | set(extra))
assert len(basis) == 14 and set(basis) <= Q and saturated(basis, 14)[0]
assert affdim(basis, 14) == 13
degree = 149 * 6 + len(extra)
interior = total(seq * 149 + tuple(extra), 14)
assert sum(interior) == 6 * degree and all(0 < a < degree for a in interior)
print("interior degree", degree, "numerator", interior)
