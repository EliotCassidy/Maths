"""Small sparse paving cores and the count grid for two critical triples."""
from collections import Counter
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions")

LINES = ((0,1,2), (0,3,6), (1,5,6), (2,4,6), (3,4,5))


def systems(triples):
    yield ()
    for i, t in enumerate(triples):
        rest = [u for u in triples[i+1:] if len(set(t) & set(u)) <= 1]
        for extra in systems(rest):
            yield (t,) + extra


def is_sbo(bases):
    for x, y in combinations(bases, 2):
        if not any(all(frozenset(v) in bases for v in product(*zip(x, order)))
                   for order in permutations(y)):
            return False
    return True


def classify():
    orbit = {frozenset(tuple(sorted(p[i] for i in t)) for t in LINES)
             for p in permutations(range(7))}
    for n in range(3, 8):
        dense = Counter()
        for lines in systems(list(combinations(range(n), 3))):
            if any(sum(i in t for t in lines) < 2 for i in range(n)):
                continue
            bases = {frozenset(t) for t in combinations(range(n), 3) if t not in lines}
            sbo = is_sbo(bases)
            dense[len(lines), sbo] += 1
            assert sbo == (n == 7 and frozenset(lines) in orbit)
        print(n, dict(dense))
    assert len(orbit) == dense[5, True] == 420


def grid():
    points = list(product(range(3), repeat=2))
    for k in range(1, 10):
        for P in combinations(points, k):
            for (x,y),(a,b) in combinations(P, 2):
                if x >= a or y <= b:
                    continue
                def side(u,v):
                    return (a-x)*(v-y)+(y-b)*(u-x)
                if any(side(u,v)>0 or (side(u,v)==0 and x<u<a) for u,v in P):
                    continue
                if a-x > 1 and y-b > 1:
                    assert (x,y,a,b)==(0,2,2,0) and all(min(p)==0 for p in P)
    print("All 511 nonempty count sets checked")


if __name__ == '__main__':
    classify()
    grid()
