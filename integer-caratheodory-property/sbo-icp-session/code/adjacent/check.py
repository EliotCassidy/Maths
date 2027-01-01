"""Checks for adjacent_REPORT.md.  Integers only.  Vectors are coefficients (z1, z2, w); w=(0;0,1).
A slack has charges (c1, c2, f) with c1,c2>=0, |c1-c2|<=1, |f|<=1.  Supplementary to the hand proof."""
from itertools import product

N = 14
S = [(a, b, f) for a in range(N) for b in range(N) if abs(a - b) <= 1 for f in (-1, 0, 1)]
dot = lambda c, v: sum(x * y for x, y in zip(c, v))
add = lambda *v: tuple(map(sum, zip(*v)))
mul = lambda k, v: tuple(k * x for x in v)
Z1, Z2, W, U = (1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 1, 0)
# least value at the demand of a slack with charges c
low = lambda c: max(4, 3 * min(c[:2]) + (c[0] != c[1] and min(c[:2]) > 0)) if any(c) else 0
neg = lambda D, T=S: {c for c in T if dot(c, D) < 0}


def rounding(D):
    for c in S:
        assert -2 <= dot(c, D) <= low(c) + 2, (D, c)


# ranges and blocking charges
for D in [(0, 1, 0), (0, 2, 0), (1, 1, 0), (1, 2, 0), (2, 1, 0), (-1, 2, 0)]: rounding(D)
pure = {(0, 0, -1)}
for D in [(1, 1, 1), (1, 2, 1), (2, 1, 1)]: rounding(D); assert neg(D) == pure
assert neg((2, 2, 1)) == pure
for D in [(0, 2, 1), (0, 2, -2), (0, 1, 1), (0, 1, -2), (0, 0, 1), (0, 0, -2), (-1, 2, 1), (2, -1, 1)]: rounding(D)
off1 = [c for c in S if c[0] == 0]
off = [c for c in off1 if c[1] == 0]
assert neg((0, 2, 1), off1) == pure and neg((0, 2, -2), off1) == {(0, 0, 1)}
assert neg((0, 1, 1), off1) == pure and neg((0, 1, -2), off) == {(0, 0, 1)}
assert neg((0, 0, 1), off) == pure and neg((0, 0, -2), off) == {(0, 0, 1)}


def coords(v):  # (z1,z2,w) -> (d;x,y)
    return (v[0] + v[1], v[1], v[2])


R = 9
BOX = list(product(range(-R, R + 1), repeat=3))
form = lambda c, e: c[0] * e[0] + (c[1] - c[0]) * e[1] + c[2] * e[2]


def sweep(total, first, second):
    """no pair e1+e2=total with e1 passing all tests in first and e2 all tests in second"""
    total = coords(total)
    for e in BOX:
        if all(form(c, e) >= 0 for c in first):
            g = tuple(t - s for t, s in zip(total, e))
            if all(form(c, g) >= 0 for c in second): return False
    return True


tests = 0
M = lambda c: mul(-1, c)
# residue (0,1,1): points relative to A
Q, F, D = (-1, 0, 1), (0, 0, -1), (0, 1, 1)
assert add(mul(2, Q), F, mul(2, Z1), Z2) == D == add(Q, Z1, Z2)
blk = neg(add(mul(3, Z1), Z2, mul(-2, W)))
assert blk == {(0, 0, 1), (0, 1, 1)}
G = [c for c in S if c[0] == c[1] + 1 and dot(c, add(Q, mul(-1, F))) >= 0 and dot(c, (0, 0, 1)) >= 0]
assert set(G) == {(1, 0, 1), (2, 1, 1)}
P = [c for c in S if c[1] == c[0] + 1 and dot(c, add(F, mul(-1, Q))) >= 0 and dot(c, mul(-1, Q)) >= 0 and c[0] < 7]
for g, p, m in product(G, P, range(3)):
    tests += 1
    assert sweep(add(F, mul(-1, Q), mul(-m, Z2)), [(0, 0, 1), p, M(g)], [(0, 1, 1), p, M(g)])
# residue (0,0,1)
Pp, Q, Rr, D = (-1, 0, 0), (0, -1, 1), (-1, 0, -1), (0, 0, 1)
assert add(mul(2, Pp), Q, mul(2, Z1), Z2) == D == add(mul(2, Q), Rr, Z1, mul(2, Z2))
blk = neg(add(mul(2, Z1), Z2, Q, mul(-1, Pp)))
assert blk == {(0, 0, -1), (0, 1, -1)}
G1 = [c for c in S if c[0] == c[1] + 1 and dot(c, add(Pp, mul(-1, Q))) >= 0]
assert all(c[2] == -1 and dot(c, add(Pp, mul(-1, Q))) == 0 for c in G1)
G2 = [c for c in S if c[1] == c[0] + 1 and dot(c, add(Pp, mul(-1, Rr))) >= 0 and dot(c, add(Q, mul(-1, Rr))) >= 0]
assert all(c[2] == 1 and dot(c, add(Pp, mul(-1, Rr))) == 1 == dot(c, add(Q, mul(-1, Rr))) for c in G2)
for g1, g2, m in product(G1[:6], G2[:6], range(2)):
    if m and (g1[1] or g2[1] > 1): continue
    tests += 1
    tot = coords(add(Q, mul(-1, Pp), mul(-m, Z2)))
    for e in BOX:
        g = tuple(t - s for t, s in zip(tot, e))
        if form((0, 0, -1), e) < 0 or form((0, 1, -1), g) < 0 or form(g1, e) or form(g1, g): continue
        # g2 is one on the sum of the doubles: some split of it must leave both single sides nonnegative
        assert not any(i + form(g2, e) >= 0 and 1 - i + form(g2, g) >= 0 for i in (0, 1))
Mm = add(Rr, mul(-1, Z2))
assert add(mul(2, Q), Mm, Z1, mul(3, Z2)) == D
assert neg(add(Z1, mul(3, Z2), Mm, mul(-1, Q))) == {(0, 0, 1), (1, 0, 1)}
g1s = [c for c in G1 if 1 - c[1] >= 0]
g2s = [c for c in S if c[1] == c[0] + 1 and c[0] < 6]
for g1, g2, m in product(g1s, g2s, range(4)):
    if m * g1[1]: continue
    tests += 1
    assert sweep(add(Mm, mul(-1, Q), mul(m, Z2)), [(0, 0, 1), g1, M(g2)], [(1, 0, 1), g1, M(g2)])
# residue (2,2,1): points relative to O
D = (2, 2, 1)
A1, A2, Gg, Gp, Nn, H = Z1, Z2, add(U, W), add(mul(-1, U), W), U, (2, -1, 1)
assert add(mul(2, A1), Gg, Z1, Z2) == D == add(mul(2, A2), Gp, Z1, Z2) == add(mul(2, A1), W, mul(2, Z2)) == add(mul(2, Nn), H, mul(2, Z1), Z2)
assert add(Gg, Gp) == mul(2, W) and add(A1, A2, mul(-1, Z1), mul(-1, Z2)) == (0, 0, 0)
assert all(dot(c, add(H, mul(-1, Nn))) + c[1] - c[0] >= 0 for c in S if c[1] < c[0])
for c, j in product(S, range(1, N)):
    if c[0] >= j and c[1] >= j:
        assert dot(c, add(W, mul(-1, Z1))) - j < 0
        if c[1] - c[0] - j >= 0: assert j == 1 and dot(c, add(H, mul(-1, Z1))) - j < 0
print("charges below", N, "group differences in box", R, "sweeps", tests, "all contradictions confirmed")
