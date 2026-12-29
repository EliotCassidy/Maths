"""Filter the 9-point rank-4 SBO census for the four hyperplanes in §6."""
import sys
from itertools import combinations

E = 511
FOURS = [m for m in range(E + 1) if m.bit_count() == 4]
PENCILS = [[m for m in FOURS if m & t == t]
           for t in range(E + 1) if t.bit_count() == 3]


def points(mask):
    return [1 << i for i in range(9) if (mask >> i) & 1]


def candidate(row):
    assert len(row) == len(FOURS) and set(row) <= set('01')
    bad = {m for m, bit in zip(FOURS, row) if bit == '0'}
    # Recover the large hyperplanes from triples. The proof gives size
    # at most 5 throughout and one distinguished hyperplane of size 5.
    large = set()
    for pencil in PENCILS:
        missing = [m for m in pencil if m in bad]
        if len(missing) > 2:
            return False
        if len(missing) == 2:
            large.add(missing[0] | missing[1])
    if not large:
        return False
    family = large | {m for m in bad if not any(m & h == m for h in large)}
    for K in large:
        for H in family:
            if (H & K).bit_count() != 1:
                continue
            outside = E ^ (H | K)
            for c in points(K & ~H):
                for d in ([outside] if outside else points(H & ~K)):
                    C = c | d
                    choices = [s & ~C for s in family if s & C == C and s not in (H, K)]
                    for u, v in combinations(choices, 2):
                        if all(z & (K & ~H) and z & (H & ~K) for z in (u, v)):
                            return True
    return False


if __name__ == "__main__":
    for raw in sys.stdin:
        if candidate(raw.strip()):
            print(raw.strip())
