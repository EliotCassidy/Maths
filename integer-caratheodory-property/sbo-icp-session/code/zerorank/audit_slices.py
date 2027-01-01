"""Independent check of the slice classification in slices.cpp, with no shared code.  The regions here are the smallest
ones with integral bounds around random generic points, so nothing is assumed about how regions grow.  Every one that
misses the class must lie in a prism or in one of the four maximal types.  SAMPLING, exact integer tests."""
from itertools import product
from multiprocessing import Pool
TYPES = [tuple(map(int, x.split())) for x in """
0 3 0 3 0 3 0 3 0 3 0 3 3 5
0 2 0 2 0 4 1 3 1 3 1 3 3 5
1 3 1 3 2 4 1 3 2 4 2 4 3 5
1 5 1 5 5 7 1 5 5 7 5 7 7 11""".strip().split("\n")]
# printed order is masks 1..7 = u1,u2,u1+u2,u3,u1+u3,u2+u3,u1+u2+u3
MASK = [1,2,3,4,5,6,7]


def orbit():
    """all images of the four types as dicts mask(of 4 elements)->interval, modulo even translation"""
    from itertools import permutations
    out = set()
    for t in TYPES:
        iv = {0: (0, 0)}
        for i, m in enumerate(MASK): iv[m] = (t[2*i], t[2*i+1]); iv[15 ^ m] = (-t[2*i+1], -t[2*i])
        for p in permutations(range(4)):
            for s in (1, -1):
                r = []
                for m in MASK:
                    k = sum(1 << p[i] for i in range(3) if m >> i & 1); a, b = iv[k]
                    r.append((a, b) if s == 1 else (-b, -a))
                out.add(tuple(r))
    return out
ORB = orbit()


def inside_type(b):
    for r in ORB:
        # even translation v with r+v containing b
        rng = []
        for i in (0, 1, 3):
            lo, hi = b[i][1] - r[i][1], b[i][0] - r[i][0]
            rng.append([v for v in range(lo, hi + 1) if v % 2 == 0])
        for v in product(*rng):
            d = lambda m: (v[0] if m & 1 else 0) + (v[1] if m & 2 else 0) + (v[2] if m & 4 else 0)
            if all(r[i][0] + d(m) <= b[i][0] and b[i][1] <= r[i][1] + d(m) for i, m in enumerate(MASK)): return True
    return False


def in_prism(b):
    iv = {}
    for i, m in enumerate(MASK): iv[m] = b[i]; iv[15 ^ m] = (-b[i][1], -b[i][0])
    for i in range(4):
        for j in range(i):
            A, B, C = iv[1 << i], iv[1 << j], iv[1 << i | 1 << j]
            if max(A[1]-A[0], B[1]-B[0], C[1]-C[0]) <= 1 and not any(
                x % 2 == 0 and y % 2 == 0 and C[0] <= x + y <= C[1] for x in range(A[0], A[1]+1) for y in range(B[0], B[1]+1)): return True
    return False


def work(job):
    import random
    rnd = random.Random(job); n = miss = pri = 0
    for _ in range(60000):
        k = rnd.choice((1, 2, 2, 3, 3, 4, 5)); c = [rnd.randint(0, 1) for _ in range(3)]; w = rnd.choice((1, 2, 3, 4, 6))
        pts = [[c[i] * 97 + rnd.randint(-97 * w, 97 * w) for i in range(3)] for _ in range(k)]
        b = []
        for m in MASK:
            v = [sum(p[i] for i in range(3) if m >> i & 1) for p in pts]
            b.append((min(v) // 97, -(-max(v) // 97)))
        if any(b[i][0] == b[i][1] for i in range(7)): continue
        n += 1
        if any(x % 2 == 0 and y % 2 == 0 and z % 2 == 0 and b[2][0] <= x+y <= b[2][1] and b[4][0] <= x+z <= b[4][1] and b[5][0] <= y+z <= b[5][1] and b[6][0] <= x+y+z <= b[6][1]
               for x in range(b[0][0], b[0][1]+1) for y in range(b[1][0], b[1][1]+1) for z in range(b[3][0], b[3][1]+1)): continue
        miss += 1
        if in_prism(b): pri += 1
        elif not inside_type(b): return None
    return n, miss, pri


if __name__ == "__main__":
    # the four types miss the class and are not in a prism
    for t in TYPES:
        b = [(t[2*i], t[2*i+1]) for i in range(7)]
        assert not in_prism(b) and not any(x % 2 == y % 2 == z % 2 == 0 and b[0][0] <= x <= b[0][1] and b[1][0] <= y <= b[1][1] and b[3][0] <= z <= b[3][1] and b[2][0] <= x+y <= b[2][1] and b[4][0] <= x+z <= b[4][1] and b[5][0] <= y+z <= b[5][1] and b[6][0] <= x+y+z <= b[6][1]
            for x in range(-1, 12) for y in range(-1, 12) for z in range(-1, 12))
    with Pool(4) as p: r = p.map(work, range(1, 17))
    assert None not in r
    print("random regions %d, missing the class %d, in a prism %d, the rest inside one of the four types" % tuple(map(sum, zip(*r))))
