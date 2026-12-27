"""Independent check of the 72 masks. Uses only Python's standard library."""
import json
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
record = json.loads((here.parent / 'marked' / 'seeds.json').read_text())['B']
bounds = record[3][1]
left = {sum(1 << i for i in s) for s in combinations(range(9), 4)}
left = {w for w in left if all((w & mask).bit_count() <= k for mask, k in bounds)}
p = (5, 8, 4, 3, 0, 7, 1, 2, 6)
right = {sum(1 << j for i, j in enumerate(p) if w >> i & 1) for w in left}
assert len(left) == len(right) == 108 and len(left & right) == 90

# Physical arcs listed by hand in traversal order. Derive label bits once.
C = [(0, 1), (1, 7), (6, 7), (5, 6), (4, 5), (2, 4), (2, 3), (0, 3)]
D = [(3, 0), (6, 3), (6, 2), (2, 1), (5, 1), (5, 4), (7, 4), (0, 7)]
bits = {}
for v in range(8):
    incoming = [e for e in C if e[1] == v] + [e for e in D if e[0] == v]
    outgoing = [e for e in C if e[0] == v] + [e for e in D if e[1] == v]
    assert sorted(map(len, (incoming, outgoing))) == [1, 3]
    for group, first in [(incoming, 1), (outgoing, 0)]:
        for edge, label in zip(group, [first, 2, 3]):
            bits[edge, v] = 1 << (9*v+label)
assert len(set(bits.values())) == 32


def check(word, arcs, seed, group):
    valid = []
    for subset in range(256):
        before = word
        for i, (a, b) in enumerate(arcs):
            if subset >> i & 1:
                tail, head = bits[(a, b), a], bits[(a, b), b]
                if before & tail or not before & head:
                    break
                before ^= tail | head
        else:
            if all((before >> j & 511) in seed for j in range(0, 72, 9)):
                valid.append(subset)
    assert len(valid) == 1
    assert all(valid[0] & s != s for s in (group, 255 ^ group))


def determinant(rows):
    sign = divisor = 1
    n = len(rows)
    for k in range(n-1):
        i = next(i for i in range(k, n) if rows[i][k])
        if i != k:
            rows[i], rows[k] = rows[k], rows[i]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                x = pivot * rows[i][j] - rows[i][k] * rows[k][j]
                rows[i][j], rem = divmod(x, divisor)
                assert rem == 0
        divisor = pivot
    return sign * rows[-1][-1]


masks = (here / 'expected.txt').read_text().splitlines()[2].split()
assert masks[0] == 'masks' and len(masks) == 73
matrix = []
for m in map(int, masks[1:]):
    assert 0 < m < 2**72 and m.bit_count() == 32
    check(m, C, left, 0b01000011)
    check(m, D, right, 0b00101100)
    matrix.append([1] + [(m >> i) & 1 for i in range(71)])
det = determinant(matrix)
assert abs(det) == 1
print('72 protected common bases, determinant', det)
