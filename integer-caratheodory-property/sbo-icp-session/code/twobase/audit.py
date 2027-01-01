"""Second enumeration for Lemma 3 of twobase_REPORT.md.  Shares no code with cone.cpp or region.h.

A lattice point is in the smallest region iff, for each normal f and every integral slope l, the minimum
of f+l*d over the generating points does not exceed the value at the point.  Slopes between extreme
differences of the generating values suffice, and are all tried.  No degree bound is imposed on the
region beyond the degree range of the generating points.
"""
from itertools import product
from multiprocessing import Pool

F = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]


def sums(gens):
    s = {(0, 0, 0)}
    for g, m in gens:
        s = {(p[0] + i * g[0], p[1] + i * g[1], p[2] + i * g[2]) for p in s for i in range(m + 1)}
    return s


def classes(pts):
    return {(p[0] % 2, p[1] % 2, p[2] % 2) for p in pts}


def misses(gens):
    pts = sums(gens)
    got = classes(pts)
    if len(got) == 8: return False
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    M = 2 * max(hi[i] - lo[i] for i in (1, 2)) + 2
    low = {}
    for a, b in F:
        byd = {}
        for d, x, y in pts: byd[d] = min(byd.get(d, 10**9), a * x + b * y)
        low[a, b] = [(l, min(v + l * d for d, v in byd.items())) for l in range(-M, M + 1)]
    for p in product(*(range(lo[i], hi[i] + 1) for i in range(3))):
        c = (p[0] % 2, p[1] % 2, p[2] % 2)
        if c in got: continue
        if all(a * p[1] + b * p[2] + l * p[0] >= m for (a, b), L in low.items() for l, m in L):
            got.add(c)
            if len(got) == 8: return False
    return True


def det(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))


Z1, Z2, R = (1, 0, 0), (1, 1, 1), 6


def job(t):
    d, e, x = t
    n, found = 0, []
    for y, u, v in product(range(-R, R + 1), repeat=3):
        a, b = (d, x, y), (e, u, v)
        if not det(a, b, Z1) or not det(a, b, Z2): continue
        for r1 in range(1, 6 - d - e):
            for r2 in range(1, 7 - d - e - r1):
                n += 1
                if misses([(a, 1), (b, 1), (Z1, r1), (Z2, r2)]): found.append((a, b, r1, r2))
    return n, found


if __name__ == "__main__":
    jobs = [(d, e, x) for d in range(5) for e in range(d, 5 - d) for x in range(-R, R + 1)]
    with Pool(4) as pool: out = pool.map(job, jobs, chunksize=1)
    found = sorted(f for _, g in out for f in g)
    want = {frozenset({(1, 1, -1), (1, 2, 0)}), frozenset({(1, -1, 1), (1, 0, 2)})}
    assert {frozenset(f[:2]) for f in found} == want and all(f[2:] == (1, 1) for f in found)
    print("second enumeration: tested", sum(n for n, _ in out), "missing", len(found), "same shapes")
