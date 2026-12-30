"""Direct enumeration of labelled packings vs rank/cut criteria."""
from itertools import combinations_with_replacement, product
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Blocks of three incoming arcs per head. In the first two, the first
# two form a parallel pair in the matroid. At the third use U(2,3).
# Different digraph endpoints may be parallel in the local matroid.
tails = [(1, 2, 1), (2, 0, 0), (0, 0, 1)]
V = range(3)
sets = range(8)
Xlist = [[v for v in V if s >> v & 1] for s in range(1,8)]
profiles = list(product(range(3), repeat=3))


def rank(v, s):
    if v < 2:
        return int(bool(s & 3)) + (s >> 2)
    return min(2, s.bit_count())


def entering(v, X):
    return sum(1 << j for j,u in enumerate(tails[v]) if u not in X)


def families():
    # Build individual columns from independence and internal sparsity.
    ans = defaultdict(list)
    for f in product(sets, repeat=3):
        d = tuple(s.bit_count() for s in f)
        if any(d[v] != rank(v, f[v]) for v in V):
            continue
        if any(sum(1 for v in X for j,u in enumerate(tails[v])
                   if u in X and f[v] >> j & 1) >= 2*len(X) for X in Xlist):
            continue
        ans[d].append(f)
    return ans


def local(v, i, j):
    a = [min(i, rank(v,s))+min(j, rank(v,s)) for s in sets]
    # Every capacity in {0,1,2}^3 is the sum of an indicator of
    # positive coordinates and an indicator of coordinates of value 2.
    result = {}
    for u in sets:
        for t in sets:
            if t & ~u:
                continue
            c = [min(a[b]+(s & ~b & u).bit_count()+(s & ~b & t).bit_count()
                     for b in sets if b & ~s == 0) for s in sets]
            if c[7] == i+j:
                result[u,t] = c
    return result


def main():
    F = families()
    table = {(v,i,j):local(v,i,j) for v,i,j in product(V, repeat=3)}
    pairs = exact = upper = 0
    for d,e in combinations_with_replacement(profiles, 2):
        pairs += 1
        totals = {tuple((a|b, a&b) for a,b in zip(f,g)) for f in F[d] for g in F[e]}
        up = set()
        for w in totals:
            if all(t == 0 for u,t in w):
                up.update(product(*[[s for s in sets if u & ~s == 0] for u,t in w]))
        tests = [table[v,d[v],e[v]] for v in V]
        cuts = [(X, [entering(v,X) for v in X],
                 sum(all(h[v] == 2 for v in X) for h in (d,e))) for X in Xlist]
        def ok(w):
            return all(sum(tests[v][w[v]][s] for v,s in zip(X,S)) >= demand
                       for X,S,demand in cuts if demand)
        # Equality of total mass at each head and all subset rank bounds
        # are equivalent to retaining the full rank with that exact cap.
        candidates = [[(u,t) for u,t in tests[v]
                       if u.bit_count()+t.bit_count() == d[v]+e[v]] for v in V]
        assert {w for w in product(*candidates) if ok(w)} == totals
        binary = [[(u,t) for u,t in test if not t] for test in tests]
        assert {tuple(u for u,t in w) for w in product(*binary) if ok(w)} == up
        exact += len(totals)
        upper += len(up)
    print("profiles", len(profiles), "columns", sum(map(len,F.values())),
          "unordered profile pairs", pairs)
    print("specified totals", pairs*27**3, "feasible", exact)
    print("binary upper capacities", pairs*8**3, "feasible", upper)


if __name__ == "__main__":
    main()
