"""Direct checks of the lifting, without a packing or triangulation solver."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def subsets(items, size=None):
    sizes = range(len(items)+1) if size is None else [size]
    for k in sizes:
        yield from map(frozenset, combinations(items, k))


def binary(S, n):
    return [int(e in S) for e in range(n)]


def facet(points, costs, ids):
    # Fraction-free Gauss-Jordan on a selected square submatrix.
    rows = [points[i]+[costs[i]] for i in ids]
    d = len(ids)
    prev = 1
    for j in range(d):
        p = next((p for p in range(j, d) if rows[p][j]), None)
        if p is None:
            return 0
        rows[p], rows[j] = rows[j], rows[p]
        pivot = rows[j][j]
        for k in range(d):
            if k != j:
                c = rows[k][j]
                row = [pivot*a-c*b for a, b in zip(rows[k], rows[j])]
                assert all(a % prev == 0 for a in row)
                rows[k] = [a//prev for a in row]
        prev = pivot
    coeff = [r[-1] for r in rows]
    slack = [(sum(a*b for a, b in zip(x, coeff))-prev*h)*prev
             for x, h in zip(points, costs)]
    assert all(slack[i] == 0 for i in ids)
    if min(slack) < 0:
        return -1
    assert slack.count(0) == d, "nonsimplicial"
    return abs(prev)


def check(name, points, rows):
    # Heights = negative scores. Each digit determinant has absolute
    # value <= (d+1)! by Leibniz. Evaluate in a strictly larger base.
    n, d = len(points), len(points[0])
    assert len(set(map(tuple, points))) == n
    assert all(len(p) == d and set(p) <= {0, 1} for p in points)
    base = 2*factorial(d+1)+1
    costs = [0]*n
    for yes in rows:
        costs = [base*c+int(i in yes) for i, c in enumerate(costs)]
    counts = Counter(facet(points, costs, s) for s in combinations(range(n), d))
    assert counts[1] > 0 and set(counts) <= {-1, 0, 1}
    print(name, "columns", n, "rank", d, "subsets", sum(counts.values()),
          "singular", counts[0], "off", counts[-1], "unit lower", counts[1])


def layers(groups, bases, n):
    # Lexicographic layer totals, then deletion-contraction recursively.
    # Rows identically zero or fixed by the current masses may be dropped.
    for group in groups:
        for a in range(n):
            yes = {i for i in group if a in bases[i]}
            if yes and yes != group:
                yield yes
    for group in groups:
        if len({bases[i] for i in group}) < 2:
            continue
        a = next(a for a in range(n) if len({a in bases[i] for i in group}) > 1)
        yes = {i for i in group if a in bases[i]}
        yield from layers([yes, group-yes], bases, n)


def forest_rows(arcs, roots, cols, dummy=()):
    # For each underlying column its best decoration is obtained locally.
    # First take earliest dummy slots, then first available frontier arcs.
    n = len(arcs)
    ids = set(range(len(cols)))
    chosen = [f for i, f in cols]
    rows = [{j for j in ids if a in chosen[j]} for a in dummy]
    groups = []
    rest = [None]*len(cols)
    V = set().union(*arcs)
    def visit(U, tested, group, taken):
        if not group:
            return
        if U == V:
            groups.append(group)
            for j in group:
                rest[j] = chosen[j]-taken
            return
        a = next(a for a, (u, v) in enumerate(arcs)
                 if u in U and v not in U and a not in tested)
        yes = {j for j in group if a in chosen[j]}
        rows.append(yes)
        visit(U | {arcs[a][1]}, tested | {a}, yes, taken | {a})
        visit(U, tested | {a}, group-yes, taken)
    for i, U in enumerate(roots):
        visit(U, set(), {j for j in ids if cols[j][0] == i}, set())
    return rows+list(layers(groups, rest, n))


def profiles():
    # 0 is the root. Block 1 has a parallel pair {0,1} in the matroid.
    arcs = [(0, 1), (2, 1), (2, 1), (0, 2), (1, 2), (1, 2)]
    roots = [{0}, {0, 1}]
    cols, pts = [], []
    for i, d in enumerate((2, 1)):
        for f in subsets(range(6)):
            if len(f & {0,1,2}) != d or len(f & {3,4,5}) != 2 or {0,1} <= f:
                continue
            if len(f & {1,2,4,5}) > 3:
                continue
            cols.append((i, f))
            # Recover coordinates 2,5 from layer masses and block totals.
            pts.append(binary({i}, 2)+[int(a in f) for a in (0,1,3,4)])
    check("profiles", pts, forest_rows(arcs, roots, cols))


def variable():
    # Five original arcs between two vertices, local ranks two, first
    # block with matroid-parallel 0,1. Four dummy slots with source 0.
    arcs = [(2,1)]*3+[(1,2)]*2+[(0,1)]*2+[(0,2)]*2
    pts, cols = [], []
    for f in subsets(range(5)):
        if {0,1} <= f or len(f) > 3:
            continue
        pts.append([1]+binary(f, 5))
        a, b = len(f & {0,1,2}), len(f & {3,4})
        cols.append((0, f | set(range(5, 7-a)) | set(range(7, 9-b))))
    check("variable", pts, forest_rows(arcs, [{0}], cols, range(5,9)))


def graphic():
    # All six directed arcs have endpoints 0,1. The local matroid sees
    # the six distinct edges of K4. Build spanning trees by connectivity.
    edges = list(combinations(range(4), 2))
    cols, pts = [], []
    for f in subsets(range(6), 3):
        U = {0}
        for _ in range(3):
            for a in f:
                if U.intersection(edges[a]):
                    U.update(edges[a])
        if len(U) == 4:
            cols.append((0, f))
            pts.append([1]+binary(f, 6)[:5])
    assert len(cols) == 16
    check("graphic", pts, forest_rows([(0,1)]*6, [{0}], cols))


def spanning():
    # Local uniform ranks 2,2,1. H has rank two on the three marks.
    full, witnesses, pts = [], [], []
    for f in subsets(range(8), 5):
        if len(f & {0,1,2}) != 2 or len(f & {3,4,5}) != 2:
            continue
        marks = sorted(f & {0,3,6})
        if len(marks) < 2:
            continue
        full.append(f)
        witnesses.append(frozenset(marks[:2]))
        pts.append([1]+[int(a in f) for a in (0,1,3,4,6)])
    ids = set(range(len(full)))
    groups = [{i for i in ids if witnesses[i] == t} for t in sorted(
        set(witnesses), key=lambda t: sorted(t))]
    rows = list(layers([ids], witnesses, 8))
    # Equal designated witnesses are duplicates in the first stage.
    rest = [f-t for f,t in zip(full, witnesses)]
    check("spanning", pts, rows+list(layers(groups, rest, 8)))


def completion():
    # Enumerate all labelled matroids on four elements by basis exchange.
    E = range(4)
    sets = list(subsets(E))
    matroids = []
    for r in range(5):
        for B in subsets(list(subsets(E, r))):
            if B and all(any(x-{a} | {b} in B for b in y-x)
                         for x,y in product(B, repeat=2) for a in x-y):
                rank = {s:max(len(s & b) for b in B) for s in sets}
                cl = {s:{a for a in E if rank[s | {a}] == rank[s]} for s in sets}
                matroids.append((B, cl))
    assert len(matroids) == 68
    pairs = tests = 0
    marks = [s for s in sets if len(s) <= 1]
    for (B,cl), (C,cc) in product(matroids, repeat=2):
        if not all(cl[s] <= cc[s] for s in sets):
            continue
        pairs += 1
        fibers = defaultdict(list)
        for x,y in product(B,C):
            fibers[x|y, x&y].append((x,y))
        for (u,d), opts in fibers.items():
            for a,b in product(marks, marks if B == C else [frozenset()]):
                if a|b <= u and a&b <= d:
                    assert any(a <= x and b <= y for x,y in opts)
                    tests += 1
    print("local matroids", len(matroids), "ordered quotient pairs", pairs,
          "forced distributions", tests)
    # Multiple forced elements can break distribution preservation.
    bases = list(subsets(range(1,6), 3))
    def admits(t,u):
        return any(x|y == {1,2,3,4} and x&y == {1,2} and t <= x and u <= y
                   for x,y in product(bases, repeat=2))
    assert not admits({1,2}, {3,4}) and admits({1,3}, {2,4})
    print("two forced elements: same total, both outcomes verified")


if __name__ == "__main__":
    completion()
    profiles()
    variable()
    graphic()
    spanning()
