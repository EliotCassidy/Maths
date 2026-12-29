"""Cross-check tight parts and extensions against independently generated full groups."""
from collections import defaultdict
from itertools import combinations
import check


def families(pool):
    """Match or leave out the least unused point."""
    if not pool:
        yield ()
        return
    x = min(pool)
    rest = pool - {x}
    yield from families(rest)
    for y in sorted(rest):
        for pairs in families(rest - {y}):
            yield (frozenset([x, y]),) + pairs


def full_stars(n, r):
    ground = frozenset(range(n))
    for k in (r-1, r, r+1):
        for c in combinations(range(n), k):
            center = frozenset(c)
            if k == r:
                yield [center]
                continue
            pool = center if k > r else ground - center
            for marks in families(pool):
                yield [center] + [center ^ m for m in marks]


def audit(n, r):
    check.n, check.r = n, r
    check.V, check.E = (1 << r)-1, (1 << n)-1
    v = set(range(r))
    by_tight = defaultdict(set)
    by_row = defaultdict(set)
    for rows in full_stars(n, r):
        gaps = [r - (2 if len(t) == r-1 else 1) - len(t & v) for t in rows]
        masks = [sum(2**i for i in t) for t in rows]
        group = frozenset(masks)
        for t in group:
            by_row[t].add(group)
        if min(gaps) == 0:
            part = frozenset(t for t, d in zip(masks, gaps) if d == 0)
            by_tight[part].add(group)
    assert set(by_tight) == set(map(frozenset, check.tight_groups()))
    for part, groups in by_tight.items():
        assert groups == set(map(frozenset, check.extensions(tuple(part), (), True)))
    # With no condition on tightness the extension problem depends only on row size.
    for k in (r-1, r, r+1):
        t = (1 << k)-1
        assert by_row[t] == set(map(frozenset, check.extensions((t,), (), False)))
    print('AUDIT', n, r, 'tight parts', len(by_tight), 'completions', sum(map(len, by_tight.values())))


for size, rank in [(10, 4), (10, 6), (10, 5), (11, 5), (11, 6)]:
    audit(size, rank)
