"""A degree-20 IDP obstruction and a test of every binary coordinate chart."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd

from six import det, dot
from seven import rank

if not __debug__:
    raise RuntimeError("Enable assertions")

V = tuple((1,) + tuple((i >> j) & 1 for j in range(5))
          for i in (0, 4, 7, 9, 10, 15, 18, 19, 21, 25))
b = (20, 12, 11, 8, 8, 8)


def total(columns, coeff):
    return tuple(dot(x, coeff) for x in zip(*columns))


def numerators(B, y):
    return tuple(det(B[:i]+(y,)+B[i+1:]) for i in range(6))


def cone_check():
    assert total(V, (0, 1, 3, 4, 4, 0, 3, 1, 4, 0)) == b
    points = set()
    count = 0
    for B in combinations(V, 6):
        d = det(B)
        if not d:
            continue
        count += 1
        assert any(t % d or t*d < 0 for t in numerators(B, b))
        # Residues in the half-open fundamental parallelepiped.
        q = abs(d)
        residues = {(0,)*6}
        for i in range(6):
            e = tuple(int(i == j) for j in range(6))
            a = numerators(B, e)
            residues = {tuple((u+t*v) % q for u, v in zip(z, a))
                        for z in residues for t in range(q)}
        assert len(residues) == q
        for z in residues:
            y = total(B, z)
            assert all(t % q == 0 for t in y)
            points.add(tuple(t//q for t in y))
    sums = {total(cols, (1,)*k) for k in range(1, 6)
            for cols in combinations_with_replacement(V, k)}
    assert points - {(0,)*6} <= sums
    print("Bases excluding target, distinct nonzero remainders", count, len(points)-1)


def forbidden_facet(W):
    for F in combinations(W, 5):
        values = [det(F+(v,)) for v in W]
        if min(values) < 0 < max(values):
            continue
        normal = tuple(det(F+(tuple(int(j == i) for j in range(6)),)) for i in range(6))
        if max(map(abs, normal[1:])) > gcd(*normal[1:]):
            return True
    return False


def charts():
    B = next(B for B in combinations(V, 6) if det(B))
    forms = set()
    for f in product((0, 1), repeat=6):
        values = tuple(dot(numerators(B, v), f) for v in V)
        if values[0] == 0 and any(values) and set(values) <= {0, det(B)}:
            forms.add(tuple(a//det(B) for a in values))
    count = 0
    for X in combinations(sorted(forms), 5):
        if rank(X) != 5:
            continue
        W = tuple(zip((1,)*len(V), *X))
        assert forbidden_facet(W)
        count += 1
    assert count > 0
    print("Binary forms up to complement, charts excluded", len(forms), count)


if __name__ == "__main__":
    cone_check()
    charts()
