"""Exact checks for the cube theorem in onefamily_REPORT.md. Integers and Fractions only.

X: pairwise non-adjacent vertices of {0,1}^r, G the rest.
A "tetrahedron" is the even or odd class of a three-dimensional face.
1. r<=3: for every X without tetrahedron, full-dimensional G has a unimodular
   triangulation (built and checked by volume and by facet matching).
2. r=4: the same for the one exceptional X of the proof.
3. r=5..7: the peeling rule of the proof is replayed at random rational points.
4. Control: a tetrahedron makes the centre fail to split.
"""
import itertools, random, sys
from fractions import Fraction as Q
assert __debug__

def bits(t, r): return [t >> i & 1 for i in range(r)]
def det(M):
    M = [list(map(Q, a)) for a in M]; n = len(M); d = Q(1)
    for j in range(n):
        p = next((i for i in range(j, n) if M[i][j]), None)
        if p is None: return Q(0)
        if p != j: M[j], M[p] = M[p], M[j]; d = -d
        d *= M[j][j]
        for i in range(j + 1, n):
            f = M[i][j] / M[j][j]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[j])]
    return d
def sdet(S, r): return int(det([bits(t, r) + [1] for t in S]))
def tetra(X, r):
    return any(h ^ (1 << a | 1 << b) in X and h ^ (1 << a | 1 << c) in X and h ^ (1 << b | 1 << c) in X
               for h in X for a, b, c in itertools.combinations(range(r), 3))
def codes(r):
    def go(i, X):
        if i == 1 << r: yield frozenset(X); return
        yield from go(i + 1, X)
        if all(i ^ 1 << e not in X for e in range(r)): yield from go(i + 1, X | {i})
    yield from go(0, frozenset())
def volume(X, r):
    # each deleted, pairwise non-adjacent vertex removes a corner of normalised volume 1
    f = 1
    for i in range(2, r + 1): f *= i
    return f - len(X)
def pushing(order, r):
    """Placing triangulation. Returns list of simplices, or None if one is not unimodular."""
    S = []; rest = list(order)
    for t in order:
        if len(S) < r + 1:
            T = S + [t]
            hom = [bits(u, r) + [1] for u in T]
            if any(det([[row[c] for c in cs] for row in hom]) for cs in itertools.combinations(range(r + 1), len(T))): S = T
    if len(S) < r + 1: return None
    rest = [t for t in order if t not in S]
    if abs(sdet(S, r)) != 1: return None
    tri = [tuple(S)]
    for t in rest:
        cnt = {}
        for s in tri:
            for i in range(r + 1): cnt.setdefault(frozenset(s[:i] + s[i + 1:]), []).append(s[i])
        new = []
        for f, op in cnt.items():
            if len(op) > 1: continue
            f = tuple(f); a = sdet(f + (op[0],), r); b = sdet(f + (t,), r)
            if a * b < 0:
                if abs(b) != 1: return None
                new.append(f + (t,))
        tri += new
    return tri
def triangulate(X, r, rng, tries=4000):
    G = [t for t in range(1 << r) if t not in X]
    for _ in range(tries):
        rng.shuffle(G); T = pushing(G, r)
        if T and len(T) == volume(X, r):
            assert all(abs(sdet(s, r)) == 1 and not set(s) & X for s in T)
            return T
    return None

def step(X, p, r):
    """One peeling step of the proof at interior p. Returns e, side, v, s."""
    e = min(range(r), key=lambda i: min(p[i], 1 - p[i])); s = min(p[e], 1 - p[e]); side = int(p[e] == s)
    dist = lambda x: sum((1 - p[i]) if x >> i & 1 else p[i] for i in range(r))
    F = [x for x in X if (x >> e & 1) != side]           # X on the opposite facet
    dl = {x: dist(x) - 1 for x in F}; assert all(d >= 0 for d in dl.values())
    ham = lambda a, b: bin(a ^ b).count("1")
    ok = lambda v: v not in X and all(dl[z] >= s * (ham(v, z) - 1) for z in F)
    up = [v for v in range(1 << r) if (v >> e & 1) == side]
    if not F: return e, side, next(v for v in up if v not in X), s, 0
    x = min(F, key=lambda z: (dl[z], z)); v = x ^ 1 << e
    if ok(v): return e, side, v, s, 1
    y = x ^ ((1 << r) - 1) ^ (1 << e)
    assert y in X and dl[y] < s * (r - 1)                # only the opposite vertex blocks
    assert all(dl[z] >= s * (r - 2) for z in F if z != x) # at most one small slack
    assert dl[x] >= s * (r - 3)
    for v in up:
        if ham(v, x) - 1 <= r - 3 and v not in X and v ^ ((1 << r) - 1) not in X:
            assert ok(v); return e, side, v, s, 2
    raise AssertionError("proof step fails")

def main():
    rng = random.Random(1)
    for r in (1, 2, 3):
        n = m = 0
        for X in codes(r):
            if tetra(X, r): continue
            G = [t for t in range(1 << r) if t not in X]
            if not any(sdet(S, r) for S in itertools.combinations(G, r + 1)): m += 1; assert r < 3; continue
            assert triangulate(X, r, rng); n += 1
        print(f"r={r}: {n} full-dimensional sets triangulated, {m} lower-dimensional")
    X4 = frozenset([0b0000, 0b1110, 0b0011, 0b0101, 0b1001])
    assert not tetra(X4, 4); T = triangulate(X4, 4, rng); assert T
    print("r=4 exceptional set:", len(T), "unimodular simplices fill volume", volume(X4, 4)); print(sorted(tuple(sorted(s)) for s in T))
    cnt = [0, 0, 0]; exc = sets = 0
    for X in codes(4):                                    # all sets of rank four, two points each
        if tetra(X, 4): continue
        sets += 1
        for _ in range(2):
            G = [t for t in range(16) if t not in X]; w = [rng.randint(1, 99) ** 2 for _ in G]; W = sum(w)
            p = [Q(sum(a for a, t in zip(w, G) if t >> i & 1), W) for i in range(4)]
            if any(a in (0, 1) for a in p): continue
            try: cnt[step(X, p, 4)[4]] += 1
            except AssertionError:
                assert any(frozenset(sum((z >> i & 1) << q[i] for i in range(4)) ^ f for z in X) == X4
                           for q in itertools.permutations(range(4)) for f in range(16)); exc += 1
    print(f"r=4: {sets} sets, steps {cnt}, {exc} points left to the exceptional set")
    for r in (5, 6, 7):
        cnt = [0, 0, 0]
        for _ in range({5: 4000, 6: 1500, 7: 400}[r]):
            X = set(); N = 1 << r
            if rng.random() < .6:                         # force x, its opposite on a facet, and obstructions
                X |= {0, N - 2}
                if rng.random() < .6: X |= {1 | 1 << i for i in range(1, r)}
            par = rng.choice((0, 1, None))
            for _ in range(rng.choice((N // 4, N, 4 * N))):
                h = rng.randrange(N)
                if h in X or (par is not None and bin(h).count("1") % 2 != par and rng.random() < .8): continue
                if any(h ^ 1 << i in X for i in range(r)) or tetra_at(X | {h}, h, r): continue
                X.add(h)
            if tetra(X, r): continue
            D = 1000; c = rng.choice((500, 480, 440, 300))
            p = [Q(rng.randint(c, D - c) if rng.random() < .9 else rng.randint(1, D - 1), D) for _ in range(r)]
            if rng.random() < .5: p[0] = min(min(a, 1 - a) for a in p)
            if any(sum((1 - p[i]) if x >> i & 1 else p[i] for i in range(r)) < 1 for x in X): continue
            e, side, v, s, kind = step(X, p, r); cnt[kind] += 1
            q = [(a - s * b) / (1 - s) for a, b in zip(p, bits(v, r))]
            assert q[e] == 1 - side and all(0 <= a <= 1 for a in q)
            assert all(sum((1 - q[i]) if x >> i & 1 else q[i] for i in range(r)) >= 1 for x in X)
        print(f"r={r}: peeling steps with no opposite constraint / first choice / second choice:", cnt); assert cnt[1] and cnt[2]
    T = {0, 3, 5, 6}; G = [t for t in range(8) if t not in T]
    assert tetra(T, 3) and not any(a ^ b == 7 for a in G for b in G)
    assert [sum(t >> i & 1 for t in G) for i in range(3)] == [2, 2, 2]
    print("control: four even vertices deleted, centre of the 3-cube is a mean of four vertices but does not split")
def tetra_at(X, h, r):
    return any(h ^ (1 << a | 1 << b) in X and h ^ (1 << a | 1 << c) in X and h ^ (1 << b | 1 << c) in X
               for a, b, c in itertools.combinations(range(r), 3))
if __name__ == "__main__": main()
