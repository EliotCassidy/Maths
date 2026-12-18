"""Exact checks for (P_D). Run python I_PD_exact.py [--random 300].
No floating point. Exhaustive up to permuting d and reversing all signs.
Each sampled ground set in random mode is also checked on ALL subfamilies.
"""
import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement
from random import Random

import networkx as nx
import numpy as np


def ground(d):
    return [s for k in (2, 3) for s in combinations(range(len(d)), k)
            if sum(d[i] for i in s) == 0]


def bases(rows, k):
    """Enumerate independent k-subsets with all their signed k-minors.

    Expand on the last row, skipping dependent prefixes. The output signs
    are ordinary determinants with the rows/columns in increasing order.
    """
    n = len(rows[0])
    cols = [list(combinations(range(n), j)) for j in range(k + 1)]
    terms = []
    for j in range(1, k + 1):
        lookup = {s: i for i, s in enumerate(cols[j-1])}
        terms.append([[(lookup[s[:i] + s[i+1:]], (-1)**(j-1-i), c)
                       for i, c in enumerate(s)] for s in cols[j]])

    def extend(start, mask, minors, j):
        if j == k:
            yield mask, dict(zip(cols[k], minors))
            return
        for b in range(start, len(rows) - k + j + 1):
            v = rows[b]
            new = [sum(sign * minors[a] for a, sign, i in term if v[i])
                   for term in terms[j]]
            if any(new):
                yield from extend(b + 1, mask | (1 << b), new, j + 1)

    yield from extend(0, 0, [1], 0)


def upward(flags):
    """Flag every superset of every flagged mask, in place."""
    step = 1
    while step < len(flags):
        block = flags.reshape(-1, 2 * step)
        block[:, step:] |= block[:, :step]
        step *= 2


def check(d, sets):
    n, m = len(d), len(sets)
    stats = Counter()
    if m < n - 1:
        return stats
    rows = [tuple(int(i in s) for i in range(n)) for s in sets]
    # Drop the last column (d[-1] != 0). Append ones for affine rank.
    aug = [r[:-1] + (1,) for r in rows]
    full, high, inconsistent = np.zeros((3, 1 << m), dtype=bool)
    flats = {}
    for mask, minors in bases(rows, n - 2):
        high[mask] = True
        # Cofactors give a normal in the first n-1 coordinates.
        h = [(-1)**i * minors[tuple(j for j in range(n-1) if j != i)]
             for i in range(n-1)] + [0]
        vals = [sum(h[i] for i in s) for s in sets]
        pos = sum(1 << b for b, x in enumerate(vals) if x > 0)
        neg = sum(1 << b for b, x in enumerate(vals) if x < 0)
        off = pos | neg
        for b, x in enumerate(vals):
            if x:
                full[mask | (1 << b)] = True
        if off in flats:
            continue
        good = len({abs(x) for x in minors.values() if x}) == 1
        flats[off] = (pos, neg, good)
        if good:
            # Independently check M3 and the magnitude restrictions.
            dets = [abs(d[i]*h[j] - d[j]*h[i]) for i, j in combinations(range(n), 2)]
            assert len(set(dets) - {0}) == 1
            lines = {}
            for i, x in enumerate(d):
                sign = 1 if x > 0 else -1
                lines.setdefault((abs(x), sign*h[i]), []).append(i)
            weights = sorted(a for a, b in lines)
            assert len(lines) == 2 or (len(lines) == 3 and sum(weights[:2]) == weights[2])
            assert weights.count(2) == 1
            if 3 in map(abs, d):
                assert weights == [1, 2, 3]
            for s, val in zip(sets, vals):
                if val and len(s) == 3:
                    assert any((d[i], h[i]) == (d[j], h[j]) and abs(d[i]) == 1
                               for i, j in combinations(s, 2))
    if not full.any():
        return stats
    for mask, _ in bases(aug, n):
        inconsistent[mask] = True
    for flags in (full, high, inconsistent):
        upward(flags)
    candidates = np.flatnonzero(full & ~inconsistent)
    stats['eligible'] = len(candidates)
    stats['dependent'] = sum(int(a).bit_count() >= n for a in candidates)
    # A supporting flat is a facet exactly when the rows on it have
    # rank n-2. Discard a family only after finding an actual bad facet.
    for off, (pos, neg, good) in sorted(flats.items(), key=lambda x: -x[0].bit_count()):
        if good:
            continue
        facet = high[candidates & ~off] & (((candidates & pos) == 0) |
                                           ((candidates & neg) == 0))
        candidates = candidates[~facet]
        if not len(candidates):
            break
    for a in candidates:
        family = [s for b, s in enumerate(sets) if int(a) >> b & 1]
        assert list(map(abs, d)).count(2) == 1 and 3 not in map(abs, d), (d, family)
        t = next(i for i, x in enumerate(d) if abs(x) == 2)
        edges = [tuple(i for i in s if i != t) for s in family]
        assert all(len(e) == 2 for e in edges) and len(set(edges)) == len(edges)
        graph = nx.Graph(edges)
        assert len(graph) == n-1 and not nx.is_bipartite(graph)
        for v in graph:
            assert nx.is_bipartite(graph.subgraph(set(graph) - {v}))
        assert nx.is_connected(graph) and all(k == 2 for _, k in graph.degree)
        assert len(family) == n-1 and len(family) % 2, (d, family)
        stats['regular'] += 1
    return stats


def exhaustive():
    for n in range(3, 8):
        total = Counter()
        for d in combinations_with_replacement((-3, -2, -1, 1, 2, 3), n):
            if d > tuple(-x for x in reversed(d)):
                continue
            if set(map(abs, d)) in ({1, 2}, {1, 2, 3}):
                total.update(check(d, ground(d)))
        print(n, dict(total), flush=True)


def sampled(count):
    rng = Random(20261218)
    total = Counter()
    while total['samples'] < count:
        n = rng.randint(8, 10)
        d = tuple(rng.choice((-2, -1, -1, 1, 1, 2, rng.choice((-3, 3)))) for _ in range(n))
        if set(map(abs, d)) not in ({1, 2}, {1, 2, 3}):
            continue
        pool = ground(d)
        if len(pool) < n:
            continue
        total.update(check(d, rng.sample(pool, min(n + 2, len(pool)))))
        total['samples'] += 1
    print('sampled', dict(total))


if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('--random', type=int, default=0)
    count = args.parse_args().random
    if count:
        sampled(count)
    else:
        exhaustive()
