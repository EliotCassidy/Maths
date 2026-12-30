"""Exhaust the private row types and the unsigned degree matrices."""
from math import gcd
from itertools import combinations
from collections import Counter
from criterion import matroids

if not __debug__:
    raise RuntimeError("Enable assertions")


def det(M):
    if not M:
        return 1
    return sum((-1)**i * a * det([x[:i]+x[i+1:] for x in M[1:]])
               for i,a in enumerate(M[0]) if a)


def index(p, edges):
    rows = [[1]*len(edges)]+[[int(v in e) for e in edges] for v in range(p)]
    out = 0
    for part in combinations(rows, len(edges)):
        out = gcd(out, det(part))
    return out


def affine(p, values):
    # Recover a constant and integer vertex prices on the complete graph.
    def h(u,v):
        return values[tuple(sorted((u,v)))]
    c = h(0,1)+h(0,2)-h(1,2)
    a = [0]+[h(0,v)-c for v in range(1,p)]
    return all(w == c+a[u]+a[v] for (u,v),w in values.items())


def main():
    for p in (4,5):
        edges = list(combinations(range(p), 2))
        counts = Counter(index(p, E) for k in range(len(edges)+1)
                         for E in combinations(edges, k))
        assert set(counts) == {0,1}
        print("symbols",p,"independent supports of index one",counts[1],
              "dependent",counts[0])
        for c in (p-2,p-3):
            rows(p,c,edges)
    boundary()


def rows(p,c,edges):
    tests = Counter()
    for _,rank in matroids(c):
        for d in sorted({2,p-2}):
            # Use the untruncated formula min(g,r+r_Q(Z)+alpha)-r.
            # Negative offsets are constant, offsets >= c+1 ineffective.
            for offset in range(-1,p):
                row = {}
                for edge in edges:
                    state = set(edge) if d == 2 else set(range(p))-set(edge)
                    z = sum(1 << i for i in state if i < c)
                    row[edge] = min(offset,rank[z]+sum(i in state for i in range(c,p-1)))
                if affine(p,row):
                    tests["constant after degrees"] += 1
                else:
                    assert any(affine(p, {e:w+sign*(e==edge) for e,w in row.items()})
                               for edge in edges for sign in (-1,1))
                    tests["one unit edge"] += 1
    print("shared",c,"private rows",sorted(tests.items()))


def boundary():
    # k=2, A={0}, B={1}, C={2,3,4,5}, L,K free. States are chosen pairs.
    cycles = [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5)]
    matching = [(0,3),(1,4),(2,5)]
    assert index(6, cycles) == 2
    for v in range(6):
        assert sum(v in e for e in cycles) == 2
        assert sum(v in e for e in matching) == 1
    print("six symbols: index 2, two half triangles and integral matching, degree 3")


if __name__ == "__main__":
    main()
