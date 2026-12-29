"""Reconstruct the difficult targets and test conformal transfers at every vertex."""
from itertools import combinations
from functools import cache
from pathlib import Path
from fractions import Fraction
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Enable assertions')


def transversal(family, n):
    sets = {0}
    for t in family:
        sets = {v | (1 << i) for v in sets for i in range(n) if (t & ~v) >> i & 1}
    return sets


def certify(n, bases, expected=True):
    size = len(bases)
    text = ' '.join(map(str, [n, size, *sorted(bases)]))
    out = subprocess.run([sys.argv[1]], input=text+'\n', text=True, capture_output=True,
                         check=True, timeout=100).stdout.split()
    assert n <= 16 and bases and len({v.bit_count() for v in bases}) == 1
    assert out[:10] == ['n', str(n), 'bases', str(size), 'matroid', '1',
                        'SBO', str(int(expected)), 'pairs', str(size*(size-1)//2)]
    assert (int(out[-1]) == 0) == expected
    return size*(size-1)//2


def ranks(n, bases):
    # First mark all independent sets, then maximize over subsets.
    a = [0]*(1 << n)
    for v in bases:
        a[v] = v.bit_count()
    for i in range(n):
        for u in range(1 << n):
            if u >> i & 1:
                a[u ^ (1 << i)] = max(a[u ^ (1 << i)], a[u]-1)
    for i in range(n):
        for u in range(1 << n):
            if u >> i & 1:
                a[u] = max(a[u], a[u ^ (1 << i)])
    return a


def cover(vertices, bad_sets):
    # Minimum number of distinct rows whose strict tests cover the indicated bases.
    maximal = []
    for mask in sorted({m & vertices for m in bad_sets}, key=int.bit_count, reverse=True):
        if mask and not any(mask & m == mask for m in maximal):
            maximal.append(mask)

    @cache
    def opt(left):
        if not left:
            return 0
        return 1 + min(opt(left & ~m) for m in maximal if m & (left & -left))

    return opt(vertices)


def recover(V, edges, w, k, z, rows):
    # Try common literals in increasing order. Test each edge window exactly.
    n = len(w)
    literals = sorted((value, j, bit) for j in range(n)
                      for bit, value in [(1, w[j]), (0, k-w[j])])
    for mass, j, bit in literals:
        if mass != literals[0][0]:
            break
        for i, v in enumerate(V):
            if (v >> j & 1) != bit:
                continue
            for other in sorted(edges[i]):
                u = V[other]
                if v >= u or (u >> j & 1) != bit:
                    continue
                lo, hi = 0, mass
                unit = {}
                for t, a in rows:
                    h = a - (t & v).bit_count()
                    l = a - (t & u).bit_count()
                    rhs = k*a - z[t] - l*mass
                    d = h-l
                    if d == 0:
                        if rhs < 0:
                            break
                    elif d > 0:
                        hi = min(hi, rhs//d)
                    else:
                        lo = max(lo, -((-rhs)//d))
                    if abs(d) == 1:
                        unit[rhs//d] = t
                    if lo > hi:
                        break
                else:
                    for m in (lo, hi):
                        if m not in unit or not 0 < m < mass:
                            continue
                        t = unit[m]
                        res = [x - m*(v >> h & 1) - (mass-m)*(u >> h & 1)
                               for h, x in enumerate(w)]
                        assert res[j] == (1-bit)*(k-mass)
                        assert all(0 <= x <= k-mass for x in res)
                        assert sum(res) == v.bit_count()*(k-mass)
                        for a, bound in rows:
                            val = sum(res[h] for h in range(n) if a >> h & 1)
                            assert val <= bound*(k-mass)
                            if a == t:
                                assert val == bound*(k-mass)
                        assert abs((v & t).bit_count() - (u & t).bit_count()) == 1
                        print('  edge', v, u, 'literal', j, bit, 'minimum', int(mass == literals[0][0]),
                              'tight', t, 'masses', m, mass-m, 'of', k)
                        return
    raise AssertionError('no edge certificate')


def check(name, A, B, w, k):
    n = len(w)
    pairs = certify(n, A) + certify(n, B)
    V = sorted(A & B)
    ranks1, ranks2 = ranks(n, A), ranks(n, B)
    s = min(min(u, k-u) for u in w)
    assert all(0 < x < k for x in w)
    assert s > 0 and sum(w) == k * V[0].bit_count()
    bits = [1 << i for i in range(n)]
    z = [sum(w[i] for i in range(n) if t >> i & 1) for t in range(1 << n)]
    rows = [(t, min(a, b)) for t, (a, b) in enumerate(zip(ranks1, ranks2))]
    assert all(k*h >= z[t] for t, h in rows)
    # Tight row sets for each vertex, used to recover the two face partitions.
    tight = []
    first = []
    for v in V:
        f = [a-(v & t).bit_count() for t, a in rows]
        tight.append({t for t, h in enumerate(f) if not h})
        first.append(min([w[i] if v & x else k-w[i] for i, x in enumerate(bits)] +
                         [k*a-z[t] for t, a in rows if f[t] == 1]))
    bad = set()
    for t, a in rows:
        mask = 0
        for i, v in enumerate(V):
            h = a - (v & t).bit_count()
            if h >= 2 and k*a-z[t] < first[i]*h:
                mask |= 1 << i
        if mask:
            bad.add(mask)
    all_bases = (1 << len(V))-1
    assert all(any(m >> i & 1 for m in bad) for i in range(len(V)))
    b = cover(all_bases, bad)
    assert b >= 3

    edges = [set() for _ in V]
    for i, j in combinations(range(len(V)), 2):
        varying = [x for x in bits if x & (V[i] ^ V[j])]
        common = tight[i] & tight[j]
        def blocks(rank):
            masks = [t for t in common if rank[t] == rows[t][1]]
            sig = [tuple(bool(x & t) for t in masks) for x in varying]
            return [sig.index(c) for c in sig]
        left, right = blocks(ranks1), blocks(ranks2)
        reached = {0}
        while True:
            new = {a for a in range(len(varying)) if any(
                left[a] == left[c] or right[a] == right[c] for c in reached)}
            if new == reached:
                break
            reached = new
        if len(reached) == len(varying) and all(t.count(a) == 2 for t in
                                                [left, right] for a in t):
            edges[i].add(j)
            edges[j].add(i)
    tests, radius = 0, 0
    for i, j in combinations(range(len(V)), 2):
        for u, v in [(i, j), (j, i)]:
            diff = V[u] ^ V[v]
            for x in bits:
                if x & diff:
                    lifts = [h for h in edges[u] if (V[h] ^ V[u]) & x and
                             not (V[h] ^ V[u]) & ~diff and
                             tight[i] & tight[j] <= tight[h]]
                    assert lifts
                    tests += 1
                    radius = max(radius, min((V[h] ^ V[u]).bit_count()//2 for h in lifts))
    covers = []
    for i, x in enumerate(bits):
        for bit, val in [(1, w[i]), (0, k-w[i])]:
            if val != s:
                continue
            g = sum(1 << j for j, v in enumerate(V) if bool(v & x) == bit)
            covers.append(cover(g, bad))
    print(name, 'bases', len(V), 'SBO pairs', pairs, 'moves', tests,
          'radius', radius, 'cover', b, 'minimum literal covers', *covers, flush=True)
    capacity = max(min([Fraction(first[i])] +
                       [Fraction(k*a-z[t], h) for t, a in rows
                        if (h := a-(t & v).bit_count()) >= 2])
                   for i, v in enumerate(V))
    print('  max single mass', capacity, 'vs minimum', s, 'in numerator units')
    if name == 'KF-P':
        assert capacity == Fraction(28, 3) and s == 10
        assert all(any((h := a-(t & v).bit_count()) > 0 and
                       3*(k*a-z[t]) <= 28*h for t, a in rows) for v in V)
    if name == 'paired-3':
        assert capacity < s
    recover(V, edges, w, k, z, rows)


def controls():
    data = list(map(int, Path('../peel2/k4.in').read_text().split()))
    n, m = data[:2]
    A, B = set(data[2:2+m]), set(data[3+m:])
    assert len(B) == data[2+m]
    certify(n, A, False)
    certify(n, B)
    assert len(A & B) == 4 and all(v & u for u, v in combinations(A & B, 2))
    assert all(sum(v >> i & 1 for v in A & B) == 2 for i in range(n))
    print('K4 control: non-SBO, all halves, no complementary pair')


controls()
masks = [m for m in range(512) if m.bit_count() == 4]
line = Path('../nine/small.txt').read_text().split()[7]
assert len(line) == len(masks) and set(line) == {'0', '1'}
M = {m for m, z in zip(masks, line) if z == '1'}
minor = ranks(9, {v ^ 64 for v in M if v & 64 and not v & 1})
ground = 511 ^ 65
assert minor[ground] == 3
assert all(minor[t] == 2 for t in range(512) if not t & ~ground and t.bit_count() == 2)
lines = [t for t in range(512) if not t & ~ground and t.bit_count() >= 3 and minor[t] == 2
         and all(minor[t | (1 << i)] > 2 for i in range(9) if (ground ^ t) >> i & 1)]
assert lines == [14, 148, 162, 304, 392]
assert sum(t.bit_count()-2 for t in lines) > ground.bit_count()-3
print('KF-P non-gammoid minor lines', *lines)
L = {sum(1 << int(t) for i, t in enumerate('013458267') if v >> i & 1) for v in M}
check('KF-P', M, L, [10, 10, 11, 10, 10, 11, 12, 11, 11], 24)
for i, p in enumerate(json.loads(Path('../convt/instances/r14.json').read_text())):
    assert p['n'] == 14 and p['T2'] == [129 << j for j in range(7)]
    check(f'paired-{i}', transversal(p['T1'], 14), transversal(p['T2'], 14), p['w'], p['k'])
