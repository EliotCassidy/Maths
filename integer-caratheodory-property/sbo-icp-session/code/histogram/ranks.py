"""Enumerate the rank patterns on a small terminal set and check the degree matrices."""

from itertools import combinations as choose, product
from math import gcd
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")


def patterns(n):
    # 0 = loop, positive colours = parallel classes after contraction.
    for colours in product(range(n + 1), repeat=n):
        if any(c > 1 + max(colours[:i], default=0) for i, c in enumerate(colours)):
            continue
        yield colours


@cache
def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** j * v * determinant(tuple(r[:j] + r[j + 1 :] for r in rows[1:]))
        for j, v in enumerate(rows[0])
        if v
    )


def check(n):
    edges = list(choose(range(n), 2))
    good = bad = 0
    for colours in patterns(n):
        live = {x for x in colours if x}
        classes = [{i for i, c in enumerate(colours) if c == a} for a in live]
        # After subtracting the endpoint contributions, rank loss
        # equals the number of selected edges within a parallel class.
        for i, j in edges:
            r = len({colours[i], colours[j]} - {0})
            assert r == (colours[i] > 0) + (colours[j] > 0) - sum(
                i in g and j in g for g in classes
            )
        if sum(len(g) > 1 for g in classes) > 1:
            assert 0 not in colours or n >= 5
            bad += 1
        else:
            assert all(min(len(g), n - len(g)) <= 2 for g in classes)
            good += 1
    # Degree rows together with the total. Any independent column
    # set must have gcd of full-size minors one.
    rows = [tuple(int(i in e) for e in edges) for i in range(n)] + [(1,) * len(edges)]
    counts = []
    for d in range(1, n + 1):
        count = 0
        for js in choose(range(len(edges)), d):
            a = 0
            for I in choose(rows, d):
                a = gcd(a, determinant(tuple(tuple(row[j] for j in js) for row in I)))
                if a == 1:
                    break
            assert a <= 1
            count += a
        counts.append(count)
    print(n, good, bad, counts)


check(4)
check(5)
