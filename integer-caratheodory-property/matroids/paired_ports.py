"""Exact checks for the two-demand argument and the paired-port reduction."""
from collections import Counter
from itertools import combinations, permutations, product
from rank_three_check import families, pasch

if not __debug__:
    raise RuntimeError("Enable assertions")


def two_counts():
    # When a decreasing segment has no coordinate step of length one
    # it is the large diagonal. Check the boundary with exact products.
    points = list(product(range(3), repeat=2))
    examined = 0
    for selection in range(1, 1 << len(points)):
        P = [p for i, p in enumerate(points) if selection >> i & 1]
        if (2, 0) in P and (0, 2) in P and not any(min(p) for p in P):
            continue
        for (x, y), (a, b) in combinations(P, 2):
            if a <= x or b >= y:
                continue
            def side(u, v):
                return (a-x)*(v-y)+(y-b)*(u-x)
            if any(side(*p) > 0 for p in P):
                continue
            if any(x < u < a and side(u, v) == 0 for u, v in P):
                continue
            assert a-x == 1 or y-b == 1
            examined += 1
    print("Consecutive decreasing upper segments", examined)


def contracted_pairs():
    # The first two colors use labels 0,1. The next two introduce at
    # most two more labels, and the witness z can add one further label.
    colors = list(product(range(4), repeat=2))
    def compatible(u, v):
        return u[0] != v[0] and u[1] != v[1]
    first = ((0, 0), (1, 1))
    count = exceptional = 0
    for b, c in permutations(colors, 2):
        if not compatible(b, c):
            continue
        count += 1
        if any(compatible(x, y) for x in first for y in (b, c)):
            continue
        exceptional += 1
        for z in product(range(5), repeat=2):
            assert any(compatible(x, z) for x in (*first, b, c))
    print("Ordered color pairs and pairs requiring the witness", count, exceptional)


def omitted_center():
    # Two partitions into arms and two outside points. Check the
    # no-perfect-matching count for small sizes as a regression test.
    tests = hard = 0
    for n in range(8, 12):
        points = set(range(n-1))  # omit the common center
        for size in range(2, n-4):
            X = set(range(size))
            Y = set(range(size, n-3))
            for outside in combinations(points, 2):
                U = points.difference(outside)
                for k in range(2, len(U)-1):
                    for left in combinations(U, k):
                        tests += 1
                        A, B = set(left), U.difference(left)
                        if (X & A and Y & B) or (X & B and Y & A):
                            continue
                        hard += 1
                        if not (X <= set(outside) or Y <= set(outside)):
                            a, b, c, d = A, B, X, Y
                        else:
                            a, b, c, d = X, Y, A, B
                        if not a.isdisjoint(c | d):
                            a, b = b, a
                        assert a == points.difference(c | d)
                        assert sum(y in b or z in b for x, y, z in product(a, c, d)) >= 6
    print("Pairs of arm partitions and cases without a perfect matching", tests, hard)


def dense():
    # Simple rank-three line families on seven points, with at least
    # two long lines per point and no four-line obstruction.
    candidates = [i for i in range(128) if 3 <= i.bit_count() <= 6]
    for F in families(candidates):
        if all(sum(x >> j & 1 for x in F) >= 2 for j in range(7)) and not pasch(F):
            assert all(x.bit_count() == 3 for x in F)
            yield F


def representatives(models):
    # The five common points can be permuted simultaneously and the
    # endpoints of each complementary pair can be interchanged.
    unseen = set(models)
    for F in models:
        if F not in unseen:
            continue
        yield F
        for common in permutations(range(5)):
            for pair in [(5, 6), (6, 5)]:
                image = tuple(sorted(sum(1 << j for i, j in enumerate(common+pair)
                                         if x >> i & 1) for x in F))
                unseen.discard(image)
    assert not unseen


def qualifying_pair(rows, demands, order):
    # U misses some demands. Add copies of V so the largest missed
    # demand is tight. Every such demand must gain exactly one per copy.
    for u, v in permutations(rows, 2):
        if any(not x and y != 1 for x, y in zip(u, v)):
            continue
        if all(order[i] <= order[j ^ 1]
               for x, i in zip(u, demands) if not x
               for y, j in zip(v, demands) if not y):
            return True
    return False


def paired():
    models = list(dense())
    reps = list(representatives(models))
    assert len(models) == 420 and len(reps) == 4
    vertices = [(c | (1 << a), c | (1 << b)) for c in range(32) if c.bit_count() == 2
                for a, b in product((5, 6), repeat=2)]
    # Rank order of the four excesses. Each pair has a fixed common sum.
    orders = [(x, 3-x, y, 3-y) for x, y in permutations(range(4), 2) if x+y != 3]
    assert len(orders) == 8
    counts = Counter()
    for F in reps:
        for G in models:
            bases = [(a, b) for a, b in vertices if a not in F and b not in G]
            # Test inclusion of each of the five common points or any
            # one of the four private endpoints.
            for side, point in [(0, i) for i in range(7)]+[(1, 5), (1, 6)]:
                eligible = [v for v in bases if v[side] >> point & 1]
                # All triples with one private point are tested, including
                # noncritical ones. Lines always met do not affect the test.
                lines = [(j, x) for j, H in enumerate((F, G)) for x in H if x >> 5 in (1, 2)]
                demands = [2*j+(x >> 6) for j, x in lines]
                rows = [tuple((v[j] & x).bit_count() for j, x in lines) for v in eligible]
                if any(all(u) for u in rows):
                    counts[1] += 1
                    continue
                assert all(qualifying_pair(rows, demands, order) for order in orders)
                counts[2] += 1
    assert sum(counts.values()) == len(reps)*len(models)*9
    print("Seven-point systems and first-side representatives", len(models), len(reps))
    print("Tests passing with one choice or using two", counts[1], counts[2])


if __name__ == "__main__":
    two_counts()
    contracted_pairs()
    omitted_center()
    paired()
