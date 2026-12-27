"""Check the two cyclic-flat certificates and the first three extension steps."""

from core import A, B, Q, components, mask, seps, affdim, basis
from mlib import principal


def chain(W, witnesses):
    n = 9
    for step in range(4):

        def rank(S):
            return max((S & b).bit_count() for b in W)

        assert components(n, list(W)) == 1 and not list(seps(n, W))
        for i, labels in enumerate(witnesses):
            F = mask(labels)
            assert F & 7 == 1 << i
            r = rank(F)
            for j in range(n):
                assert rank(F ^ (1 << j)) == r + int(not F & (1 << j))
        print("private core", n, rank((1 << n) - 1), len(W))
        yield W
        if step == 3:
            return
        p = n - 1 if step else 0
        q = 1 + step % 2
        line = mask([p, q])
        assert rank(line) == 2
        assert all(rank(line | 1 << j) == 3 for j in range(n) if j not in (p, q))
        old = W
        n, W = principal(n, W, line)
        W = set(W)
        assert {b for b in W if b < 1 << (n - 1)} == old


def test():
    left = chain(A, ["0467", "1578", "2367"])
    right = chain({511 ^ b for b in B}, ["03478", "13568", "23578"])
    for t, (U, Vdual) in enumerate(zip(left, right)):
        V = {((1 << (9 + t)) - 1) ^ b for b in Vdual}
        # Old global labels, then t new X and t new Y.
        fixed = ((1 << t) - 1) << (14 + t)

        def common(b):
            x = (b & 63) | (((b >> 14) & ((1 << t) - 1)) << 9)
            y = ((b >> 6) & 63) | ((b >> (14 + t)) << 9)
            terminals = ((b >> 12) & 3) << 6
            h, g = x.bit_count() - 2, y.bit_count() - (2 + t)
            return (
                b.bit_count() == 6 + t
                and h in (0, 1)
                and g in (0, 1)
                and (x | terminals | (g << 8)) in U
                and (y | terminals | (h << 8)) in V
            )

        assert all(common(b | fixed) for b in Q)
        replacements = [(455 ^ 1) | fixed | (1 << (14 + i)) for i in range(t)]
        assert all(map(common, replacements))
        assert affdim([b | fixed for b in basis] + replacements, 14 + 2 * t) == 13 + t


test()
