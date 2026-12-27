"""Find and check a saturated decomposition by adaptive coordinate states."""

from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "marked"))
from check import load
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")

name, n, _, sides = list(load())[-1]
assert name == "G"
Q = sides[0][0] & sides[1][0]
bounds = dict(row for _, H, _, _ in sides for row in H)
assert len(bounds) == 55
all_bits = (1 << n) - 1
# Each coordinate and its complement expressed as rank slacks.
box = {**{1 << j: 1 for j in range(n)}, **{all_bits ^ (1 << j): 6 for j in range(n)}}
rows = {**bounds, **box}


def slacks(k, w):
    return {S: k * h - sum(v for i, v in enumerate(w) if S >> i & 1) for S, h in rows.items()}


values = {b: {S: h - (S & b).bit_count() for S, h in rows.items()} for b in Q}


def remove(k, w, pieces):
    assert all(v in Q and t > 0 for v, t in pieces)
    K = k - sum(t for v, t in pieces)
    W = tuple(x - sum(t * ((v >> i) & 1) for v, t in pieces) for i, x in enumerate(w))
    assert K >= 0 and sum(W) == 6 * K and min(slacks(K, W).values()) >= 0
    return K, W


def step(k, w):
    # Direct enumeration for this exact input, independent of the C++ cover.
    s = slacks(k, w)
    V = sorted(b for b, g in values.items() if all(g[h] <= x for h, x in s.items()))
    if len(V) == 1:
        return None, None, [(V[0], k)]
    for f in sorted(box, key=s.get):
        m = s[f]
        if not 0 < m < k:
            continue
        eligible = [b for b in V if values[b][f]]
        for b in eligible:
            if all(m * g <= s[h] for h, g in values[b].items()):
                return f, None, [(b, m)]
        for a, b in combinations(eligible, 2):
            u, v = values[a], values[b]
            for h, x in s.items():
                if abs(u[h] - v[h]) != 1:
                    continue
                t = (x - m * v[h]) * (u[h] - v[h])
                if 0 < t < m and all(t * u[d] + (m - t) * v[d] <= s[d] for d in s):
                    return f, h, [(a, t), (b, m - t)]
    raise AssertionError("no move")


def solve(k, w):
    ans = []
    while k:
        f, h, pieces = step(k, w)
        print(k, f, h, pieces)
        k, w = remove(k, w, pieces)
        ans.extend(pieces)
    return ans


def main():
    k = 54
    w = (50, 20, 37, 14, 39, 26, 28, 28, 0, 54, 28, 0, 0)
    s = slacks(k, w)
    assert sum(w) == 6 * k and min(s.values()) == 0
    assert min(x for i, x in s.items() if i in box and x > 0) == s[1] == 4
    assert all(x > 4 for i, x in s.items() if i in box and i != 1 and x > 0)
    assert [s[h] for h in (7, 1625, 543, 1601, 5727)] == [1, 3, 2, 2, 0]
    V = [b for b, g in values.items() if g[1] and all(x == 0 or s[h] for h, x in g.items())]
    assert len(V) == 20
    for b in V:
        g = values[b]
        assert g[7] + g[1625] == g[543] + g[1601] == 1
    remove(k, w, [(622, 2), (1638, 1), (1642, 1)])
    ans = solve(k, w)
    assert remove(k, w, ans) == (0, (0,) * n)
    assert saturated([v for v, t in ans], n) == (True, 1)
    print("degree", k, "support", len(ans), "index 1")


if __name__ == "__main__":
    main()
