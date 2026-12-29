"""Find the nine-point rank-four types with a single star, in either orientation."""
from itertools import combinations
import sys


def masks(k):
    return [v for v in range(512) if v.bit_count() == k]


def patterns(r):
    bases = masks(r)
    small = [(c, {x for x in bases if x & c == c}) for c in masks(r-1)]
    large = [(h, {x for x in bases if x & h == x}) for h in masks(r+1)]
    return bases, small, large


def classify(bad, r, small, large):
    centers = [c for c, pencil in small if pencil <= bad]
    if len(centers) != 1:
        return 0
    c = centers[0]
    leaves = [h for h, layer in large if layer <= bad]
    if len(leaves) < 2 or any(h & c != c for h in leaves):
        return 0
    if any(h & k != c for h, k in combinations(leaves, 2)):
        return 0
    ordinary = [x for x in bad if x & c != c and not any(x & h == x for h in leaves)]
    if any((x & c).bit_count() > r-3 or any((x & h).bit_count() > r-2 for h in leaves)
           for x in ordinary):
        return 0
    if any((x & y).bit_count() > r-2 for x, y in combinations(ordinary, 2)):
        return 0
    return len(leaves)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tables = {r: patterns(r) for r in (4, 5)}
    for line in sys.stdin:
        bits = line.strip()
        assert len(bits) == 126 and set(bits) <= set("01")
        bad = {x for x, v in zip(tables[4][0], bits) if v == "0"}
        for r in (4, 5):
            if classify(bad, r, *tables[r][1:]):
                print(bits)
                break
            bad = {511 ^ x for x in bad}
