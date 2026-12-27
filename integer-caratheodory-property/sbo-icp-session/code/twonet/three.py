"""Three non-gammoid summands with just one H1 cut, plus two further examples."""

import sys
from pathlib import Path
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import ag23, uniform, affdim, partition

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


plane = set(ag23())
large = plane | {b ^ 1 ^ (1 << 9) for b in plane if b & 1}
large |= {b ^ 2 ^ (1 << 10) for b in large if b & 2}
free = set(uniform(3, 9))
for bases, n in [(plane, 9), (large, 11), (free, 9)]:
    check(bases, n)

# Two internal pairs on the first plane and seven shared slots.
shared = [[4 + i, 11 + i, 20 + i] for i in range(7)]
shared[0].append(18)
shared[1].append(19)
shared[2].append(27)
shared[3].append(28)
private = [[0, 1], [2, 3]]
Q = {
    v
    for v in partition(private + shared)
    if v & 2047 in large and (v >> 11) & 511 in plane and (v >> 20) in plane
}
assert len(Q) > 0
reduced = {
    v
    for v in partition(shared)
    if (v & 2047).bit_count() == 1 and (v >> 11) & 511 in plane and (v >> 20) in plane
}
assert {v | u for v in reduced for u in partition(private) if (v | u) & 2047 in large} == Q
print("Single cut", len(reduced), len(Q), affdim(sorted(Q), 29))

# All three summands meet every block. One is uniform.
rainbow = {
    v
    for v in partition([[i, 9 + i, 18 + i] for i in range(9)])
    if v & 511 in free and (v >> 9) & 511 in plane and (v >> 18) in plane
}
assert rainbow == {
    ((511 ^ b ^ c) | b << 9 | c << 18) for b, c in product(plane, repeat=2) if not b & c
}
print("Uniform third", len(rainbow), affdim(sorted(rainbow), 27))

# All planes. Three blocks each of capacity three, crossing every cut.
groups = [[9 * t + 3 * j + i for t in range(3) for i in range(3)] for j in range(3)]
masks = [sum(1 << i for i in group) for group in groups]
joint = {
    v
    for a, b, c in product(plane, repeat=3)
    for v in [a | b << 9 | c << 18]
    if all((v & m).bit_count() == 3 for m in masks)
}
assert joint == {
    v
    for v in partition(groups, [3, 3, 3])
    if v & 511 in plane and (v >> 9) & 511 in plane and (v >> 18) in plane
}
print("Three blocks", len(joint), affdim(sorted(joint), 27))
