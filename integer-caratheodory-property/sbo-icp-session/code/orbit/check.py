"""Finite obstruction test for Theorem 75. All coordinates and masks are integers."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import gcd



def direction(s):
    return s[2:]


def high(s, mode):
    if mode == 'zero':
        return direction(s)
    a, b, _, x, y = s
    if mode[0] == 'base':
        return x, y, mode[1]*(b-a)-x-y
    return x, y


def add(S):
    return tuple(map(sum, zip(*S)))


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w-z*v, z*u-x*w, x*v-y*u


def color(e):
    return sum((x % 2) << i for i, x in enumerate(e))


def primitive_color(e):
    g = gcd(*e)
    assert g > 0
    return color(tuple(x//g for x in e))


def signatures(m, mode):
    """Select two or three distinct shapes with the required mass."""
    by_cost = defaultdict(list)
    for cost in range(3, m-2):
        for a in range(1, (cost-1)//2+1):
            b = cost-2*a
            if mode == 'zero':
                if a == b:
                    for bits in product(range(-a, b+1), repeat=3):
                        if any(bits):
                            by_cost[cost].append((a, b)+bits)
                continue
            scale = mode[1] if mode[0] == 'free' else 1
            if (b-a) % scale:
                continue
            for x, y in product(range(-a, b+1), repeat=2):
                s = a, b, (b-a)//scale, x, y
                if any(direction(s)) and all(-a <= t <= b for t in high(s, mode)):
                    by_cost[cost].append(s)

    def visit(left, n, low, prefix):
        if n == 1:
            for s in by_cost[left]:
                if s > low:
                    yield prefix+(s,)
            return
        for cost in range(3, left-3*(n-1)+1):
            for s in by_cost[cost]:
                if s > low:
                    yield from visit(left-cost, n-1, s, prefix+(s,))

    for n in (2, 3):
        yield from visit(m, n, (), ())


def splits(S):
    for k in range(1, len(S)+1):
        for T in combinations(S, k):
            yield T, tuple(s for s in S if s not in T)


def initial(S):
    D = tuple(map(direction, S))
    z = cross(D[0], D[1])
    if len(S) == 3:
        if not dot(z, D[2]):
            return 0
        mask = 254
    else:
        if not any(z) or all(not color(e) for e in D):
            return 0
        n = primitive_color(z)
        mask = sum(1 << j for j in range(1, 8) if (n & j).bit_count() % 2 == 0)
    has_move = False
    for T, _ in splits(S):
        e = add(map(direction, T))
        mask &= ~(1 << primitive_color(e))
        has_move |= color(e) == 0
    return mask if has_move else 0


@cache
def tables(a, b):
    """Each row corresponds to a new component, each column to an old one."""
    if not b:
        return ((),) if not any(a) else ()
    result = []
    for row in product(*(range(min(u, b[0])+1) for u in a)):
        if sum(row) == b[0]:
            rest = tuple(u-v for u, v in zip(a, row))
            for tail in tables(rest, b[1:]):
                result.append((row,)+tail)
    return tuple(result)


@cache
def inverse(S):
    D = tuple(map(direction, S))
    co = tuple(cross(D[i-2], D[i-1]) for i in range(3))
    det = dot(co[0], D[0])
    assert det
    if det < 0:
        co = tuple(tuple(-x for x in v) for v in co)
    return abs(det), co


def safe(T, U, N, M, h):
    """Stop a single ray at the first zero. Test all forced triples there."""
    if len(T)+len(U) < 3:
        return True
    det, co = inverse(T+U)
    sizes = [s[h-1] for s in T]
    for n, row in zip(N, M):
        q = tuple(dot(v, direction(n)) for v in co)
        inc = row+(0,)*len(U)
        f = max((-2//h)*min(q),
                (2//(3-h))*max(x+det*bool(t) for x, t in zip(q, inc)))
        assert f > 0
        if 3*f <= 2*det or 2*max(q) >= (3-h)*f:
            return False
        for i, x in enumerate(q):
            if -2*x == h*f and (i >= len(T) or row[i] < sizes[i]):
                return False
    return True


def allowed(T, U, N):
    for M in tables(tuple(s[0] for s in T), tuple(s[1] for s in N)):
        if safe(T, U, N, M, 1) and safe(N, U, T, tuple(zip(*M)), 2):
            yield M


def graph(live):
    incoming = defaultdict(list)
    moves = defaultdict(list)
    for S in live:
        for T, U in splits(S):
            a, b, *z = add(T)
            if len(S) == 3 or not color(z):
                incoming[U, (a, b, *z)].append((S, T))
            if not color(z):
                moves[S].append((T, U, ((a+b)//2, a)+tuple(-x//2 for x in z)))
        assert moves[S]
    return {S: [(T, U, incoming[U, dest]) for T, U, dest in moves[S]] for S in live}


def descend(live, G, rays):
    """For every even selection there must be a successor with the same j."""
    known = {}
    while True:
        before = live.copy()
        for S in before:
            mask = live[S]
            for T, U, options in G[S]:
                union = 0
                for Q, N in options:
                    bits = live.get(Q, 0) & mask & ~union
                    if not bits:
                        continue
                    if rays:
                        key = T, U, N
                        if key not in known:
                            known[key] = any(allowed(T, U, N))
                        if not known[key]:
                            continue
                    union |= bits
                    if union == mask:
                        break
                mask &= union
                if not mask:
                    break
            if mask:
                live[S] = mask
            else:
                del live[S]
        if before == live:
            return


def lift(live, G, mode, axis):
    """Refine the states with the actual A totals on one binary coordinate."""
    def delta(s):
        return high(s, mode)[axis]

    def values(s):
        a, b = s[:2]
        return range(max(0, -delta(s)), min(a, b-delta(s))+1)

    lifted = {}
    for S in live:
        for counts in product(*map(values, S)):
            lifted[S, counts] = live[S]

    edges = defaultdict(list)
    for S in live:
        for T, U, options in G[S]:
            step = defaultdict(set)
            for Q, N in options:
                if not (live[S] & live.get(Q, 0)):
                    continue
                for M in allowed(T, U, N):
                    for cells in product(*(range(v+1) for row in M for v in row)):
                        src = tuple(sum(cells[i::len(T)]) for i in range(len(T)))
                        rows = (cells[i:i+len(T)] for i in range(0, len(cells), len(T)))
                        dst = tuple(sum(row)-delta(s) for row, s in zip(rows, N))
                        if all(v in values(s) for s, v in zip(N, dst)):
                            step[src].add((Q, N, dst))
            edges[S].append((T, U, step))
    while True:
        before = lifted.copy()
        for S, counts in before:
            h = dict(zip(S, counts))
            mask = lifted[S, counts]
            for T, U, step in edges[S]:
                union = 0
                for Q, N, dst in step[tuple(h[s] for s in T)]:
                    k = dict(zip(N, dst))
                    out = tuple(h[s] if s in U else k[s] for s in Q)
                    union |= lifted.get((Q, out), 0)
                mask &= union
            if mask:
                lifted[S, counts] = mask
            else:
                del lifted[S, counts]
        if before == lifted:
            break
    result = defaultdict(int)
    for (S, _), mask in lifted.items():
        result[S] |= mask
    return dict(result)


def verify(m, mode):
    live = {S: v for S in signatures(m, mode) if (v := initial(S))}
    counts = [len(live)]
    G = graph(live)
    descend(live, G, False)
    counts.append(len(live))
    G = graph(live)
    descend(live, G, True)
    counts.append(len(live))
    for axis in range(2 if mode[0] == "free" else 3):
        if live:
            live = lift(live, graph(live), mode, axis)
        counts.append(len(live))
    print(mode, m, *counts, flush=True)
    inverse.cache_clear()
    return live


if __name__ == '__main__':
    assert __debug__
    for m in range(9, 16):
        for scale in (1, 2, 4, 8):
            assert not verify(m, ('free', scale))
    for m in (9, 12):
        assert not verify(m, 'zero')
    for m in (16, 17):
        for r in range(1, 5-m, -1):
            assert not verify(m, ('base', r))
