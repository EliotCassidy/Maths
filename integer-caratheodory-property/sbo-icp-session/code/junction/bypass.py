"""One module. Compare physical transfers against the local diagrams."""
from collections import Counter
from itertools import product
from math import prod
from hubdata import groups
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "switch"))
from verify import C, D, compatible, raw_outputs, star, lookup

if not __debug__:
    raise RuntimeError("Enable assertions")

arcs = {}
for s, P in enumerate((C, D)):
    for j, (a, b) in enumerate(P):
        if (a, b) in ((5, 6), (7, 8)):
            v = 9 + (s ^ int(a == 7))
            arcs[s, j, 0] = a, v
            arcs[s, j, 1] = v, b
        else:
            arcs[s, j, 0] = a, b

layers = [0, 1, 1, 5, 5, 2, 4, 2, 4, 3, 3]
assert all(b == 0 or layers[a] < layers[b] for a, b in arcs.values())
classes = []
for s in (0, 1):
    for rev in (False, True):
        group = {e for e in arcs if e[0] == s and (e[1] in (4, 6)) == rev}
        classes.append(group)
    walk = [0]
    for j in range(9):
        segment = [(a, b) for e, (a, b) in arcs.items() if e[:2] == (s, j)]
        if j in (4, 6):
            segment = [(b, a) for a, b in reversed(segment)]
        for a, b in segment:
            assert walk[-1] == a
            walk.append(b)
    assert walk[-1] == 0 and sorted(walk[:-1]) == list(range(11))

G = groups()
stars = {}
for high in (False, True):
    E, (M, N), _ = star(high)
    stars[high] = lookup(E, M & N)
gs = []
for v in range(11):
    inc = sorted(e for e in arcs if arcs[e][1] == v)
    out = sorted(e for e in arcs if arcs[e][0] == v)
    assert len(inc)+len(out) == 4
    if len(inc) == 2:
        g = dict(zip(out+inc, [0, 3, 7, 8]))
    elif len(inc) == 1:
        g = dict(zip(inc+out, [1, 0, 2, 3]))
    else:
        g = dict(zip(out+inc, [0, 1, 2, 3]))
    gs.append(g)

states, counts = Counter(), Counter()
seen = set()
for delta, active in compatible(11, arcs):
    assert delta not in seen and all(c-active for c in classes)
    seen.add(delta)
    loads, sizes = [], []
    for v, g in enumerate(gs):
        ins = {g[e] for e in active & g.keys() if arcs[e][1] == v}
        outs = {g[e] for e in active & g.keys() if arcs[e][0] == v}
        assert len(ins) == len(outs)
        if v in (0, 9, 10):
            loads.append(len(ins))
            tag = [(0, 0), (9, 384), (1, 128), (8, 256), (1, 256), (8, 128)].index(
                (sum(1 << a for a in outs), sum(1 << b for b in ins)))
            d = G[tag]
        else:
            d = stars[v in (1, 2, 5, 7)][frozenset(product(outs, ins))]
        heads = sum(1 << g[e] for e in active & g.keys() if arcs[e][e[0]] != v)
        raw = raw_outputs(v, g, active, arcs)
        assert raw and raw == {x | heads for x in d}
        assert all(w.bit_count() == 4+delta[v] for w in raw)
        sizes.append(len(raw))
    states[tuple(loads)] += 1
    counts[tuple(loads)] += prod(sizes)
assert all(states[t] for t in ((1, 0, 0), (2, 2, 0), (2, 0, 2), (2, 1, 1)))
print("loads at 0, X, Y / transfers / common bases")
for t in sorted(states):
    print(t, states[t], counts[t])
print('total', sum(states.values()), sum(counts.values()))
