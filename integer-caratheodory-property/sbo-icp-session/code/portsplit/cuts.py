"""Enumerate cut minima and compare them to all orientation multisets."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")


def add(seq):
    return tuple(map(sum, zip(*seq)))


@lru_cache(None)
def triples(s):
    return [c for c in product(range(s+1), repeat=3) if sum(c) == 2*s]


def run(name, arcs, counts, hubs, last):
    # Bits record selection at the first end. Terminal order at a hub
    # follows the given list of edges, with opposite pairs 01, 02, 03.
    ports = [[(i, v == b) for i, (a, b) in enumerate(arcs) if v in (a, b)]
             for v in range(len(counts))]
    assert len(ports[0]) == len(ports[-1]) == 2
    assert all(len(ports[h]) == 4 and counts[h] == 2 for h in hubs)
    labels = [[0] if j == 0 else [1] if j == len(counts)-1 else
              range(8 if j in hubs else 2) for j in range(len(counts))]
    cuts = set()
    for assignment in product(*labels):
        side = {}
        N = 0
        charges = []
        for v, (state, p) in enumerate(zip(assignment, ports)):
            if state < 2:
                side.update({(i, rev): state for i, rev in p})
                if not state:
                    N += counts[v]
            else:
                N += 1
                inside = {0, state//2}
                if state % 2:
                    inside = set(range(4))-inside
                side.update({bit: int(j not in inside) for j, bit in enumerate(p)})
                charges.append((hubs.index(v), state//2-1, int(0 in inside)))
        E, cross = 0, []
        for i in range(len(arcs)):
            a, b = side[i, False], side[i, True]
            E += (a == b == 0)
            if a != b:
                cross.append((i, a))
        # m = 2 - E + N - number of unpaid crossing edges = 1.
        unpaid = 1-E+N
        if 0 <= unpaid <= len(cross):
            for paid in combinations(cross, len(cross)-unpaid):
                cuts.add((paid, tuple(charges)))
    # Discard sums containing another sum (all terms nonnegative).
    minimal = []
    for terms in sorted({frozenset(p+c) for p, c in cuts}, key=len):
        if not any(t <= terms for t in minimal):
            minimal.append(terms)
    assert minimal

    def table(y, k):
        v = [tuple(k-y[i] if rev else y[i] for i, rev in p) for p in ports]
        return v, [tuple(v[h][0]+a-k for a in v[h][1:]) for h in hubs]

    columns = []
    for f in product(range(2), repeat=len(arcs)):
        v, d = table(f, 1)
        if any(sum(x) != c for x, c in zip(v[1:-1], counts[1:-1])):
            continue
        j = sum(v[0])
        assert j+sum(v[-1]) == 2
        columns.append((f, int(j == 2), v[0][0]*v[-1][0],
                        tuple(max(0, a) for row in d for a in row)))
    print(name, 'columns', len(columns), 'cuts', len(cuts), 'minimal', len(minimal))
    for k in range(2, last+1):
        solutions = defaultdict(set)
        for group in combinations_with_replacement(columns, k):
            f, z, t, e = zip(*group)
            if sum(z) <= sum(1 for g in f if not any(g[i] ^ rev for i, rev in ports[0])):
                solutions[add(f)].add((sum(z), sum(t), add(e)))
        stats = Counter()
        for y, cases in solutions.items():
            v, d = table(y, k)
            q = sum(v[0])
            assert q <= k
            S = [min(min(v[h]), k-max(v[h])) for h in hubs]
            for caps in product(*(triples(s) for s in S)):
                limit = tuple(c+max(0, a) for row, cap in zip(d, caps) for a, c in zip(row, cap))
                actual = defaultdict(set)
                for z, t, e in cases:
                    if all(a <= b for a, b in zip(e, limit)):
                        actual[z].add(t)
                def cost(term):
                    if len(term) == 2:
                        i, rev = term
                        return k-y[i] if rev else y[i]
                    h, j, rev = term
                    return caps[h][j]+max(0, (-1 if rev else 1)*d[h][j])
                top = min(sum(map(cost, cut)) for cut in minimal)
                assert set(actual) == set(range(top+1))
                hi = min(v[0][0]-top, v[-1][0]-k+q-top)
                # The single mass is q-2*top. On the sink side the
                # empty group contributes k-q+top to each selected end.
                lo = max(0, v[0][0]+v[-1][0]-k)
                assert actual[top] == set(range(lo, hi+1)), (y, caps, top, actual, lo, hi)
                stats['cases'] += 1
                stats['flexible'] += hi > lo
                stats['strict'] += top < min(*v[0], *(k-x for x in v[-1]))
                if all(any(len(t) == 3 for t in cut) or sum(map(cost, cut)) > top
                       for cut in minimal):
                    stats['needs hub'] += 1
        print(k, sorted(stats.items()), flush=True)


run('parallel', [(0,1), (0,2), (1,3), (2,3), (3,5), (3,6),
                 (1,4), (2,4), (4,5), (4,6), (5,7), (6,7)],
    [0, 2, 1, 2, 2, 1, 2, 0], [3, 4], 5)
run('bypass', [(0,1), (0,2), (1,3), (2,3), (3,4), (3,5),
               (1,4), (5,2), (4,6), (5,6)],
    [0, 1, 2, 2, 2, 1, 0], [3], 6)
