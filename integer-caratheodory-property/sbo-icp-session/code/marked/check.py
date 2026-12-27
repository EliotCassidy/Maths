"""Exact checks for the marked-element criterion, with no numerical libraries."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ngam"))
from mlib import affdim, components, rank_table

if not __debug__:
    raise RuntimeError("Enable assertions")


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y - 1) & x


def encode(labels):
    return sum(1 << i for i in labels)


def load():
    for name, (n, r, T, *data) in json.loads((HERE / "seeds.json").read_text()).items():
        matroids = []
        for k, H, c, d in data:
            B = {
                b
                for b in range(1 << n)
                if b.bit_count() == r and all((b & a).bit_count() <= v for a, v in H)
            }
            assert len(B) == k
            matroids.append((B, H, encode(c), encode(d)))
        yield name, n, T, matroids


def verify_sides(n, B, H, c, d, stream):
    # Exchange and SBO on the whole list are checked separately by sbo.cpp.
    F = (1 << n) - 1
    assert components(n, sorted(B)) == 1
    rank = rank_table(n, list(B))
    assert all(rank[a] == v for a, v in H)
    cyclic = {
        a for a in range(1, F) if all(rank[a ^ u] == rank[a] + int(not a & u) for u in bits(F))
    }
    assert cyclic == {a for a, v in H}
    assert c & d == 0 and rank[c] == c.bit_count() and rank[c | d] == rank[c] + 3 == rank[F]
    assert all(rank[c | u | v] == rank[c] + 2 for u, v in combinations(bits(d), 2))
    lines = {
        sum(z for z in bits(d) if rank[c | u | v | z] == rank[c] + 2)
        for u, v in combinations(bits(d), 2)
    }
    assert sum(a.bit_count() - 2 for a in lines) > d.bit_count() - 3
    # Look at all nontrivial cuts in one orientation. A level is a product
    # exactly when its cardinality is the product of its projection sizes.
    need = set()
    for S in range(1, 1 << (n - 1)):
        if not 2 <= S.bit_count() <= n - 2:
            continue
        levels = defaultdict(list)
        for b in B:
            levels[(b & S).bit_count()].append(b)
        products = {
            k
            for k, L in levels.items()
            if len({b & S for b in L}) * len({b & ~S for b in L}) == len(L)
        }
        assert len(products) < len(levels)
        need.update((S, k) for k in products if min(levels) < k < max(levels))
    count = int(next(stream))
    assert len(need) == count
    for _ in range(count):
        S, k, side, a, b = map(int, next(stream).split())
        need.remove((S, k))
        assert side in (0, 1)

        def inside(v):
            return v in B and ((v & S).bit_count() - k) * (1 if side else -1) >= 0

        assert inside(a) and inside(b)
        left = tuple(bits(a & ~b))
        for order in permutations(bits(b & ~a)):
            # An ordering works iff every transversal is a base of the half.
            assert any(not inside((a & b) | sum(z)) for z in product(*zip(left, order)))
    assert not need
    return count


def long_edges(Q, rows):
    # A segment is an edge iff the minimal face of its midpoint has
    # exactly these two vertices. Tight boxes fix all unchanged coordinates.
    R = sorted(Q)
    tight = [sum(1 << i for i, (S, k) in enumerate(rows) if (b & S).bit_count() == k) for b in R]
    for i, j in combinations(range(len(R)), 2):
        a, b = R[i], R[j]
        change = a ^ b
        if change.bit_count() == 2:
            continue
        common = tight[i] & tight[j]
        # With the total equation there must be at least |change|-2 further rows.
        if common.bit_count() < change.bit_count() - 2:
            continue
        if not any(
            (v ^ a) & ~change == 0 and v != a and v != b and common & ~u == 0
            for v, u in zip(R, tight)
        ):
            yield a & ~b, b & ~a


def conditional(P, B):
    # Direct basis exchange test. The greedy rank table is then exact.
    assert B
    for a, b in permutations(B, 2):
        for u in bits(a & ~b):
            assert any((a ^ u ^ v) in B for v in bits(b & ~a))
    return {C: max((C & v).bit_count() for v in B) for C in subsets(P)}


def states(n, Q, T):
    P = ((1 << n) - 1) ^ T
    return {s: conditional(P, {b & ~T for b in Q if b & T == s}) for s in subsets(T)}


def triangle(R, T):
    count = Counter()
    for C in R[0]:
        h = [R[i][C] + R[T ^ i][C] for i in bits(T)]
        assert max(h) - min(h) <= 1
        count[tuple(v - min(h) for v in h)] += 1
    return dict(count)


def five(R, T, Q):
    # For singletons/pairs the rank loss after subtracting affine terms
    # is the indicator of the internal edges of one class, or a matching.
    ds = defaultdict(list)
    singles = defaultdict(list)
    for C, r in R[0].items():
        row = {i | j: R[i][C] + R[j][C] - r - R[i | j][C] for i, j in combinations(bits(T), 2)}
        assert set(row.values()) <= {0, 1}
        loss = frozenset(e for e, v in row.items() if v)
        if len(loss) == 2:
            a, b = loss
            assert a ^ b == T
            assert all(R[i][C] == r for i in bits(T))
            ds[loss].append(C)
        else:
            U = 0
            for e in loss:
                U |= e
            assert all((e in loss) == (e & U == e) for e in row)
            if len(loss) == 1:
                singles[next(iter(loss))].append(C)
    for match, sets in ds.items():
        for e, rows in singles.items():
            if e not in match:
                assert all(a & b not in (a, b) for a in sets for b in rows)
    # Loss rows use caps r_empty(C)-x(C). The sum of two different
    # caps can exclude simultaneous effectiveness by a linear test.
    if len(ds) == 3:

        def incompatible(X, Y):
            return all(
                R[0][C] + R[0][D] - (v & C).bit_count() - (v & D).bit_count()
                >= 2 * ((v & T).bit_count() - 1)
                for v in Q
                if (v & T).bit_count() in (1, 2)
                for C in ds[X]
                for D in ds[Y]
            )

        assert any(incompatible(X, Y) for X, Y in combinations(ds, 2))
    return len(ds)


def controls():
    n, k, *L = map(int, (HERE.parent / "peel2/k4.in").read_text().split())
    K = set(L[:k]) & set(L[k + 1 :])
    assert K == {14, 21, 35, 56}
    ten = {b | ((31 ^ b) << 5) for b in (0, 4, 7, 9, 10, 15, 18, 19, 21, 25)}
    for m, Q in ((n, K), (10, ten)):
        for t in (3, 4):
            for labels in combinations(range(m), t):
                assert len({b & encode(labels) for b in Q}) < (1 << t)
    print("Both controls fail the full-state hypothesis.")


def main():
    controls()
    with (HERE / "halves.txt").open() as stream:
        for name, n, T, sides in load():
            splits = [verify_sides(n, *M, stream) for M in sides]
            Q = sides[0][0] & sides[1][0]
            assert affdim(sorted(Q), n) == n - 1
            rows = sorted({tuple(row) for _, H, _, _ in sides for row in H})
            edges = list(long_edges(Q, rows))
            tau = min(t.bit_count() for t in range(1 << n) if all(t & (a | b) for a, b in edges))
            print(name, n, len(Q), splits, "long", len(edges), "minimum hit", tau, flush=True)
            if not T:
                assert tau == 9
                # Every pair of positions occurs as an elementary exchange.
                for u, v in combinations(bits((1 << n) - 1), 2):
                    assert any(b & u and not b & v and (b ^ u ^ v) in Q for b in Q)
                # No other nonconstant subset count changes by at most
                # one on all edges, even before simultaneous rounding.
                for S in range(1, 1 << (n - 1)):
                    if 2 <= S.bit_count() <= n - 2:
                        assert any(
                            abs((a & S).bit_count() - (b & S).bit_count()) > 1 for a, b in edges
                        )
                continue
            assert tau == T.bit_count()
            assert all(
                T & (a | b) and abs((T & a).bit_count() - (T & b).bit_count()) <= 1
                for a, b in edges
            )
            R = states(n, Q, T)
            if tau == 3:
                print(triangle(R, T), flush=True)
            else:
                assert tau == 4
                dual = {((1 << n) - 1) ^ b for b in Q}
                print(
                    "matching types", five(R, T, Q), five(states(n, dual, T), T, dual), flush=True
                )
        assert not stream.read().strip()


if __name__ == "__main__":
    if sys.argv[1:] == ["--bases"]:
        for name, n, T, sides in load():
            for B, H, c, d in sides:
                print(n, len(B), *sorted(B))
    else:
        main()
