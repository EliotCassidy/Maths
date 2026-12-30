"""Cross-check the universal test by enumerating the actual completion fibers."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def matroids(n):
    E = range(1 << n)
    for r in range(n+1):
        possible = [s for s in E if s.bit_count() == r]
        for k in range(1, len(possible)+1):
            for bases in combinations(possible, k):
                rank = [max((s & b).bit_count() for b in bases) for s in E]
                # Check all submodular inequalities, including nonadjacent pairs.
                if all(rank[s]+rank[t] >= rank[s|t]+rank[s&t] for s,t in product(E, repeat=2)):
                    assert set(bases) == {s for s in possible if rank[s] == r}
                    yield bases, rank


def main():
    types = list(matroids(4))
    assert len(types) == 68
    records = []
    for bases,rank in types:
        flats = [s for s in range(16) if rank[s] == rank[15]-1
                 and all(s >> i & 1 or rank[s | 1<<i] > rank[s] for i in range(4))]
        for t in range(16):
            if rank[t] == t.bit_count():
                records.append((bases, rank, t, [s for s in flats if not t & ~s]))
    counts = Counter()
    for (B,r,t,D),(G,s,u,H) in product(records, repeat=2):
        test = (all(r[x|t]-r[x] == (t & ~x).bit_count() for x in H)
                and all(s[x|u]-s[x] == (u & ~x).bit_count() for x in D))
        possible = set()
        prescribed = set()
        # A sum of two indicators is encoded by its positive and double sets.
        for b,g in product(B,G):
            if (t|u) & ~(b|g) or (t&u) & ~(b&g):
                continue
            possible.add((b|g, b&g))
            if not (t & ~b or u & ~g):
                prescribed.add((b|g,b&g))
        assert possible and test == (possible == prescribed)
        counts[test, max(t.bit_count(), u.bit_count()) >= 2] += 1
        for a,b in possible-prescribed:
            # Separating rank inequality on residuals certifies real failure.
            assert any((a&x).bit_count()+(b&x).bit_count()
                       - (t&x).bit_count()-(u&x).bit_count()
                       > r[x|t]-r[t]+s[x|u]-s[u] for x in range(16))
            counts['obstructions'] += 1
    print("matroids", len(types), "prescribed layers", len(records),
          "ordered systems", len(records)**2)
    for large in (False,True):
        print("multi", large, "pass", counts[True,large], "fail", counts[False,large])
    print("infeasible totals with separating ranks", counts["obstructions"])


if __name__ == "__main__":
    main()
