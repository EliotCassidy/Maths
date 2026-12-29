"""Recover rank-four rows on nine points from their nonbases."""
from itertools import combinations
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

def masks(size):
    return [v for v in range(512) if v.bit_count() == size]

fours = masks(4)
triples = [(c, {v for v in fours if c & v == c}) for c in masks(3)]
fives = [(h, {v for v in fours if h & v == v}) for h in masks(5)]

def candidate(line):
    assert len(line) == 126 and set(line) <= set("01")
    bad = {v for v, bit in zip(fours, line) if bit == "0"}
    rows = []
    left = bad.copy()
    for c, pencil in triples:
        if pencil <= bad:
            rows.append((c, 2))
            left -= pencil
    if not rows:
        return False
    for h, layer in fives:
        if layer <= bad:
            rows.append((h, 3))
            left -= layer
    if len(rows) < 3:
        return False
    rows.extend((v, 3) for v in left)
    paired = set()
    for (s, a), (t, b) in combinations(rows, 2):
        if a+b >= 4+(s & t).bit_count():
            continue
        if not (a == 2 and t.bit_count() == 5 and s & t == s):
            return False
        if s in paired or t in paired:
            return False
        paired.update((s, t))
    return bool(paired)

for raw in sys.stdin:
    if candidate(raw.strip()):
        print(raw.strip())
