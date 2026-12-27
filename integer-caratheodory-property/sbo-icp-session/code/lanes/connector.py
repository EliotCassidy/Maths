"""Small exact tests of the two-unit cut formula and free pairing at equality."""
from collections import defaultdict, Counter
from itertools import combinations_with_replacement, combinations


def check(name, arcs, t, b, last):
    # Source 0, last vertex t is the sink. Boundary arcs are first and last.
    E = range(len(arcs))
    cuts = set()
    for m in range(1, 1 << t, 2):
        out = {i for i, (a, c) in enumerate(arcs) if m >> a & 1 and not m >> c & 1}
        inc = {i for i, (a, c) in enumerate(arcs) if m >> c & 1 and not m >> a & 1}
        # Pick O minus P and Q together by their prescribed total size.
        r = len(out) - 1 - sum(x for j, x in enumerate(b) if m >> j & 1)
        if r >= 0:
            for C in combinations(out | inc, r):
                cuts.add(tuple(sorted((i, int(i in inc)) for i in C)))
    minimal = []
    for C in sorted(cuts, key=len):
        if not any(D.issubset(C) for D in minimal):
            minimal.append(frozenset(C))
    flows = []
    for m in range(1 << len(arcs)):
        f = tuple(m >> j & 1 for j in E)
        bal = [0]*(t+1)
        for z, (a, c) in zip(f, arcs):
            bal[a] += z
            bal[c] -= z
        if bal[1:t] == b[1:t]:
            flows.append((f, int(bal[0] == 2), int(bal[0] == 1 and f[0] and f[-2])))

    for k in range(2, last+1):
        table = defaultdict(lambda: defaultdict(set))
        for terms in combinations_with_replacement(flows, k):
            a, d, c = zip(*terms)
            table[tuple(map(sum, zip(*a)))][sum(d)].add(sum(c))
        counts = Counter()
        for y, cases in table.items():
            q = y[0]+y[1]
            top = min(sum(k-y[i] if z else y[i] for i, z in C) for C in minimal)
            assert sorted(cases) == list(range(max(0, q-k), top+1))
            lo = max(0, y[0]+y[-2]-q)
            hi = min(y[0], y[-2])-top
            assert cases[top] == set(range(lo, hi+1))
            counts['flexible'] += hi > lo
            counts['strict'] += top < min(y[0], y[1], y[-2], y[-1])
        assert counts['strict'] > 0
        print(name, 'degree', k, 'targets', len(table), 'flexible', counts['flexible'],
              'strict', counts['strict'])


if not __debug__:
    raise RuntimeError("Enable assertions")

# Two bottlenecks joined by a bypass. Reverse and complement one arc in the
# cyclic example below to add nonzero prescribed internal balances.
A = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 5), (2, 5),
     (3, 4), (5, 6), (4, 5), (4, 7), (4, 8), (6, 7), (6, 8), (7, 9), (8, 9)]
check('DAG', A, 9, [0]*10, 4)
B = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 3), (4, 5), (4, 6),
     (1, 5), (2, 6), (5, 7), (6, 7)]
check('cyclic', B, 7, [0]*8, 5)
B[3] = 3, 2
check('balances', B, 7, [0, 0, -1, 1, 0, 0, 0, 0], 5)
