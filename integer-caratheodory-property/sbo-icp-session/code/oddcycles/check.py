"""Supplementary exact checks for the hand proof in Section 8."""
from fractions import Fraction
from itertools import permutations, product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def switches():
    # 0,1 versus 2,3, with zero or one symbol ignored. Complete
    # to two disjoint bases of the same size with private elements.
    cases = 0
    for ignored in (set(), {0}, {1}, {2}, {3}):
        a, b = {0, 1} - ignored, {2, 3} - ignored
        for r in range(2, 8):
            left = a | set(range(4, 4+r-len(a)))
            right = b | set(range(20, 20+r-len(b)))
            for perm in permutations(sorted(right)):
                bij = dict(zip(sorted(left), perm))
                cross = [x for x in a if bij[x] in b]
                if cross:
                    out = {min(cross)}
                else:
                    out = {min(a), next(x for x in left if bij[x] in b)}
                inc = {bij[x] for x in out}
                x, y = (left-out) | inc, (right-inc) | out
                assert len(x) == len(y) == r and x | y == left | right
                e = (x & (a | b)) | (ignored & {0, 1})
                f = (y & (a | b)) | (ignored & {2, 3})
                assert len(e) == len(f) == 2 and e | f == set(range(4))
                assert len(e & {0, 1}) == 1
                cases += 1
    print("orderings with up to one ignored label", cases)


def determinant(edges, mass):
    # Drop one degree row if including mass. Fraction elimination.
    n = len(edges)
    rows = [[Fraction(int(i in e)) for e in edges] for i in range(n)]
    if mass:
        rows[0] = [Fraction(1)] * n
    sign = 1
    for i in range(n):
        k = next(k for k in range(i, n) if rows[k][i])
        if i != k:
            rows[i], rows[k] = rows[k], rows[i]
            sign *= -1
        for j in range(i+1, n):
            if rows[j][i]:
                t = rows[j][i] / rows[i][i]
                rows[j] = [a-t*b for a, b in zip(rows[j], rows[i])]
    return sign * prod(rows[i][i] for i in range(n))


def parity():
    total = 0
    for c in range(1, 5):
        for lengths in product((3, 5, 7), repeat=c):
            edges = []
            for n in lengths:
                k = len(edges)
                edges.extend((k+i, k+(i+1) % n) for i in range(n))
            assert abs(determinant(edges, False)) == 2**c
            assert abs(determinant(edges, True)) == 2**(c-1)
            total += 1
    print("cycle systems with and without mass", total)


def boxes():
    # At zero joining weights, w_yz > (U_y+U_z)/2. Any row
    # claiming yz needs twice its two entries to exceed U_y+U_z.
    # Check every ternary box even allowing the rows to choose freely.
    tests = possible = 0
    for v in product(range(3), repeat=9):
        col = [sum(v[i::3]) for i in range(3)]
        claims = []
        for j in range(3):
            k = (j+1) % 3
            claims.append([i for i in range(3) if
                           2*(v[3*i+j]+v[3*i+k]) > col[j]+col[k]])
        assert all(len(a) <= 1 for a in claims)
        possible += len(set().union(*claims)) == 3
        tests += 1
    assert possible == 0
    print("ternary 3 by 3 boxes", tests, "survivors", possible)


def movement():
    cases = 0
    for n in range(3, 20, 2):
        for j in range(n):
            # Solve by propagation from a guessed first edge.
            # The right-hand side is a loss of two units at vertex j.
            rhs = [-2*int(i == j) for i in range(n)]
            solutions = []
            for first in range(-2, 3):
                w = [first]
                for i in range(1, n):
                    w.append(rhs[i]-w[-1])
                if w[0]+w[-1] == rhs[0]:
                    solutions.append(w)
            w, = solutions
            assert set(w) == {-1, 1} and w[j-1] == w[j] == -1
            cases += 1
    print("odd-cycle directions through length 19", cases)


def example():
    # Three labelled root arcs, one return arc, then two of each.
    counts = []
    for roots in (3, 2):
        feasible = [0, 0]
        for x in product(range(2), repeat=6):
            if sum(x[:4]) != 2 or sum(x[4:]) != 1:
                continue
            if not 0 < sum(x[:roots]) < roots:
                continue
            feasible[0] += 1
            feasible[1] += sum(x[:roots]) == roots-sum(x[:roots]) == 1
        counts.append(feasible)
    assert counts == [[12, 0], [8, 8]]
    print("branching example ordered packings (ordinary, restricted)", counts)


if __name__ == "__main__":
    switches()
    parity()
    movement()
    boxes()
    example()
