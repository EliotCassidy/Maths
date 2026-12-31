"""Independent finite audit of the main paper. No other project imports."""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

V = frozenset(range(3))
X = [frozenset(s) for i in range(1, 4) for s in combinations(V, i)]
b = (1, 2, 1)
# The first two arcs are parallel elements of the incoming matroid,
# and the second and third are parallel arcs of the multigraph.
arcs = [(0, 1), (2, 1), (2, 1), (1, 2), (0, 2), (2, 0), (1, 0)]
heads = [[i for i, (_, w) in enumerate(arcs) if w == v] for v in range(3)]


def subsets(a):
    for k in range(len(a)+1):
        yield from combinations(a, k)


def rank(v, s):
    if v == 1:
        return int(bool(set(s) & {0, 1})) + int(2 in s)
    return int(bool(s))


def profile(f):
    return tuple(len(f.intersection(h)) for h in heads)


def legal(n):
    # Raw sparsity definition. No forest or reachability test here.
    for s in subsets(range(n)):
        f = frozenset(s)
        if sum(rank(v, f.intersection(h)) for v, h in enumerate(heads)) != len(f):
            continue
        if all(sum(arcs[e][0] in x and arcs[e][1] in x for e in f)
               < sum(b[v] for v in x) for x in X):
            yield f


def root(d):
    return frozenset(v for v in V if d[v] < b[v])


def capacity():
    # Compare the upper-capacity criterion directly with the set of
    # dominating capacity vectors. Include impossible and repeated labels.
    fam = {p: [] for p in product(*(range(k+1) for k in b))}
    for f in legal(7):
        fam[profile(f)].append(f)
    caps = list(product(range(3), repeat=7))
    # For each head there are at most 27 local capacity patterns.
    # Cache every local subset minimum by the local pair of demands.
    from functools import lru_cache

    @lru_cache(None)
    def capped(v, i, j, s, u):
        return min(min(rank(v, a), i)+min(rank(v, a), j)
                   + sum(value for e, value in zip(s, u) if e not in a)
                   for a in subsets(s))

    def test(d, h, u):
        def c(v, s):
            return capped(v, d[v], h[v], tuple(s), tuple(u[e] for e in s))
        for v in V:
            if c(v, heads[v]) != d[v]+h[v]:
                return False
        for x in X:
            demand = int(root(d).isdisjoint(x))+int(root(h).isdisjoint(x))
            if demand and sum(c(v, [i for i in heads[v] if arcs[i][0] not in x])
                              for v in x) < demand:
                return False
        return True

    count = good = 0
    for d, h in product(fam, repeat=2):
        exact = set()
        for f, g in product(fam[d], fam[h]):
            exact.update(product(*(range(int(e in f)+int(e in g), 3) for e in range(7))))
        for u in caps:
            assert (u in exact) == test(d, h, u), (d, h, u)
            count += 1
        good += len(exact)
    print("ordered profiles", len(fam)**2, "capacity tests", count, "feasible", good)


def objectives(edges, roots, orders):
    # Preorder nodes of the entire yes/no tree. Each forest has a 0/1
    # vector of yes decisions, with zeros at nodes off its path.
    nodes, paths = [], {}
    for j, r in enumerate(roots):
        def visit(reached, untested, forest, decisions):
            if reached == V | r:
                paths[j, forest] = decisions
                return
            for i in untested:
                tail, head = edges[i]
                if tail in reached and head not in reached:
                    pos = len(nodes)
                    nodes.append((j, i))
                    rest = [t for t in untested if t != i]
                    visit(reached | {head}, rest, forest | {i}, decisions | {pos})
                    visit(reached, rest, forest, decisions)
                    break
        visit(r, orders, frozenset(), frozenset())
    return nodes, paths


def columns(free, rev):
    n = 5 if free else 7
    profiles = [(0, 2, 1), (1, 1, 1), (1, 2, 0), (0, 2, 1)]
    dummy = [(3, v) for v in V for _ in range(b[v])] if free else []
    edges = arcs[:n]+dummy
    roots = [frozenset({3})] if free else [root(d) for d in profiles]
    order = list(range(len(edges)))
    nodes, paths = objectives(edges, roots, order[::-1] if rev else order)
    visible = {}
    alternatives = 0
    for f in legal(n):
        for j in range(len(roots)):
            if not free and profile(f) != profiles[j]:
                continue
            v = tuple(int(i == j) for i in range(len(roots))) + tuple(int(i in f) for i in range(n))
            for aux in subsets(range(n, len(edges))):
                lifted = f | set(aux)
                if free and any(sum(edges[i][1] == a for i in lifted) != b[a] for a in V):
                    continue
                for key, path in paths.items():
                    label, tree = key
                    if label != j or not tree <= lifted:
                        continue
                    assert len(lifted-tree) <= 1
                    # At most one residual arc, so layer totals determine
                    # every residual weight. Ignore inferior decorations.
                    score = (tuple(int(i in aux) for i in range(n, len(edges)))
                             + tuple(int(i in path) for i in range(len(nodes)))
                             + tuple(int(k == key and i in lifted-tree)
                                     for k in paths for i in order))
                    visible[v] = max(score, visible.get(v, ()))
                    alternatives += 1
    expected = sum(1 if free else profiles.count(profile(f)) for f in legal(n))
    assert len(visible) == expected
    return visible, alternatives


def eliminate(a, cols):
    # Fraction-free elimination with row interchanges. All orders and
    # signs refer to integer arithmetic, with no numerical tolerance.
    pivots, prev, sign = [], 1, 1
    for j in range(cols):
        i = len(pivots)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        if k != i:
            a[i], a[k] = a[k], a[i]
            sign *= -1
        val = a[i][j]
        for k in range(i+1, len(a)):
            for h in range(j+1, len(a[k])):
                z = val*a[k][h] - a[k][j]*a[i][h]
                assert z % prev == 0
                a[k][h] = z//prev
            a[k][j] = 0
        pivots.append(j)
        prev = val
    return pivots, prev*sign


def triangulate(free, rev):
    configs, alts = columns(free, rev)
    full = list(configs)
    co, _ = eliminate([list(v) for v in full], len(full[0]))
    r = len(co)
    points = [[v[i] for i in co] for v in full]
    # An (r+1)-order determinant with one last binary objective
    # column has absolute value at most (r+1)! by Leibniz expansion.
    from math import factorial
    radix = factorial(r+1)+2
    scores = []
    for bits in configs.values():
        z = 0
        for bit in bits:
            z = z*radix+bit
        scores.append(z)
    singular = lower = 0
    for ids in combinations(range(len(full)), r):
        a = [points[i]+[scores[i]] for i in ids]
        piv, det = eliminate(a, r)
        if len(piv) < r:
            singular += 1
            continue
        prices = [0]*r
        for j in reversed(range(r)):
            z = abs(det)*a[j][-1]-sum(a[j][i]*prices[i] for i in range(j+1,r))
            assert z % a[j][j] == 0
            prices[j] = z//a[j][j]
        # Maximise score, or lift with height minus score.
        slack = [sum(x*y for x,y in zip(p, prices))-abs(det)*s
                 for p, s in zip(points, scores)]
        assert all(slack[i] == 0 for i in ids)
        if min(slack) < 0:
            continue
        assert slack.count(0) == r and abs(det) == 1, (ids, det, slack)
        lower += 1
    assert lower
    print("free" if free else "profiles", "reverse" if rev else "forward",
          "decorations", alts, "columns", len(full), "rank", r,
          "subsets", comb(len(full), r), "singular", singular, "unit lower", lower)
    return lower


def allocation():
    # Three layers on four elements, with ranks 2, 2 and 1.
    # Layer 1 is uniform, layer 2 is a partition matroid,
    # layer 3 has a loop. Enumerate base sums before using ranks.
    bases = [list(combinations(range(4), 2)),
             list(product((0, 1), (2, 3))), [(0,), (2,), (3,)]]
    masses = (2, 1, 1)
    layers = [{tuple(sum(e in b for b in seq) for e in range(4))
               for seq in product(bs, repeat=m)}
              for bs, m in zip(bases, masses)]
    by_total = {}
    for rows in product(*layers):
        y = tuple(map(sum, zip(*rows)))
        by_total.setdefault(y, []).append(sum(rows, ()))
    copies = [sum(1 << (4*j+e) for j in range(3)) for e in range(4)]
    entries = range(12)
    masks = range(1 << 12)

    def f(t):
        a, b, c = (t >> j & 15 for j in (0, 4, 8))
        return (2*min(2, a.bit_count())+int(bool(b & 3))
                + int(bool(b & 12))+int(bool(c & 13)))

    forced = [tuple(e for e, c in enumerate(copies) if t & c == c) for t in masks]
    affected = [[t for t in masks if t >> i & 1 and i % 4 not in forced[t]]
                for i in entries]
    ranks = list(map(f, masks))
    ties = 0
    for y, options in by_total.items():
        ties += len(options) > 1
        for order in (list(entries), list(reversed(entries)),
                      sorted(entries, key=lambda i: i % 4)):
            z = list(y)
            h = [ranks[t]-sum(z[e] for e in forced[t]) for t in masks]
            assert min(h) >= 0
            result = [0]*12
            for i in order:
                inc = min(z[i % 4], min(h[t] for t in affected[i]))
                result[i] = inc
                z[i % 4] -= inc
                for t in affected[i]:
                    h[t] -= inc
            assert not any(z) and min(h) >= 0
            assert tuple(result) == max(options, key=lambda x: tuple(x[i] for i in order))
    print("layer allocations", sum(map(len, by_total.values())), "totals", len(by_total),
          "ambiguous", ties, "lexicographic comparisons", 3*len(by_total))


if __name__ == "__main__":
    for free in (False, True):
        assert triangulate(free, False) == triangulate(free, True)
    capacity()
    allocation()
