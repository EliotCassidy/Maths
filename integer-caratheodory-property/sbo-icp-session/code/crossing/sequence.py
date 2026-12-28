"""Many genuine fractional caps in the eleven-block modules of JU+."""
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'junction'))
from hubdata import groups as unit_groups
from inputs import A, B, column, dot, facets, groups

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'switch'))
from verify import C, D, raw_outputs

G = groups()
H = facets([column(w, i) for i, g in enumerate(G) for w in g])
straight = (0, 0, -1, -1, -1, 0, 0, 0, 3, 1, 2, 1, 2, 2)
crossed = (0, -2, -1, -1, -2, -1, 0, 0, 6, 3, 4, 5, 4, 3)
assert straight in H and crossed in H
assert [len(g) for g in unit_groups()] == [90, 9, 25, 27, 25, 26]


def pair(j, x, y):
    assert x in G[2*j] and y in G[2*j+1]
    return tuple((x >> i & 1)+(y >> i & 1) for i in range(9))


half = pair(0, 58, 80)
assert half == pair(1, 56, 82)
assert tuple(2*x for x in half) == tuple(a+b for a, b in zip(pair(0, 58, 48), pair(2, 82, 88)))
both = pair(0, 29, 48)
assert both == pair(2, 52, 25)
for row, expected in [(straight, (1, 0, 0)), (crossed, (1, 2, 0))]:
    slacks = [sum(dot(row, column(w, i)) for i, w in enumerate(masks))
              for masks in [(58, 80), (29, 48)]]
    assert tuple(slacks+[dot(row, column(48, 1))]) == expected


def caps(s, k):
    x = tuple(half[i]+(s-1)*both[i]+(k-2*s)*(48 >> i & 1) for i in range(9))
    c = [Fraction(s)]*3
    for row in H:
        if not any(row[:8]):
            assert min(row) == 0 and sum(row) == 1
            continue
        u = [row[i]+row[i+1] for i in (8, 10, 12)]
        rhs = dot(x[:8], row[:8])+(k-2*s)*row[9]+s*max(u)
        assert rhs >= 0
        if min(u) < max(u):
            assert u.count(max(u)) == 2
            j = u.index(min(u))
            c[j] = min(c[j], Fraction(rhs, max(u)-min(u)))
    assert c == [s, 1, Fraction(2*s-1, 2)]
    return c


def routes():
    # Close one module at 0. Both advancing arcs have the same activity.
    arcs = {}
    for side, P in enumerate((C, D)):
        for j, (a, b) in enumerate(P):
            if (a, b) in ((5, 6), (7, 8)):
                v = 9+(side ^ int(a == 7))
                arcs[side, j, 0] = a, v
                arcs[side, j, 1] = v, b
            else:
                arcs[side, j, 0] = a, b
    labels = []
    for v in range(11):
        inc = sorted(e for e in arcs if arcs[e][1] == v)
        out = sorted(e for e in arcs if arcs[e][0] == v)
        if v == 9:
            g = dict(zip(out+inc, [0, 2, 1, 3], strict=True))
        elif len(inc) == 2:
            g = dict(zip(out+inc, [0, 3, 7, 8], strict=True))
        elif len(inc) == 1:
            g = dict(zip(inc+out, [1, 0, 2, 3], strict=True))
        else:
            g = dict(zip(out+inc, [0, 1, 2, 3], strict=True))
        labels.append(g)
    options = [(None, None), (0, 29), (1, 48), (2, 56), (3, 82), (4, 52), (5, 25)]
    for tag, diagonal in options:
        active = set()
        if tag is not None:
            active = {e for e, (a, b) in arcs.items() if a not in (9, 10)
                      and b not in (9, 10) and (a, b) in
                      [(0, 1), (0, 2), (1, 5), (2, 7), (6, 3), (8, 4), (3, 0), (4, 0)]}
            x = [set(), {0, 1, 2, 3}, {0, 1}, {2, 3}, {0, 3}, {1, 2}][tag]
            active.update(e for e, a in labels[9].items() if a in x)
            for e in labels[10]:
                outer = set(arcs[e])-{10}
                if not any(outer.issubset(arcs[f]) for f in active & labels[9].keys()):
                    active.add(e)
        assert not {arcs[e] for e in active} & {(2, 3), (2, 8), (1, 4), (1, 6)}
        for v, g in enumerate(labels):
            o = sum(1 << g[e] for e in active & g.keys() if arcs[e][0] == v)
            i = sum(1 << g[e] for e in active & g.keys() if arcs[e][1] == v)
            assert o.bit_count() == i.bit_count()
            ds = {w for w in range(512) if not w & (o | i) and w | o in A and w | i in B}
            heads = sum(1 << g[e] for e in active & g.keys() if arcs[e][e[0]] != v)
            assert ds and {d | heads for d in ds} == raw_outputs(v, g, active, arcs)
            if v == 9:
                assert (29 if diagonal is None else diagonal) in ds
        print('tag', tag, 'arcs', len(active))


if __name__ == '__main__':
    routes()
    sizes = [4, 4]
    while len(sizes) < 40:
        sizes.append(1+sum(sizes[:-1]))
    for h in (3, 4, 8, 16, 40):
        k = 2*sizes[h-1]+2
        for j, s in enumerate(sizes[:h]):
            a, b, d = caps(s, k)
            assert b < s and d.denominator == 2
            assert int(d) >= sum(sizes[:max(0, j-1)])
            assert 1+(s-3)+(k-s-2)+4 == k and min(s-3, k-s-2) > 0
        print('h = q', h, 'mass', k, 'last free mass', s, 'last cap', d)
