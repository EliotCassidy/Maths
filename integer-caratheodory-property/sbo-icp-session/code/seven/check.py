"""Exact checks for Theorems 65-67. Standard library only, assertions required."""
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys

assert __debug__
root = Path(__file__).resolve().parent.parent


def bits(x, n):
    return tuple(x >> i & 1 for i in range(n))


def rank(rows):
    pivots = {}
    for row in rows:
        for i, t in pivots.items():
            if row[i]:
                row = [a*t[i]-b*row[i] for a, b in zip(row, t)]
        if any(row):
            pivots[next(i for i, x in enumerate(row) if x)] = row
    return len(pivots)


def mod2_rank(vertices, n):
    span = {0}
    for v in vertices:
        span |= {a ^ (v + (1 << n)) for a in span}
    return len(span).bit_length()-1


def sbo(n, family, expected):
    assert len(family) == len(set(family))
    assert len({b.bit_count() for b in family}) == 1
    assert all(0 <= b < 1 << n for b in family)
    k = len(family)
    inp = ' '.join(map(str, [n, k, *family]))+'\n'
    line = subprocess.run([sys.argv[1]], input=inp, capture_output=True,
                          text=True, timeout=30, check=True).stdout.strip()
    pairs = k*(k-1)//2
    assert line.startswith(f'n {n} bases {k} matroid 1 SBO {expected} pairs {pairs} bad ')
    assert (int(line.split()[-1]) == 0) == bool(expected)
    print(line)


def controls():
    k4 = list(map(int, (root/'peel2/k4.in').read_text().split()))
    n, size = k4[:2]
    m, l = k4[2:2+size], k4[3+size:]
    assert n == 6 and len(l) == k4[2+size]
    sbo(6, m, 0)
    sbo(6, l, 1)
    common = set(m) & set(l)
    assert common == {14, 21, 35, 56}
    assert [sum(bits(v, 6)[i] for v in common) for i in range(6)] == [2]*6
    assert not any((63 ^ v) in common for v in common)
    print('K4 all-ones in degree 2, no IDP split')
    v = [0, 4, 7, 9, 10, 15, 18, 19, 21, 25]
    c = [1, 1, -2, -1, -2]
    values = [sum(x*y for x, y in zip(bits(t, 5), c)) for t in v]
    assert max(values) == 0
    assert rank([(1,)+bits(t, 5) for t in v]) == 6
    assert rank([(1,)+bits(t, 5) for t, u in zip(v, values) if not u]) == 5
    # The bad degree-ten target is the sum of all ten vertices. Enumerate
    # every candidate vector of integral slack values of total 1, 2 or 3.
    table = [(1,)+bits(t, 5) for t in v]
    assert tuple(map(sum, zip(*table))) == (10, 6, 5, 4, 4, 4)
    for k in (1, 2, 3):
        for take in combinations_with_replacement(range(10), k):
            assert rank([r+(take.count(i),) for i, r in enumerate(table)]) == 7
    print('C10P no positive integral slack <= 3 at the degree-10 obstruction')
    print('C10P primitive facet', c, 'excludes the matroid chart')


def nine():
    flags = (root/'nine/small.txt').read_text().split()[7]
    assert len(flags) == 126 and set(flags) == {'0', '1'}
    m = [x for x, b in zip((t for t in range(512) if t.bit_count() == 4), flags)
         if b == '1']
    l = [sum(1 << int(j) for i, j in enumerate('013458267') if x >> i & 1) for x in m]
    sbo(9, m, 1)
    sbo(9, l, 1)
    v = sorted(set(m) & set(l))
    assert len(v) == 67 and rank([(1,)+bits(b, 9) for b in v]) == 9
    start = [424, 228, 389, 450, 360, 464, 210, 353, 210, 424, 389, 353]
    end = [75, 432, 452]*3 + [480, 480, 417]
    w = (4, 3, 3, 3, 3, 6, 8, 9, 9)
    for dec in (start, end):
        assert len(dec) == 12 and set(dec) <= set(v)
        assert tuple(map(sum, zip(*(bits(t, 9) for t in dec)))) == w
    assert rank([(1,)+bits(t, 9) for t in set(start)]) == 8
    assert mod2_rank(set(start), 9) == 7 < len(set(start)) == 8
    assert mod2_rank(set(end), 9) == len(set(end)) == 5
    # All rank rows (keep the smaller of the two bounds).
    rows = {}
    for a in range(1, 511):
        r = min(max((a & b).bit_count() for b in mat) for mat in (m, l))
        s = 12*r - sum(x*y for x, y in zip(w, bits(a, 9)))
        assert s >= 3
        if s == 3:
            rows[a] = [r-(a & b).bit_count() for b in v]
    assert rank(rows.values()) == 7
    z = [b for i, b in enumerate(v) if not any(t[i] for t in rows.values())]
    assert z == [417, 480] and set(z) <= set(end)
    print('KF-P common', len(v), 'degree 12 rank masks at 3', list(rows))
    print('slack rank 7, nullity 2, zero vertices', z, 'binary ranks 7/8 -> 5/5')
    # The previously studied degree-24 point is outside this rank-row test.
    w24 = [10, 10, 11, 10, 10, 11, 12, 11, 11]
    assert min(24*min(max((a & b).bit_count() for b in mat) for mat in (m, l))
               - sum(x*y for x, y in zip(w24, bits(a, 9))) for a in range(1, 511)) == 10
    print('KF-P degree 24 minimum proper rank slack 10')


def switch():
    # Coordinates (x,y,tag) in increasing bit order, rows x and y.
    v = [0, 4, 1, 2, 7]
    assert rank([(1,)+bits(t, 3) for t in v]) == 4
    counts = [tuple(a.count(t) for t in v)
              for a in combinations_with_replacement(v, 7)
              if tuple(map(sum, zip(*(bits(t, 3) for t in a)))) == (3, 3, 2)]
    assert sorted(counts) == [(1, 1, 2, 2, 1), (3, 0, 1, 1, 2)]
    assert mod2_rank(v, 3) == 4
    assert mod2_rank([0, 1, 2, 7], 3) == 4
    print('degree 7 switch, all multiplicities', sorted(counts))


def segment():
    # m,n signed magnitudes. r,s available endpoint copies. a,b new
    # endpoint copies in the half-sum. b must keep the new positive sign.
    total = ties = 0
    for m, n in product(range(1, 17), repeat=2):
        e, f = m % 2, n % 2
        for r, s in product(range(e, m), range(f, 2*n)):
            x, y = m-r, 2*n-s
            if n == s == 1:
                # Swap, removing all q and retaining odd q coefficient.
                assert s-n == 0 and n % 2
                ties += 1
                continue
            for a, b in product(range(17), range((n+f)//2)):
                m1, n1 = (n+f)//2-b, (m-e)//2+a
                r1, s1 = s-f+2*b, r-e+2*a
                assert 2*m1 == n+f-2*b and 2*n1 == m-e+2*a
                assert 2*n1-s1 == x and m1-r1 < y
                total += 1
    print('segment arithmetic strict decreases', total, 'swap cases', ties)


def local():
    # Ordered values on distinct columns with specified multiplicities.
    # Enumerate selected columns only. Unselected ones stay fixed.
    tested = 0
    for pairs in product([(m, v) for m in range(1, 4) for v in range(1, 4)], repeat=2):
        if sum(m*v for m, v in pairs) > 3 or sum(v for m, v in pairs) % 2:
            continue
        assert sum(v for m, v in pairs) == 2
        if any(m >= 2 for m, v in pairs):
            assert sorted(pairs) == [(1, 1), (2, 1)]
        tested += 1
    # The only even positive selection with one column has value two.
    assert [(m, v) for m, v in product(range(1, 4), repeat=2)
            if m*v <= 3 and not v % 2] == [(1, 2)]
    print('possible ordered positive selections at slack <=3', tested+1)


if __name__ == '__main__':
    controls()
    local()
    switch()
    segment()
    nine()
