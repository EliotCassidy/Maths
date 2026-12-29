"""Finite checks for the symbolic arguments. No numerical optimization."""
from itertools import combinations, product
from fractions import Fraction
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(n, k):
    return [sum(1 << i for i in t) for t in combinations(range(n), k)]


def rank_table(n, bases):
    r = [0] * (1 << n)
    for v in bases:
        r[v] = v.bit_count()
    for i in range(n):
        for v in range(1 << n):
            if v >> i & 1:
                r[v ^ (1 << i)] = max(r[v ^ (1 << i)], r[v] - 1)
    for i in range(n):
        for v in range(1 << n):
            if v >> i & 1:
                r[v] = max(r[v], r[v ^ (1 << i)])
    return r


def dual(B, n):
    return {((1 << n)-1) ^ v for v in B}


def extend(B, n, span):
    return B | {(v ^ (1 << i)) | (1 << n) for v in B
                for i in range(n) if (span & v) >> i & 1}


def padding():
    # Build by single-element extensions, independently of the count formula.
    # All rank-two matroids on four labelled points. b=3 and one extra per span.
    old = subsets(4, 2)
    count = 0
    for mask in range(1, 1 << len(old)):
        A = {v for i, v in enumerate(old) if mask >> i & 1}
        if any(not any((x ^ (1 << i) ^ (1 << j)) in A
                       for j in range(4) if (y & ~x) >> j & 1)
               for x, y in product(A, repeat=2)
               for i in range(4) if (x & ~y) >> i & 1):
            continue
        r = rank_table(4, A)
        B = dual(A, 4)
        for n in range(4, 7):
            B = extend(B, n, (1 << n)-1)
        B = dual(B, 7)
        for n in range(7, 10):
            B = extend(B, n, (1 << n)-1)
        B = extend(B, 10, 7 << 4)
        B = dual(extend(dual(B, 11), 11, 7 << 7), 12)
        C, D = (7 << 4) + 1024, (7 << 7) + 2048
        expected = set()
        for v in subsets(12, 6):
            X, c, d = v & 15, (v & C).bit_count(), (v & D).bit_count()
            if c <= 3 and 4-d <= 3 and X.bit_count()-r[X] <= 3-c:
                expected.add(v)
        assert B == expected
        R = rank_table(12, B)
        for x in range(4096):
            assert R[x] + R[x ^ 4095] - 6 >= min(3, x.bit_count(), 12-x.bit_count())
        count += 1
    assert count == 36
    # Rectangular old sets, including loops and coloops. Compare direct
    # extension with (2) and the whole exposed face on each pair of examples.
    for r0 in [1, 3]:
        A = {v for v in subsets(4, r0) if v & 1 == (r0 == 3)}
        r = rank_table(4, A)
        B = dual(A, 4)
        for n in range(4, 7):
            B = extend(B, n, (1 << n)-1)
        B = dual(B, 7)
        for n in range(7, 10):
            B = extend(B, n, (1 << n)-1)
        B = extend(B, 10, 7 << 4)
        B = dual(extend(dual(B, 11), 11, 7 << 7), 12)
        R = rank_table(12, B)
        for x in range(4096):
            assert R[x] + R[x ^ 4095] - (r0+4) >= min(3, x.bit_count(), 12-x.bit_count())
        for v in subsets(12, r0+4):
            X, c, d = v & 15, (v & C).bit_count(), (v & D).bit_count()
            assert (v in B) == (c <= 3 and d >= 1 and X.bit_count()-r[X] <= 3-c)
            if (c, d) == (3, 1):
                assert (v in B) == (X in A)
    print('rectangular count formula, cuts and recovering faces for ranks 1 and 3')
    for m in range(1, 1001):
        eps = Fraction(1, 1000*m)
        assert Fraction(7, 18)+9*eps+10*eps*m < Fraction(5, 12)
        assert Fraction(7, 18)+(9+20*m)*eps/2 < Fraction(5, 12)
        for b in [7*m, 8*m, 100*m]:
            assert 2*(b-7*m)+12*m == 2*(b-m)
            assert b-7*m+12*m*Fraction(7, 12) == b
    print('padding count formula and all cuts', count, 'matroids')


def bounds():
    count = 0
    for n in range(2, 17):
        for r in range(1, n):
            q = n-r
            for d, e, f, g in product(range(1, r), range(1, q),
                                       range(1, r), range(1, q)):
                D = max(d, e, f, g)
                K, L = r-d+e, r-f+g
                lo, hi = max(0, K+L-n), min(K, L, r-d-f)
                if lo > hi:
                    continue
                m, l = min(r-d, q-e), min(r-f, q-g)
                c = n-d-e-f-g
                assert c-l >= max(r, q)-d-e-D
                assert abs(r-q) < 2*D or c >= m+l
                for i in range(lo, hi+1):
                    assert 2*(r-d-f-i)+i+(n-K-L+i) == c
                for u in range(max(0, r+K-n), min(r, K)+1):
                    h = r-d-u
                    assert h <= m
                    if h < 0:
                        assert r+K-2*u <= d+e-2
                    if h > max(r, q)-d-e-D:
                        assert u+q-K+u <= 4*D-2
                count += 1
    print('compatible ordered size and capacity tuples through n=16', count)


def coupling():
    count = 0
    for s in range(2, 22):
        for a, b in product(range(1, s), repeat=2):
            cuts = sorted({0, a, b, s})
            for h, k in product(range(2, 9), repeat=2):
                cols = [(1, h-int(i >= a), k-int(i >= b)) for i in cuts[:-1]]
                mass = [j-i for i, j in zip(cuts, cuts[1:])]
                assert sum(x*v[1] for x, v in zip(mass, cols)) == (h-1)*s+a
                assert sum(x*v[2] for x, v in zip(mass, cols)) == (k-1)*s+b
                if len(cols) == 2:
                    assert abs(cols[0][1] - cols[1][1]) == 1
                else:
                    (_, i, j), (_, r, t), (_, u, v) = cols
                    assert abs((r-i)*(v-j)-(t-j)*(u-i)) == 1
                count += 1
    print('two-cut integral recovery tests', count)


def counts():
    # Clique cover for all possible blocker families with up to 3 rows per side.
    tags = [{i} for i in range(6)] + [{i, j} for i in range(3) for j in range(3, 6)]
    families = 0
    for size in range(1, len(tags)+1):
        for F in combinations(tags, size):
            if all(a & b for a, b in combinations(F, 2)):
                assert set.intersection(*F)
                families += 1
    for l in range(3, 21):
        assert comb(l, 3)*2**(l-3)*12 == l*2**(l-1)*comb(l-1, 2)
    for t in range(1, 31):
        assert comb(2*t, t-1)*comb(t+1, 2)*2 == comb(2*t, t)*t*t
    for D in range(1, 10001):
        H = 4*D-2
        p, t, C = 12*H+1, 10*H+5, 32*H+9
        assert p > 12*H and t-4 > 10*H and p-1+2*t-1 == C
        assert 6*p <= 4*C
    print('intersecting blocker families', families, 'constants through D=10000')


padding()
bounds()
coupling()
counts()
