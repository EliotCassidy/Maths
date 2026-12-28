"""Filter the SBO census to the sparse paving subfamily."""
import sys
from itertools import combinations

n, r = map(int, sys.argv[1:])
sets = [z for z in range(1 << n) if z.bit_count() == r]
for line in sys.stdin:
    row = line.strip()
    assert len(sets) == len(row) and set(row) <= set("01")
    missing = [z for z, bit in zip(sets, row) if bit == "0"]
    if all((a & b).bit_count() < r - 1 for a, b in combinations(missing, 2)):
        print(row)
