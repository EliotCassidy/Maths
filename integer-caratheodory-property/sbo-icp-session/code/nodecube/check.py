"""Finite checks for Theorems 15 and 16. Standard library only."""
from itertools import combinations, permutations, product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(s, k):
    return [frozenset(c) for c in combinations(sorted(s), k)]


def strong(bases):
    for a, b in combinations(bases, 2):
        def works(order):
            pairs = list(zip(sorted(a - b), order))
            return all((a & b) | frozenset(t) in bases for t in product(*pairs))
        if not any(map(works, permutations(b - a))):
            return False
    return True


def cubes():
    # The only alternating patterns on a three-cube force M(K4).
    all3 = set(subsets(range(6), 3))
    for parity in [0, 1]:
        missing = {frozenset(2*i + bit for i, bit in enumerate(z))
                   for z in product(range(2), repeat=3) if sum(z) % 2 == parity}
        bases = all3 - missing
        assert all(any(len(v & h) == 2 for h in missing) for v in bases)
        assert not strong(bases)
        trans = [v for v in bases if len({i//2 for i in v}) == 3]
        assert len(trans) == 4 and all(sum(e in v for v in trans) == 2 for e in range(6))
        assert not any(v.isdisjoint(u) for v, u in combinations(trans, 2))
    # Check every pattern of forbidden/allowed vertices on a three-cube.
    edges = [(i, j) for i, j in combinations(range(8), 2) if (i ^ j).bit_count() == 1]
    patterns = []
    for z in product(range(2), repeat=8):
        if any(z[i] == z[j] == 0 for i, j in edges):
            continue
        if all(sum(z[j ^ (1 << d)] for d in range(3)) <= 1 for j in range(8) if z[j]):
            patterns.append(z)
    assert len(patterns) == 2
    assert all(all(z[i] != z[j] for i, j in edges) for z in patterns)
    # Even central size. Check the three-flip conclusions for counts
    # a=3,4,5 (larger counts dominate 5) and every vector of changes.
    for a in range(3, 6):
        for delta in product((-1, 0, 1), repeat=3):
            triple = a + sum(delta)
            doubles = [triple - d for d in delta]
            if min(doubles) >= 2:  # complements forbidden on even parity
                continue
            if triple >= 2 and max(doubles) >= 2:  # adjacent complements
                continue
            assert a == 3 and delta.count(-1) >= 2 and max(delta) <= 0
    # Once distance two preserves status, each set adjacent to both
    # diagonal corners is supported on the four varying points plus I.
    for r in range(4, 9):
        I = frozenset(range(r - 2))
        a = I | {r-2, r-1}
        b = I | {r, r+1}
        near = [v for v in subsets(range(2*r+1), r) if len(v-a) == len(v-b) == 1]
        assert len(near) == 4 and all(I <= v <= a|b for v in near)
    print("cube parity controls 2, odd patterns 2, even switch vectors 81")


def p7():
    E = set(range(7))
    lines = [frozenset(map(int, row)) for row in "014 025 135 126 346".split()]
    bases = set(subsets(E, 3)) - set(lines)
    assert strong(bases)
    checks = 0
    for line in lines:
        T = E - line
        missed = [v for v in bases if not v & line]
        for u, v in product(missed, repeat=2):
            def valid(p, a):
                b = T - a
                bounds = [(a, 1), (b, 1), (T | {p}, 2)]
                if any(len(w & S) - d not in (0, 1) for w in (u, v) for S, d in bounds):
                    return False
                cell = {w for w in subsets(E, 3) if w != line and
                        all(len(w & S) <= d for S, d in bounds)}
                if not cell <= bases:
                    return False
                assert all(w in cell for w in bases if len(w & line) == 2)
                assert strong(cell)
                return True
            assert any(valid(p, a) for p in line for j in range(1, 4) for a in subsets(T, j))
            checks += 1
    print("P7 ordered line and trace pairs", checks)


def planar():
    # Integer mesh of the two-axis region. Units s=6. Allow every triple
    # of nonnegative thresholds satisfied on the entire limiting slice.
    checked = 0
    s = 6
    for b in range(3, 10):
        for e, f in product(range(1, s), repeat=2):
            if e + f > s:
                continue
            H, K = b*s - e, b*s - f
            # t is b times the total, so the two axis intercepts occur.
            for t in range(max(H, K), b*s + 1):
                # scale weights by b
                lo, hi = b*t - b*K, b*H - (b-1)*t
                assert 0 <= lo <= hi <= t
                for a, d, c in product(range(lo+1), range(t-hi+1), range(t+1)):
                    x = max(a+d, c)
                    u = max(a, b*x-b*K)
                    v = x-u
                    assert u >= a and v >= d and x <= t
                    assert b*u+(b-1)*v <= b*H and (b-1)*u+b*v <= b*K
                    rows = [(1, 0)] * (u == a) + [(0, 1)] * (v == d) + [(1, 1)] * (x == c)
                    if (b-1)*u+b*v == b*K:
                        rows.append((b-1, b))
                    assert any(abs(i*l-j*k) == 1 for (i,j),(k,l) in combinations(rows, 2))
                    checked += 1
    print("planar mesh", checked)


def padding():
    # Rebuild free coextensions by their bases, separately from rank formula.
    ground = set(range(4))
    old = set(subsets({0, 1}, 1))
    old = {a | {2} for a in old}  # rank two, parallel pair, coloop and loop
    def free(B, e):
        return B | {(v - {j}) | {e} for v in B for j in v}
    B = old
    for e in range(4, 8):
        dual = {frozenset(ground - w) for w in B}
        ground.add(e)
        B = {frozenset(ground - w) for w in free(dual, e)}
    for e in range(8, 12):
        ground.add(e)
        B = free(B, e)
    ranks = {}
    for j in range(13):
        for S in subsets(ground, j):
            h = max(len(S & w) for w in B)
            assert h == min(6, j, 4 + len(S & set(range(8, 12))) + max(len(S & w) for w in old))
            if 0 < j < 12:
                assert 2*h > j
            ranks[S] = h
    assert all(h + ranks[frozenset(ground - S)] - 6 >= min(4, len(S), 12-len(S))
               for S, h in ranks.items())
    assert {w - set(range(4,8)) for w in B if set(range(4,8)) <= w and max(w) < 8} == old
    print("padded ranks and cuts", len(ranks))


def r14():
    # All rank rows by downward propagation from transversal bases.
    def trans(t):
        B = {0}
        for mask in t:
            B = {u | (1 << e) for u in B for e in range(14) if (mask & ~u) >> e & 1}
        return B
    path = Path(__file__).resolve().parents[1] / "convt/instances/r14.json"
    counts = []
    for row in json.loads(path.read_text()):
        B, P = trans(row['T1']), trans(row['T2'])
        w, k = row["w"], row["k"]
        assert row['T2'] == [129 << i for i in range(7)]
        assert all(w[i] + w[i+7] == k and 0 < w[i] < k for i in range(7))
        R = range(1 << 14)
        # r(S) = max_B |B intersect S|, using the independent-set table.
        rank = [7 if a in B else -1 for a in R]
        for a in reversed(R):
            if rank[a] == a.bit_count():
                for j in range(14):
                    if a >> j & 1:
                        rank[a ^ (1 << j)] = rank[a] - 1
        for a in R:
            if rank[a] < 0:
                rank[a] = max(rank[a ^ (1 << j)] for j in range(14) if a >> j & 1)
        slack = [rank[a]*k - sum(w[j] for j in range(14) if a >> j & 1) for a in R]
        assert min(slack) >= 0
        for v in B & P:
            literal = min(w[j] if v >> j & 1 else k-w[j] for j in range(14))
            heights = [rank[a] - (v & a).bit_count() for a in R]
            one = min(literal, min(slack[a] for a in R if heights[a] == 1))
            assert one > 0 and any(slack[a] < one*heights[a] for a in R)
        counts.append(len(B & P))
    assert len(counts) == 8 and min(counts) > 0
    print("R14 all blocked, common bases", counts)


if __name__ == "__main__":
    cubes()
    p7()
    planar()
    padding()
    r14()
