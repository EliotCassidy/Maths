"""Restrict the closed incidence rank throughout the reachable states."""
from check import descend, graph, initial, inverse, lift, signatures


def test(m, r):
    mode = ('base', r)
    live = {S: v for S in signatures(m, mode)
            if sum(s[0]+s[1]-1 for s in S) <= 9 and (v := initial(S))}
    counts = [len(live)]
    for rays in (False, True):
        descend(live, graph(live), rays)
        counts.append(len(live))
    for axis in range(3):
        live = lift(live, graph(live), mode, axis)
        counts.append(len(live))
    print("rank", m, r, *counts, flush=True)
    inverse.cache_clear()
    assert not live


if __name__ == '__main__':
    assert __debug__
    for m in range(18, 22):
        for r in range(1, 5-m, -1):
            test(m, r)
