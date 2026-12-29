"""Recognize the two orientations of stars in the rank-four nine-point census."""
from itertools import combinations
import sys


def masks(k):
    return [v for v in range(512) if v.bit_count() == k]


fours = masks(4)
triples = [(c, {v for v in fours if c & v == c}) for c in masks(3)]
fives = [(h, {v for v in fours if h & v == v}) for h in masks(5)]


def classify(bits):
    assert len(bits) == 126 and set(bits) <= set("01")
    bad = {x for x, v in zip(fours, bits) if v == "0"}
    rows = []
    remaining = bad.copy()
    for s, layer in triples + fives:
        if layer <= bad:
            rows.append(s)
            remaining -= layer
    if len(rows) < 4:
        return None
    ordinary = list(remaining)
    if any((s & t).bit_count() >= 3 for s, t in combinations(ordinary, 2)):
        return None
    if any((s & t).bit_count() >= (2 if s.bit_count() == 3 else 3)
           for s in rows for t in ordinary):
        return None
    # For rows of size 3 and 5, capacity is (size+1)/2.
    # Negative gaps must form disjoint cliques, one per special group.
    graph = {s: {t for t in rows if s != t and
                 (s & t).bit_count() > (s.bit_count()+t.bit_count())//2 - 3}
             for s in rows}
    groups = []
    while graph:
        s = next(iter(graph))
        G = graph[s] | {s}
        if any(graph[t] | {t} != G for t in G):
            return None
        small = [t for t in G if t.bit_count() == 3]
        large = list(G.difference(small))
        if len(G) > 1:
            if min(len(small), len(large)) != 1 or any(c & h != c for c in small for h in large):
                return None
            if len(small) == 1 and any(x & y != small[0] for x,y in combinations(large, 2)):
                return None
            if len(large) == 1 and any(x | y != large[0] for x,y in combinations(small, 2)):
                return None
        groups.append((len(small), len(large)))
        for t in G:
            del graph[t]
    if len(groups) > 1 and max(map(sum, groups)) >= 3:
        return tuple(sorted(groups))
    return None


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for line in sys.stdin:
        bits = line.strip()
        if classify(bits):
            print(bits)
