"""Exact examples and arithmetic for the two-component descent."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "seven"))
from check import bits, controls, mod2_rank, rank, sbo


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * x * determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j, x in enumerate(rows[0]) if x)


def circuit():
    # Order a,b,c,d,e,f,g,h,i. The first six bits are the chosen rows.
    v = [15, 71, 8, 16, 32, 112, 73, 18, 36]
    a = [(1,)+bits(t, 7) for t in v]
    minors = [determinant(a[:j]+a[j+1:]) for j in range(9)]
    assert list(map(abs, minors)) == [1]*6+[2]*3
    assert all(t & 63 for t in v)
    low = list(zip(*a))[1:7]
    assert rank(low) == 6 and all(sum(r) == 3 for r in low)
    start = [2, 1, 1, 2, 2, 1, 0, 0, 0]
    end = [1, 0, 0, 1, 1, 0, 2, 2, 2]
    def total(c):
        return tuple(sum(i*j for i, j in zip(row, c)) for row in zip(*a))
    assert total(start) == total(end) == (9, 3, 3, 3, 3, 3, 3, 2)
    assert total([1]*6+[-2]*3) == (0,)*8
    for m, k, edges in [(start, 5, [(0,1)]*3+[(0,2),(3,5),(4,5)]),
                        (end, 6, [(0,6),(0,7),(0,8),(0,6),(3,7),(4,8)])]:
        assert mod2_rank([t for t, j in zip(v, m) if j], 7) == k
        assert [tuple(i for i, x in enumerate(row) if x*m[i]) for row in low] == edges
    print('Binary IDP circuit, deletion minors', minors)
    print('Degree 9, two components -> one, binary ranks 5 -> 6')


def plane():
    counts = Counter()
    # w1=(u,-v), w2=(1/2-u,1/2+v). Each incidence pattern
    # must cover the two old sides and the two new sides.
    incidences = []
    for E in product([0,1], repeat=4):
        if all((E[0] or E[1], E[2] or E[3], E[0] or E[2], E[1] or E[3])):
            incidences.append([(i,j) for i,j in product(range(2),repeat=2) if E[2*i+j]])
    assert len(incidences) == 7
    half = F(1,2)
    for den in range(1, 13):
        for p in range(-2*den, 4*den+1):
            for q in range(1, 5*den+1):
                u, v = F(p,den), F(q,den)
                t, s = u+v, u-v
                if t < 2 or s > half:
                    continue
                W = ((u,half-u), (-v,half+v))
                for E in incidences:
                    if (1,0) in E:
                        c = [0,1/(v+half)]
                        branch = 'old double'
                    elif u <= v/2:
                        c = [2/v,0]
                        branch = 'old singleton'
                    elif (0,1) in E:
                        c = [1/u,0]
                        branch = 'other old double'
                    else:
                        assert E == [(0,0),(1,1)]
                        if s <= 0:
                            shift = t-1
                            # New first direction is the convex combination
                            # of 0, e1 and w1 with these last two weights.
                            l, m = -s/(2*v), 1/(2*v)
                            assert min(l,m) >= 0 and l+m <= 1
                            assert l+m*u == m*v == half
                            # This shift is only in contrast, not a claimed
                            # integer multiple of an ambient lattice vector.
                            branch = 'matched nonpositive'
                        else:
                            shift = F(int(t)-1)
                            for h in (s,1-s):
                                assert 0 <= h <= 1 and h <= t-shift <= t
                                r = F(shift)/(t-h)
                                assert 0 <= r <= 1 and r*h+(1-r)*t == t-shift
                            branch = 'matched positive'
                        new = [[u-shift/2, half-u+shift/2],[-v+shift/2, half+v-shift/2]]
                        assert all(sum(row) == half for row in new)
                        assert 0 < abs(determinant(new)) < 1
                        counts[branch] += 1
                        continue
                    b = [1-sum(x*y for x,y in zip(row,c)) for row in W]
                    coeff = b+c+[3-b[i]-c[j] for i,j in E]
                    assert min(coeff) >= 0 and max(coeff) == 3
                    counts[branch] += 1
    assert len(counts) == 5
    print('Plane arithmetic', sum(counts.values()), sorted(counts.items()))


def pair_g():
    n,r,_,first,second = json.loads((root/'marked/seeds.json').read_text())['G']
    assert (n,r) == (13,6)
    families = []
    for size, limits, _, _ in (first,second):
        v = [x for x in range(1<<n) if x.bit_count() == r and
             all((x & s).bit_count() <= h for s,h in limits)]
        assert len(v) == size
        sbo(n, v, 1)
        families.append(v)
    V = sorted(set(families[0]) & set(families[1]))
    assert len(V) == 1086
    cols = [(1,)+bits(t,n) for t in V]
    assert rank(cols) == 13
    k = 22
    w = (11,8,3,19,3,19,3,19,3,3,19,3,19)
    assert sum(w) == k*r
    # Check all proper nonempty subset inequalities from the two families.
    small = []
    for S in range(1,(1<<n)-1):
        cap = min(max((v & S).bit_count() for v in J) for J in families)
        slack = cap*k-sum(i*j for i,j in zip(bits(S,n),w))
        assert slack >= 3
        if slack == 3:
            small.append(S)
    G = [[bits(v,n)[i] ^ int(w[i] > 3) for v in V] for i in range(2,n)]
    assert all(min(w[i], k-w[i]) == 3 for i in range(2,n))
    assert rank(G) == 11 and all(any(column) for column in zip(*G))
    assert set(small) == {1<<i if w[i]>3 else 8191^(1<<i) for i in range(2,n)}
    dec = [7840,5544,5352,5273,5163,4267]*3 + [5292,1198,1197,1195]
    assert set(dec) <= set(V) and len(dec) == k
    assert tuple(map(sum,zip(*(bits(t,n) for t in dec)))) == w
    assert mod2_rank(set(dec),n) == len(set(dec)) == 10
    print('G degree 22, common bases 1086, h=2, no zero vertex, binary rank 10')
    print('Rank masks of slack three', small)


if __name__ == '__main__':
    controls()
    circuit()
    plane()
    pair_g()
