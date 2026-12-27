"""Five-label example and finite checks for the two-pair rank argument."""

from itertools import permutations
from core import (
    arranged,
    affdim,
    components,
    choose,
    ids,
    mask,
    minor,
    relabel,
    saturated,
    seps,
    total,
    uniform,
)


def check_minor():
    # i=4, j=5. The triangles are iab, icd, jac, jbd.
    tri = {mask(s) for s in ("014", "234", "025", "135")}
    bases = set(uniform(3, 6)) - tri
    bad = []
    for a in bases:
        b = a ^ 63
        if b not in bases:
            continue
        if not any(
            all(
                (a ^ (1 << u) ^ (1 << v)) in bases and (b ^ (1 << u) ^ (1 << v)) in bases
                for u, v in zip(ids(a), order)
            )
            for order in permutations(ids(b))
        ):
            bad.append(a)
    assert 7 in bad
    print(
        "six-point control, ordered complementary pairs failing symmetric exchange matching",
        len(bad),
    )


order = [1, 2, 5, 7, 8, 0, 3, 4, 6]
A = arranged(order)


def attach(shift):
    return {
        ((v & 31) << shift) | ((v & 224) << 5) | (u << (5 - shift))
        for v in A
        for u in uniform(2 + (v >> 8), 5)
    }


M5, N5 = attach(0), attach(5)
Q5 = M5 & N5
for W, shift in ((M5, 0), (N5, 5)):
    assert components(13, list(W)) == 1
    labels, R = minor(13, list(W), 3 << (5 - shift), 24 << (5 - shift))
    seq = list(range(shift, shift + 5)) + [10, 11, 12, 7 - shift]
    assert set(relabel(R, [seq.index(i) for i in labels])) == A
cuts = [set(seps(13, W)) for W in (M5, N5)]
assert cuts == [{s << shift for s in range(32) if s.bit_count() >= 2} for shift in (5, 0)]
assert not cuts[0] & cuts[1]
print("five labels", len(M5), len(N5), len(Q5), affdim(sorted(Q5), 13), "cuts", *map(len, cuts))


def state(v):
    return (v >> 10) | ((((v >> 5) & 31).bit_count() - 2) << 3) | (((v & 31).bit_count() - 2) << 4)


assert (len(M5), len(N5), len(Q5), affdim(sorted(Q5), 13)) == (1080, 1080, 717, 12)
assert {state(b) for b in Q5} == set(uniform(2, 5))


def base(e, x, y):
    v = mask(x) | (mask(y) << 5) | ((mask(e) & 7) << 10)
    assert v in Q5 and state(v) == mask(e)
    return v


def rank(S):
    return max((b & S).bit_count() for b in A)


def double(C):
    assert all(rank(C | (1 << i)) == rank(C) + 1 for i in range(5, 9))
    return {e for e in uniform(2, 4) if rank(C | (e << 5)) == rank(C) + 1}


assert double(mask("04")) == {mask("01"), mask("23")}
assert double(mask("13")) == {mask("02"), mask("13")}

# Half a unit on each of four states and one full unit on 04.
fractional = [
    base("01", "02", "12"),
    base("23", "02", "012"),
    base("02", "04", "12"),
    base("13", "04", "012"),
] + [base("04", "024", "02")] * 2
integral = [base("02", "04", "12"), base("13", "02", "012"), base("04", "024", "02")]
w = total(integral, 13)
assert total(fractional, 13) == tuple(2 * j for j in w)
assert saturated(integral, 13)[0]
assert w == (3, 0, 2, 0, 2, 2, 2, 3, 0, 0, 2, 1, 1)
for x, expected in [(w[:5], {17: 1, 10: 6}), (w[5:10], {17: 4, 10: 4})]:
    slacks = {}
    for S in range(32):
        if any(rank(S | (1 << i)) == rank(S) for i in range(5, 9)):
            continue
        if len(double(S)) == 2:
            slacks[S] = 3 * rank(S) - sum(x[i] for i in ids(S))
    assert slacks == expected
assert w[0] + w[4] == 5 and w[5] + w[9] == 2
assert all(state(v) not in {mask("01"), mask("23"), mask("24")} for v in integral)
assert total(list(map(state, integral)), 5) == (2, 1, 1, 1, 1)
for b in Q5:
    assert (b & 17).bit_count() + int(state(b) in {mask("01"), mask("23")}) <= 2
# The degrees and the double-pair row give index two on this support.
columns = [state(b) | (int(state(b) in {mask("01"), mask("23")}) << 5) for b in fractional[:-1]]
assert saturated(columns, 6) == (False, 2)
print("degree three", w, "index two", fractional, "saturated", integral)
check_minor()
