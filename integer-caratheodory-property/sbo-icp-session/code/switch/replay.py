"""Standard-library replay, using physical symbol indices only, h = 1."""
from itertools import combinations, permutations
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
bounds = json.loads((here.parent / 'marked' / 'seeds.json').read_text())['B'][3][1]
A = {sum(1 << i for i in t) for t in combinations(range(9), 4)}
A = {m for m in A if all((m & s).bit_count() <= k for s, k in bounds)}
p = [5, 8, 4, 3, 0, 7, 1, 2, 6]
B = {sum(1 << p[i] for i in range(9) if m >> i & 1) for m in A}
assert len(A) == len(B) == 108
C = [(0, 10), (9, 46), (45, 55), (54, 28), (18, 29), (20, 73), (63, 74),
     (65, 37), (36, 3)]
D = [(19, 2), (64, 21), (75, 66), (38, 72), (39, 11), (56, 12), (57, 47),
     (30, 48), (1, 27)]
assert len({i for e in C+D for i in e}) == 36


def moves(arcs, mask):
    return [(u, v) for i, (u, v) in enumerate(arcs) if mask >> i & 1]


def before(word, arcs, mask):
    for u, v in moves(arcs, mask):
        if word >> u & 1 or not word >> v & 1:
            return -1
        word ^= (1 << u) | (1 << v)
    return word


def delta(arcs, mask):
    d = [0]*9
    for u, v in moves(arcs, mask):
        d[u//9] -= 1
        d[v//9] += 1
    return tuple(d)


def witness(word, arcs, bases):
    result = []
    for m in range(512):
        x = before(word, arcs, m)
        if x >= 0 and all((x >> j & 511) in bases for j in range(0, 81, 9)):
            result.append(m)
    (mask,) = result
    return mask


a = [delta(C, i) for i in range(512)]
b = [delta(D, i) for i in range(512)]
pairs = [(i, j) for i, x in enumerate(a) for j, y in enumerate(b) if x == y]
assert len(pairs) == len({a[i] for i, j in pairs}) == 28
words = list(map(int, (here / 'expected.txt').read_text().splitlines()[2].split()[3:]))
assert len(words) == 4 and all(0 <= w < 2**81 and w.bit_count() == 36 for w in words)
ms = [(witness(w, C, A), witness(w, D, B)) for w in words]
for w, (i, j) in zip(words, ms):
    assert before(w, C, i) & before(w, D, j) & 511 == 176
    assert (i, j) in pairs

# Certify uniqueness among real nonnegative aggregate flows.
# A balanced difference on a cycle is constant in traversal coordinates.
for side, changes in enumerate((a, b)):
    t = tuple(sum(m[side] >> q & 1 for m in ms) for q in range(9))
    d = tuple(sum(changes[m[side]][v] for m in ms) for v in range(9))
    sign = [1, 1, 1, 1, -1, 1, -1, 1, 1]
    assert all(sum(sign[j]*changes[1 << j][v] for j in range(9)) == 0 for v in range(9))
    assert min(t[j] for j in range(9) if sign[j] == 1) == 0
    assert min(t[j] for j in range(9) if sign[j] == -1) == 0
    for v in range(9):
        assert d[v] == sum((w >> (9*v) & 511).bit_count()-4 for w in words)
    pairs = [m for m in pairs if all(t[j] or not (m[side] >> j & 1) for j in range(9))]

# Fixed diagonal 176 forces one entrance and exit. Only four routes remain.
allowed = [m for m in pairs if (m[0] & 1)+(m[1] & 1) == 1]
assert sorted(allowed) == sorted(ms)
assert all(any((m[side] >> j & 1) and sum(x[side] >> j & 1 for x in ms) == 1
               for j in range(9) for side in range(2)) for m in allowed)
assert {(i & 1, i >> 8 & 1) for i, j in allowed} == {(0, 0), (0, 1), (1, 0), (1, 1)}

# Find a unit 4x4 minor directly on real coordinates, with the mass row.
rows = sorted({tuple(w >> j & 1 for w in words) for j in range(81)})


def det(matrix):
    ans = 0
    for perm in permutations(range(4)):
        x = (-1)**sum(i > j for a, i in enumerate(perm) for j in perm[a+1:])
        for i, j in enumerate(perm):
            x *= matrix[i][j]
        ans += x
    return ans


assert any(abs(det(((1,)*4,) + triple)) == 1 for triple in combinations(rows, 3))
print('28 compatible states, four forced hub states, unit minor')
