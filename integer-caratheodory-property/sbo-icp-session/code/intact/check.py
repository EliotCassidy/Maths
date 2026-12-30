"""Exact search for short lists of partition sums, with no bound on period."""
from collections import Counter
from itertools import combinations, product
from math import gcd


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(a, c):
    return tuple(x*c for x in a)


def total(vs):
    return tuple(map(sum, zip(*vs)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w-z*v, z*u-x*w, x*v-y*u


def det(E):
    if len(E) == 2:
        (x, y), (a, b) = E
        return x*b-y*a
    return dot(cross(E[0], E[1]), E[2])


def cramer(E, y):
    return tuple(det(E[:i]+(y,)+E[i+1:]) for i in range(len(E)))


def minors(E):
    return tuple(det(tuple(tuple(v[i] for i in I) for v in E))
                 for I in combinations(range(len(E[0])), len(E)))


def directions(p, t):
    return tuple(sub(g[b], g[a])
                 for g, (a, b) in zip(p, t))


def extend(p, state, after):
    """Update the formal vector space, clearing denominators uniformly."""
    h, d = len(p), len(p[0][0])
    fresh = [i for i, (g, (c, _)) in enumerate(zip(p, after)) if c == len(g)]
    n = d+max(0, len(fresh)-1)
    groups = [[v+(0,)*(n-d) for v in group] for group in p]
    r = (0,)*n
    for i, ((a, b), (c, e)) in enumerate(zip(state, after)):
        if e == b:
            assert c == a
            continue
        assert e == a and c != a
        g = groups[i]
        r = add(r, add(g[a], g[b]))
        if i in fresh:
            if i == fresh[-1]:
                continue
            g.append(tuple(int(t == d+fresh.index(i)) for t in range(n)))
        r = sub(r, mul(g[c], 2))
    if fresh:
        groups = [[mul(v, 2) for v in group] for group in groups]
        groups[fresh[-1]].append(r)
    elif any(r):
        if d == h:
            return None
        i = next(i for i, x in enumerate(r) if x)

        def project(v):
            w = sub(mul(v, r[i]), mul(r, v[i]))
            return w[:i]+w[i+1:]

        groups = [[project(v) for v in group] for group in groups]
        if any(len(set(g)) != len(g) for g in groups):
            return None
    return tuple(map(tuple, groups))


def representation(groups, target):
    """Find nonnegative weights of total 3 per group by exact basis solves."""
    d = len(target)
    for sizes in product(*(range(1, len(g)+1) for g in groups)):
        if sum(sizes) != len(groups)+d:
            continue
        for parts in product(*(combinations(g, s) for g, s in zip(groups, sizes))):
            E = tuple(sub(v, t[0]) for t in parts for v in t[1:])
            D = det(E)
            if not D:
                continue
            rhs = sub(target, mul(total(t[0] for t in parts), 3))
            weights = iter(mul(cramer(E, rhs), 1 if D > 0 else -1))
            result = []
            for t in parts:
                row = [next(weights) for v in t[1:]]
                row = [3*abs(D)-sum(row)]+row
                if min(row) < 0:
                    break
                result.extend(mul(v, x) for v, x in zip(t, row))
            else:
                assert total(result) == mul(target, abs(D))
                return True
    return False


def triple(p):
    """Discard only on a verified real representation with a whole triple."""
    h = len(p)
    if len(p[0][0]) != h:
        return False
    W = total(g[1] for g in p)
    for i, g in enumerate(p):
        others = p[:i]+p[i+1:]
        targets = [sub(W, mul(v, 3)) for v in g]
        # Cheap necessary interval tests before searching for a certificate.
        edges = [sub(x, y) for t in others for x, y in combinations(t, 2)]
        for t in combinations(edges, h-1):
            n = cross(*t) if h == 3 else (-t[0][1], t[0][0])
            values = [[dot(n, v) for v in group] for group in others]
            lo = 3*sum(map(min, values))
            hi = 3*sum(map(max, values))
            targets = [v for v in targets if lo <= dot(n, v) <= hi]
            if not targets:
                break
        if any(representation(others, y) for y in targets):
            return True
    return False


def search(h, budget):
    """Visit one representative for each necessary initial step type."""
    counts = Counter()
    leaves = []

    def visit(p, state, previous, maximum):
        counts[len(previous)] += 1
        left = budget-sum(map(len, p))
        choices = [[(a, b)]+[(c, a) for c in range(len(g)+int(left > 0)) if c != a]
                   for g, (a, b) in zip(p, state)]
        for after in product(*choices):
            if sum(c == len(g) for g, (c, _) in zip(p, after)) > left:
                continue
            changes = sum(c not in pair for pair, (c, _) in zip(state, after))
            if not 1 <= changes <= maximum:
                continue
            if not previous and (changes < 2 or after != tuple(sorted(after, reverse=True))):
                continue
            closes = bool(previous and after == previous[0])
            if not closes and any(all(set(x) == set(y) for x, y in zip(after, old))
                                  for old in previous):
                continue
            q = extend(p, state, after)
            path = previous+(state,)
            if not q or not all(any(minors(directions(q, t))) for t in path+(after,)):
                continue
            if triple(q):
                continue
            if closes:
                leaves.append((q, path))
            else:
                visit(q, after, path, maximum if previous else changes)

    p = tuple(((0,)*h, tuple(int(i == j) for j in range(h))) for i in range(h))
    visit(p, ((0, 1),)*h, (), h)
    print("groups", h, "budget", budget, "prefix counts", sorted(counts.items()),
          "closed lists", len(leaves), flush=True)
    return leaves


def primitive(v):
    d = gcd(*v)
    return tuple(x//d for x in v) if d else v


def possible(rows):
    """Fourier-Motzkin for strict homogeneous inequalities (positive dot product)."""
    while rows:
        n = len(next(iter(rows)))
        if (0,)*n in rows:
            return False

        def cost(i):
            return sum(u[i] > 0 for u in rows)*sum(u[i] < 0 for u in rows)

        i = min(range(n), key=cost)
        pos = [u for u in rows if u[i] > 0]
        neg = [u for u in rows if u[i] < 0]

        def drop(a):
            return a[:i]+a[i+1:]

        reduced = {drop(u) for u in rows if not u[i]}
        for x in pos:
            for y in neg:
                v = primitive(drop(sub(mul(y, x[i]), mul(x, y[i]))))
                if not any(v) or mul(v, -1) in reduced:
                    return False
                reduced.add(v)
        rows = reduced
    return True


def systems_after(p, state, old_systems, first):
    """The same functional on minors has to work at every state."""
    E = directions(p, state)
    d = minors(E)
    for sign in ((1,) if first else (1, -1)):
        systems = [u | {mul(d, sign)} for u in old_systems]
        for j, (g, (a, b)) in enumerate(zip(p, state)):
            for k, v in enumerate(g):
                if k in (a, b):
                    continue
                q = [minors(E[:i]+(sub(v, g[a]),)+E[i+1:]) for i in range(3)]
                hi = [sub(mul(q[j], 3), d)]
                lo = [sub(d, mul(q[j], 3))]
                for i in range(3):
                    if i != j:
                        hi.extend((sub(q[j], q[i]), add(mul(q[j], 2), q[i])))
                        lo.extend((add(sub(d, q[j]), q[i]), sub(sub(d, q[j]), mul(q[i], 2))))
                alternatives = [{primitive(mul(x, sign)) for x in branch} for branch in (hi, lo)]
                systems = [old | branch for old in systems for branch in alternatives
                           if possible(old | branch)]
        yield from systems


def ray_test(p, path):
    systems = [set()]
    for i, t in enumerate(path):
        systems = list(systems_after(p, t, systems, i == 0))
        if not systems:
            return i+1
    raise AssertionError("unresolved systems")


def parity(v):
    return sum((x % 2) << i for i, x in enumerate(v))


def lattice_test(p, path):
    """Formal dimension three. Test odd index and all seven possible collapses."""
    V = [x for g in p for x in g if any(x)]
    scale = gcd(*(det(z) for z in combinations(V, 3)))
    B = next(z for z in combinations(V, 3) if abs(det(z)) == scale)
    assert all(x % scale == 0 for v in V for x in cramer(B, v))
    q = tuple(tuple(tuple(x//det(B) for x in cramer(B, v)) for v in g) for g in p)
    X = []
    remaining = set(range(1, 8))
    for state in path:
        E = directions(q, state)
        X.append(total(g[a] for g, (a, _) in zip(q, state)))
        for size in (1, 2, 3):
            for subset in combinations(E, size):
                remaining.discard(parity(primitive(total(subset))))
    for x, y in combinations(X, 2):
        remaining.discard(parity(primitive(sub(x, y))))
    assert not remaining

    # Seek p_i = z/2 in one hull with W-3p_i covered by the other groups.
    Q = tuple(tuple(mul(v, 2) for v in g) for g in q)
    W = total(g[1] for g in Q)
    witnesses = {}
    for i, g in enumerate(Q):
        for d in (2, 4, 6, 8, 10):
            for weights in product(range(d+1), repeat=len(g)-1):
                if sum(weights) > d:
                    continue
                assert not any(g[0])
                v = total(mul(x, a) for x, a in zip(g[1:], weights))
                if any(x % d for x in v):
                    continue
                z = tuple(x//d for x in v)
                c = parity(z)
                if c and c not in witnesses:
                    if representation(Q[:i]+Q[i+1:], sub(W, mul(z, 3))):
                        witnesses[c] = (i, d, weights)
    assert set(witnesses) == set(range(1, 8))
    return witnesses


if __name__ == '__main__':
    assert __debug__
    assert not search(2, 8)
    assert not search(3, 9)
    cases = search(3, 10)
    for p, path in cases:
        masks = [sum(1 << j for j in range(3) if a[j] != b[j])
                 for a, b in zip(path, path[1:]+path[:1])]
        d = len(p[0][0])
        if d == 4:
            assert ray_test(p, path) == 1
            print(masks, "ray systems infeasible")
        else:
            assert d == 3
            witnesses = lattice_test(p, path)
            print(masks, "no outside parity, half-point witnesses", len(witnesses))
    print("survivors 0")
