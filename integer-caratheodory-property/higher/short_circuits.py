"""Finite steps for short_circuits.md. Uses integer elimination only."""
from itertools import combinations, permutations, product

from seven import dot, rank, restrict

A = (-3, -2, 1, 1, 1, 2)
B = (-3, -1, -1, 1, 2, 2)
C = (-2, -1, -1, 1, 1, 2)
D = (0, 1, 1, 1, 1, 0, -2, -2)


def det(a, b, c):
    return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))


def spatial_rows(*relations):
    n = len(relations[0])
    return [x for x in product((0, 1), repeat=n)
            if not x[0] and any(x) and all(not dot(x, r) for r in relations)]


def normal_forms():
    # Order A0, L1,L2, M1,M2, B0, U,V, X,Y. The third relation is
    # M + 2 B0 - 2 U = X + Y or 3 X - Y, up to two interchanges.
    for a, b in ((-1, -1), (-3, 1), (1, -3)):
        for u, v in ((-2, 0), (0, -2)):
            yield (0, 0, 0, 1, 1, 2, u, v, a, b)


def classify(p, j):
    c = C + (0,)*(2+p)
    d = D + (0,)*p
    rows = spatial_rows(c, d)
    feasible = survivors = 0
    for pattern in (A, B, C):
        for w in set(permutations(pattern+(0,)*p)):
            if not all(w[-p:]) or w[-p-1] == w[-p-2]:
                continue
            it = iter(w)
            e = tuple(0 if k in (0, j) else next(it) for k in range(8+p))
            if rank(x for x in rows if not dot(x, e)) < 4+p:
                continue
            feasible += 1
            G = list(zip(c, d, e))
            if any(sum(det(a, b, z) != 0 for z in G) > 6 for a, b in combinations(G, 2)):
                continue
            survivors += 1
            assert p == 2 and any(rank([c, d, e, f]) == 3 for f in normal_forms())
    print("p, dropped odd index, feasible, survivors", p, j, feasible, survivors)
    return survivors


def seven_circuit(Y):
    # A circuit of size seven has rank six and all six-subsets independent.
    W = list(dict.fromkeys(zip(*Y)))
    for S in combinations(range(len(W)), 7):
        V = [(1,) + W[i] for i in S]
        if rank(V) == 6 and all(rank(restrict(V, J)) == 6
                                for J in combinations(range(7), 6)):
            return True
    return False


def asymmetric_case():
    c = C + (0,)*4
    d = D + (0,)*2
    e = (0, 0, 0, 1, 1, 2, -2, 0, -3, 1)
    rows = spatial_rows(c, d, e)
    bases = splits = 0
    for X in combinations(rows, 6):
        if rank(X) < 6:
            continue
        bases += 1
        sums = [sum(x[i] for i in (3, 4, 8, 9)) for x in X]
        assert all(t % 2 == 0 for t in sums)
        for u in product((0, 1), repeat=6):
            v = tuple(t//2-a for t, a in zip(sums, u))
            if not set(v) <= {0, 1}:
                continue
            splits += 1
            assert seven_circuit([x+(a, b) for x, a, b in zip(X, u, v)])
    print("asymmetric row bases, ordered splits", bases, splits)
    assert bases and splits


if __name__ == "__main__":
    assert [classify(p, j) for p in (1, 2) for j in (1, 3)] == [0, 0, 8, 4]
    asymmetric_case()
    print("All checks passed.")
