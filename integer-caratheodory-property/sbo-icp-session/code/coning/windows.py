"""windows.py: random exact tests of the inequalities in the proofs of Theorems T3 and SP, and
strings for weak.cpp.
  windows.py                      the tests (sampling, the proofs are in the report)
  windows.py lines N L1 L2 ...    rank-three matroid with these long lines
  windows.py paving N R SEED      random sparse paving matroid, maximal"""
import random, sys
from fractions import Fraction as Q
from itertools import combinations
def pair(rng):
    """T3, step 3: windows l,m meet at the point 0 and leave out two points"""
    hits = 0
    for _ in range(300000):
        n = rng.choice((8, 9, 10)); a = rng.randint(3, n - 4); l = set(range(a)); m = {0} | set(range(a, n - 2))
        O = {n - 2, n - 1}; s = Q(rng.randint(5, 30), 100); left = 3 - n * s
        if len(m) < 3 or left < 0: continue
        x = [s] * n
        for e in sorted(range(n), key=lambda e: (e != 0) * rng.random()):
            c = min(left, 1 - 2 * s)
            if rng.random() < .5: c = c * rng.randint(0, 4) / 4
            x[e] += c; left -= c
        d = lambda k: 2 - sum(x[e] for e in k)
        if left or not (0 < d(l) < 2 * s and 0 < d(m) < 2 * s): continue
        hits += 1; assert 1 - x[0] < 2 * s
        p, q = rng.choice(sorted(l - {0})), rng.choice(sorted(m - {0}))
        for k in [{o, p, q} for o in O] + [O | {p}, O | {q}]:
            for u, v in combinations(sorted(set(range(1, n)) - k), 2): assert d(k) >= 2 * min(x[u], x[v])
        assert x[0] > d(O | {p, q}) / 2
    print('T3: points with two windows', hits, 'all steps hold')
def paving(rng):
    """SP: largest y(H)+y(K) for |H&K|=i, s<=y<=1-s, against the bound that excludes two windows"""
    for r in (3, 4, 5, 6):
        for n in range(2 * r, 2 * r + 4):
            open_ = 0
            for i in range(max(0, 2 * r - n), r - 1):
                for t in range(1, 51):
                    s = Q(t, 100)
                    if n * s > r or n * (1 - s) < r: continue
                    w = [2] * i + [1] * (2 * r - 2 * i) + [0] * (n - 2 * r + i); left = r - n * s; tot = 0
                    for c in w:
                        a = min(left, 1 - 2 * s); left -= a; tot += c * (s + a)
                    open_ += 2 * (r - 1) - tot < 2 * (r - 1) * s
            assert (open_ == 0) == (n >= 2 * r + 2)
            print('SP: rank', r, 'points', n, 'two windows', 'possible' if open_ else 'impossible')
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: pair(random.Random(11)); paving(random.Random(5)); sys.exit()
    n = int(a[1])
    if a[0] == 'lines':
        r = 3; L = [{int(c) for c in l} for l in a[2:]]; non = lambda b: any(b <= l for l in L)
    else:
        r = int(a[2]); rng = random.Random(int(a[3])); T = [set(t) for t in combinations(range(n), r)]; rng.shuffle(T); H = []
        for t in T:
            if all(len(t & h) <= r - 2 for h in H): H.append(t)
        non = lambda b: b in H
    print(''.join('0' if non({e for e in range(n) if x >> e & 1}) else '1' for x in range(1 << n) if x.bit_count() == r))
