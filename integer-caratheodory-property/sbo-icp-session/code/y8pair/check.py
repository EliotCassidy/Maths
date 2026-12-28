"""check.py INPUT MODE H PART PARTS < PROOF : checks the proof trees printed by search.cpp.

The model is built here a second time from its definition in the report; no code is shared.
All arithmetic is in Python integers. INPUT holds Y8 as a 0/1 string over the 4-sets in
increasing order of masks. Rows and columns are explained in the report, section 3."""
import sys
from itertools import permutations
assert sys.version_info >= (3, 10) and __debug__
path, mode, hi, part, parts = sys.argv[1], *map(int, sys.argv[2:6])
E = range(8); FULL = 255
size = [bin(m).count('1') for m in range(256)]
fours = [m for m in range(256) if size[m] == 4]
text = open(path).read().split()
Y8 = frozenset(m for m, c in zip(fours, text[0]) if c == '1')
planes = [m for m in fours if m not in Y8]
assert len(Y8) == 62 and [m for m in planes] == sorted(sum(1 << int(c) for c in w) for w in
    '0126 0346 1356 0237 1347 1257 2467 0567'.split())
points = lambda m: [1 << e for e in E if m >> e & 1]

def matchings(a, b):
    """all ways to pair a-b with b-a, as lists of masks to be exchanged"""
    p = points(a & ~b)
    return [[i | j for i, j in zip(p, q)] for q in permutations(points(b & ~a))]
def mixes(a, pairs):
    out = [a]
    for d in pairs: out += [m ^ d for m in out]
    return out                                      # index bit i = pair i exchanged
def is_sbo(bases):
    return all(any(all(m in bases for m in mixes(a, w)) for w in matchings(a, b)) for a in bases for b in bases)
assert is_sbo(Y8)

# functionals: coefficients of y0..y7, g, phi, 1, h, alpha
def F(y=0, c=0, g=0, phi=0, one=0, h=0, al=0): return tuple([c * (y >> e & 1) for e in E] + [g, phi, one, h, al])
def lin(a, u, b, v): return tuple(a * i + b * j for i, j in zip(u, v))
G1, PHI, ONE = F(g=1), F(phi=1), F(one=1)
def f(K, v): return 3 - size[K & v]
def dl(K): return F(K, -1, one=3)

shared = {}; known = {}                               # tables that depend only on H, S and only on the column
class Case:
    def __init__(self, H, S, cs, ref):
        self.H, self.S, self.cs = H, S, cs
        disjoint = {FULL ^ K: K for K in planes if FULL ^ K in Y8}
        good = {v for v in Y8 if v not in disjoint and not (H and f(H, v) >= 2)} | {v for v, K in disjoint.items() if K not in S}
        self.good = good; self.cache, self.order = shared.setdefault((H, frozenset(S)), ({}, {}))
        rows = [(G1, 1)]
        for e in E:
            y = F(1 << e, 1); rows += [(lin(1, y, -1, G1), 0), (lin(1, lin(1, ONE, -1, y), -1, G1), 0)]
        rows.append((lin(1, ONE, -2, G1), 0))
        for K in planes:
            rows.append((dl(K), 1)); rows.append((lin(2, G1, -1, dl(K)), 1) if K == H else (lin(1, dl(K), -2, G1), 0))
            if K in S: rows.append((lin(3, G1, -1, dl(K)), 1))
        if mode == 2: rows += [(PHI, 1), (lin(2, G1, -1, PHI), 1), (F(phi=1, one=1, g=-5), 0)]
        if cs == 0:
            for z in (F(h=1), F(al=1)): rows += [(lin(1, z, -1, G1), 0), (lin(1, lin(1, ONE, -1, z), -1, G1), 0)]
            rows.append((F(phi=1, one=1, g=-3, h=-1, al=-1), 0))
        self.rows = rows
        cols = []
        for v in sorted(Y8):
            for g in (1, 0):
                if mode == 1:
                    if g == 0 or v not in good: cols.append((v, g, 0, -1, 0))
                    continue
                for k in range(4 if cs == 0 else 1):
                    for p in range(3):
                        if size[k] > p + 1 or (g and p < 2 and v in good): continue
                        if cs >= 0 and self.excluded(ref, v, g, p, k): continue
                        if p == 2: cols.append((v, g, p, 0, k))
                        for K in planes:
                            if f(K, v) >= 2 and not (g and K != H and v != FULL ^ K): cols.append((v, g, p, K, k))
        # a disjoint base of S occurs with g=1 and phi<=1, so every base with phi=0 must be compatible with it
        cols = [c for c in cols if c[2] or not any(c[0] != FULL ^ K and self.refuted(FULL ^ K, c[0], c[1]) for K in S)]
        self.cols = cols; self.index = {c: i for i, c in enumerate(cols)}; self.need = {}
        if mode == 2:
            for i, c in enumerate(cols):
                for q in self.needs(c): self.need[q] = self.need.get(q, 0) | 1 << i
        self.foes = {}
    def excluded(self, ref, v, g, p, k):
        z = self.safe(ref, v)
        if self.cs == 1: return g == 0 and p == 0 and z == 3
        if g and p == 2 and v in self.good: return z == 3 and k != 3
        return k == 0 and (z >= 1 if g else z == 3)
    def needs(self, c):
        """the base is bad through 'why': that facet comes strictly before everything of height one"""
        if (self.cs, c) in known: return known[self.cs, c]
        v, g, p, why, k = c
        one = [F(1 << e, 1) if v >> e & 1 else F(1 << e, -1, one=1) for e in E] + [dl(K) for K in planes if f(K, v) == 1]
        if g: one.append(G1)
        if p == 1: one.append(PHI)
        if self.cs == 0: one += [F(h=1) if k & 1 else F(h=-1, one=1), F(al=1) if k & 2 else F(al=-1, one=1)]
        known[self.cs, c] = {lin(f(why, v), q, -1, dl(why)) if why else lin(2, q, -1, PHI) for q in one}
        return known[self.cs, c]
    def safe(self, a, b):
        """3: a strong ordering a -> b has only good mixes. 1: the proper mixes are good. 0: neither"""
        if (a, b) not in self.order:
            best = 0
            if a in self.good:
                if a == b: best = 3
                for w in matchings(a, b):
                    m = mixes(a, w)
                    if all(x in Y8 for x in m) and all(x in self.good for x in m[:-1]): best = max(best, 3 if b in self.good else 1)
            self.order[a, b] = best
        return self.order[a, b]
    def refuted(self, v, u, gu):
        """bases with traces v (g=1) and u cannot coexist: each pairing yields a good trace with g=1"""
        if (v, u, gu) not in self.cache:
            ok = True
            for w in matchings(v, u):
                m = mixes(v, w); n = len(w)
                for changes in ([None] if gu else range(n)):
                    if not any(m[A] in self.good for A in range(1, 1 << n) if changes is None or not A >> changes & 1): ok = False; break
                if not ok: break
            self.cache[v, u, gu] = ok and v != u
        return self.cache[v, u, gu]
    def foe(self, a, b):
        for A, U in ((a, b), (b, a)):
            if self.cs >= 0 and A[1] and A[2] == 2 and A[0] in self.good and U[2] == 0:
                z = self.safe(A[0], U[0]); outside = U[4] & ~A[4]
                if U[1] == 0 and z == 3 and (self.cs == 1 or outside): return True
                if U[1] == 1 and z and self.cs == 0 and outside: return True
        if not a[1]: a, b = b, a
        return a[1] == 1 and a[2] + b[2] <= 1 and a[0] != b[0] and self.refuted(a[0], b[0], b[1])
    def enemies(self, i):
        if i not in self.foes: self.foes[i] = sum(1 << j for j, c in enumerate(self.cols) if self.foe(self.cols[i], c))
        return self.foes[i]
    def leaf(self, on, rows, cert):
        T = [0] * 13; strict = 0
        for i, y in zip(cert[::2], cert[1::2]):
            assert y > 0; a, s = rows[i]; strict += s
            for e in range(13): T[e] += y * a[e]
        assert strict > 0; base = {}
        for i, (v, g, p, why, k) in enumerate(self.cols):
            if on >> i & 1:
                if v not in base: base[v] = T[10] + sum(T[e] for e in E if v >> e & 1)
                assert base[v] + g * T[8] + p * T[9] + (k & 1) * T[11] + (k >> 1) * T[12] <= 0
    def check(self, read):
        stack = [((1 << len(self.cols)) - 1, self.rows)]; nodes = 0
        while stack:
            on, rows = stack.pop(); nodes += 1; q = read()
            if q[0] == 'L': self.leaf(on, rows, list(map(int, q[1:])))
            elif q[0] == 'N':                                     # q <= 0 removes all columns that need q > 0
                r = tuple(map(int, q[1:])); assert len(r) == 13
                stack.append((on, rows + [(r, 1)])); stack.append((on & ~self.need.get(r, 0), rows + [(lin(-1, r, 0, r), 0)]))
            elif q[0] == 'P':                                     # the base occurs, then no enemy does; or it does not
                i = self.index[tuple(map(int, q[1:]))]
                stack.append((on & ~(1 << i), rows)); stack.append((on & ~self.enemies(i), rows))
            else: raise AssertionError(q)
        return nodes

H = planes[hi] if hi >= 0 else 0
cand = [K for K in planes if FULL ^ K in Y8]; read = lambda: sys.stdin.readline().split()
number = -1; cases = nodes = largest = 0
for s in range(1 << len(cand)):
    S = {K for i, K in enumerate(cand) if s >> i & 1}
    if (S <= {H}) if mode == 2 else (not S and not H): continue      # Theorem 6, or nothing bad
    number += 1
    if number % parts != part: continue
    for cs in ((0, 1) if mode == 2 and not H else (-1,)):
        good = Case(H, S, -1, 0).good if cs >= 0 else {0}
        for ref in sorted(good):
            assert read() == ['CASE'] + [str(z) for z in (mode, H, s, cs, ref)]
            n = Case(H, S, cs, ref).check(read); cases += 1; nodes += n; largest = max(largest, n)
assert read() == ['END']
print(f'mode {mode} H {H} part {part}/{parts}: CHECKED cases {cases} nodes {nodes} largest {largest}')
