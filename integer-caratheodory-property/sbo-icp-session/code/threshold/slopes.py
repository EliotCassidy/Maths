"""Finite integer checks of both possible demands on an interval of a split."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def info(p, k):
    return min(*p, k-max(p)), [p[0]+a-k for a in p[1:]]


stats = Counter()
for K, Z in product(range(3, 10), repeat=2):
    # G is balanced at x=0. One terminal in each part moves.
    for i, j, p, q, r in product(range(1, K), range(1, K), range(1, Z),
                                 range(Z+1), range(1, Z)):
        s = 2*Z-p-q-r
        if s not in range(Z+1) or p+q > Z:
            continue
        room = min(i, j, K-i, K-j, p, r, Z-p, Z-r)-1
        if room < 1:
            continue
        G = (i, K-i, j, K-j)
        H = (p, q, r, s)
        S, D = info([a+b for a, b in zip(G, H)], K+Z)
        data = []
        for x in range(room+1):
            u, d = info((i+x, K-i, j-x, K-j), K)
            v, e = info((p-x, q, r+x, s), Z)
            assert [a+b for a, b in zip(d, e)] == D
            m = [max(0, a-max(0, c), min(0, c)-a) for a, c in zip(d, D)]
            assert m[0] == x and S == u+v+sum(m)
            data.append((u, v, m))
        for beta in range(1, min(room+1, S)):
            for h, delta in product((1, 2), range(1, beta+1)):
                cap = S-delta
                req = [u+m[h]-cap for u, v, m in data[:beta+1]]
                assert req[-1] <= 0
                if max(req) <= 0:
                    continue
                stats['cases'] += 1
                for x in range(beta):
                    if req[x] > 0:
                        stats['positive'] += 1
                        assert req[x] <= beta-x
                        assert req[x+1]-req[x] in (-1, 0)
                        if req[x+1] == req[x]:
                            stats['flat'] += 1
                for cost in range(req[0]):
                    t = next(l for l, d in enumerate(req) if d <= cost)
                    assert req[t-1] == cost+1 and req[t] == cost
                    stats['thresholds'] += 1
print(sorted(stats.items()))
