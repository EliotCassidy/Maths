"""A three-hub obstruction to a prescribed first-group split. Exact checks."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / 'lanes'))
from inputs import A, B, column, dot, facets, groups
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")

# Hub terminals in gate order 0,1,2,3. Complement incoming bits 1 and 3.
state = [10, 5, 9, 6, 3, 12]
D = [1, 6, 7, 10, 11]
E = [j for j in range(12) if j not in D]
parts = [(D, (3, 3, 2)), (E, (3, 3, 4))]
G = groups()
H = facets([column(w, i) for i, g in enumerate(G) for w in g])
K = 28


def bits(x, n):
    return tuple((x >> i) & 1 for i in range(n))


def add(rows):
    return tuple(map(sum, zip(*rows)))


def hub(tag, d):
    assert d in G[tag]
    p = state[tag]
    y = p ^ 10
    assert not d & y and d | (y & 5) in A and d | (y & 10) in B
    return bits(d, 9)+bits(y, 4)+bits(p, 4)[1::2]


def check_caps(lst):
    x = add(bits(w, 9) for _, w in lst)
    b = add(bits(state[t], 4) for t, _ in lst)
    s = min(min(b), K-max(b))
    excess = [max(0, sum(b[j] for j in range(4) if m >> j & 1)-K) for m in state]
    c = [Fraction(s)]*3
    for r in H:
        if not any(r[:8]):
            assert min(r) == 0 and sum(r) == 1
            continue
        sums = [r[j]+r[j+1] for j in (8, 10, 12)]
        rhs = dot(r[:8], x[:8])+dot(r[8:], excess)+s*max(sums)
        assert rhs >= 0
        if max(sums) > min(sums):
            j = sums.index(min(sums))
            assert sums.count(max(sums)) == 2
            c[j] = min(c[j], Fraction(rhs, max(sums)-min(sums)))
    assert c == [s, s-1, Fraction(3, 2)]
    print('diagonals', x, 'terminals', b, 'caps', *c)
    return b, tuple(map(int, c))


# The three lists in column order. No need to search for private choices.
U = [(0, 58), (0, 29)]+[(0, 54)]*6+[(1, 80)]+[(1, 48)]*11+[(2, 52)]*4+[(5, 25)]*4
Q = [(0, 58), (0, 29)]+[(0, 54)]*10+[(1, 80)]+[(1, 48)]*11
V = [(4, 52)]*4+Q
W = Q[:4]+[(4, 52)]*4+Q[4:]
lists = [U, V, W]
info = [check_caps(lst) for lst in lists]
assert [b for b, c in info] == [(16, 8, 16, 16), (16, 16, 12, 12), (16, 16, 12, 12)]
P = [sum((bits(state[t], 4) for t, d in row), ()) for row in zip(*lists, strict=True)]


def extend(ids, demands):
    # Each leaf sends 2-p bits to the three centres. Choose near-balanced totals.
    current = [0]*(3*len(ids))
    out = []
    for step, p in enumerate(P, 1):
        need = [2-p[i] for i in ids]
        assert sum(need) == sum(demands)
        options = [[bits(x, 3) for x in range(8) if x.bit_count() == a] for a in need]
        def score(m):
            return sum((3*(current[3*i+j]+a)-(step*demands[j]*3)//len(ids))**2
                       for i, row in enumerate(m) for j, a in enumerate(row))
        M = min((m for m in product(*options) if add(m) == demands), key=score)
        r = sum(M, ())
        current = add([current, r])
        out.append(r)
    print('centre totals', current)
    return out


links = [extend(*part) for part in parts]
rows = []
for t, (a, b, c) in enumerate(zip(*lists, strict=True)):
    row = hub(*a)+hub(*b)+hub(*c)+links[0][t]+links[1][t]
    assert len(row) == 81 and sum(row) == 36
    rows.append(sum(x << i for i, x in enumerate(row)))
totals = add(bits(v, 81) for v in rows)
for ids, demands in parts:
    assert all(sum_P == len(ids)*2-sum(demands) for sum_P in (sum(p[i] for i in ids) for p in P))
print('support', len(set(rows)), 'index', saturated(sorted(set(rows)), 81))
print('range', min(totals[45:]), max(totals[45:]))
assert len(set(rows)) == 28 and saturated(sorted(rows), 81) == (True, 1)
assert 8 < min(totals[45:]) and max(totals[45:]) < K-8


def lift(z, w):
    patterns = []
    # A vertex on the prescribed terminal fibre via lexicographic minimization.
    for idx, (ids, demands) in enumerate(parts):
        y = add(links[idx])
        def rec(i, remain):
            if i == len(ids):
                return () if not any(remain) else None
            v = y[3*i:3*i+3]
            need = 2*z-w[ids[i]]
            for a in range(max(0, v[0]+z-K), min(v[0], z, remain[0])+1):
                for b in range(max(0, v[1]+z-K), min(v[1], z, remain[1])+1):
                    c = need-a-b
                    if not max(0, v[2]+z-K) <= c <= min(v[2], z, remain[2]):
                        continue
                    u = (a, b, c)
                    r = rec(i+1, tuple(s-t for s, t in zip(remain, u)))
                    if r is not None:
                        return u+r
            return None
        result = rec(0, tuple(z*d for d in demands))
        assert result is not None
        print('mass', z, 'part', idx, 'split', result)
        patterns.append(result)
    return patterns


def local(b, w, z):
    r = tuple(a-x for a, x in zip(b, w))
    def data(y, k):
        return min(min(y), k-max(y)), [max(0, y[0]+y[j]-k) for j in (2, 3, 1)]
    s, e = data(b, K)
    u, f = data(w, z)
    v, g = data(r, K-z)
    m = tuple(i+j-h for i, j, h in zip(f, g, e))
    assert 0 <= min(u, v, *m) and u+v+sum(m) == s
    return u, v, m


# Separate direct membership test on the 81-bit rows. First fifteen bits per
# hub are diagonal, four active gate bits and two incoming complements.
for v in rows:
    p = []
    for i in range(3):
        part = (v >> (15*i)) & 32767
        d, y, aux = part & 511, (part >> 9) & 15, part >> 13
        assert d.bit_count()+(y & 5).bit_count() == 4 and d | (y & 5) in A
        assert d.bit_count()+(y & 10).bit_count() == 4 and d | (y & 10) in B
        assert all(((y >> (2*j+1)) & 1)+((aux >> j) & 1) == 1 for j in range(2))
        p.extend([y & 1, aux & 1, (y >> 2) & 1, aux >> 1])
    offset = 45
    for ids, demands in parts:
        matrix = [bits(v >> (offset+3*i), 3) for i in range(len(ids))]
        assert all(p[j]+sum(r) == 2 for j, r in zip(ids, matrix))
        assert add(matrix) == demands
        offset += 3*len(ids)
    assert offset == 81


def det(M):
    a = [list(row) for row in M]
    sign, prev = 1, 1
    for i in range(len(a)-1):
        p = next((j for j in range(i, len(a)) if a[j][i]), None)
        if p is None:
            return 0
        if p != i:
            a[i], a[p] = a[p], a[i]
            sign *= -1
        d = a[i][i]
        for j in range(i+1, len(a)):
            for l in range(i+1, len(a)):
                num = a[j][l]*d-a[j][i]*a[i][l]
                assert num % prev == 0
                a[j][l] = num//prev
        prev = d
    return sign*a[-1][-1]


# Verify the split equations directly for each choice. Work in the 12
# terminal and 36 centre variables. Rows on active hub states are appended.
def rank(M):
    pivots = {}
    for row in M:
        a = list(row)
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivots:
                pivots[i] = a
                break
            v = pivots[i]
            a = [x*v[i]-y*a[i] for x, y in zip(a, v)]
    return len(pivots)


def active(z, w, patterns):
    y = add(P)+totals[45:]
    w = w+sum(patterns, ())
    assert len(y) == len(w) == 48
    def normal(ids):
        return tuple(int(i in ids) for i in range(48))
    mat = [normal(range(i, i+4)) for i in (0, 4, 8)]
    offset = 12
    for ids, demands in parts:
        for i, t in enumerate(ids):
            mat.append(normal([t]+list(range(offset+3*i, offset+3*i+3))))
        for j, demand in enumerate(demands):
            mat.append(normal(range(offset+j, offset+3*len(ids), 3)))
        offset += 3*len(ids)
    for i, (x, b) in enumerate(zip(w, y)):
        assert 0 <= x <= z and 0 <= b-x <= K-z
        if x in (0, z) or b-x in (0, K-z):
            mat.append(normal([i]))
    for h, (b, c) in enumerate(info):
        base = 4*h
        for j, t in enumerate((2, 3)):
            d = w[base]+w[base+t]-z
            e = b[0]+b[t]-K
            if d == max(e, 0)+c[j] or -d == max(-e, 0)+c[j]:
                mat.append(normal([base, base+t]))
    r = rank(mat)
    if z == 8:
        mat.extend([normal([4, 5]), normal([8, 9])])
    print('mass', z, 'active rank', r, 'with residual equations', rank(mat))
    assert rank(mat) == 48


# The fixed smallest literal forces the two other low-pair sums to add to 8.
small = {0, 1, 7, 8}
assert not any(Fraction(5, 2) <= x+y <= Fraction(11, 2)
               for x, y in product(small, repeat=2))
print('possible pair sums at relaxed vertices', sorted({x+y for x, y in product(small, repeat=2)}))
print('target', *totals)
print('support masks', *rows)

for z, w in [(8, (0, 8, 0, 8)+(8, 4, 4, 0)*2),
             (12, (10, 2, 0, 12)+(1, 12, 11, 0)*2)]:
    for i, (b, caps) in enumerate(info):
        t = w[4*i:4*i+4]
        assert sum(t) == 2*z
        u, v, m = local(b, t, z)
        print('mass', z, 'hub', i, 'free', u, v, 'losses', m)
        assert all(x <= a for x, a in zip(m, caps))
        if z == 8 and i:
            assert b[0]+b[1]-t[0]-t[1] == K-z
            assert all(m[j]+u+v <= caps[j] for j in [0, 1])
    active(z, w, lift(z, w))

T = list(zip(*[(1,)+bits(x, 81) for x in rows]))
base = [0, 1, 2, 3, 4, 6, 11, 16, 17, 18, 19, 21, 46, 47, 49, 50, 52, 53, 55, 56, 61, 62]
indices = [base+[76, 65, 67, 68, 70, 71], base+[64, 65, 67, 68, 70, 74]]
minors = [abs(det([T[i] for i in idx])) for idx in indices]
assert minors == [2, 335]
print('coprime maximal minors', *minors)
