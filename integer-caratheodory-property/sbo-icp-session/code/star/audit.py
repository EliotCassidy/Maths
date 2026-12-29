"""Direct finite checks for the star in Theorem 30."""
from itertools import combinations, product
from pathlib import Path
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pavingnode"))
from check import mask, bits, strong

if not __debug__:
    raise RuntimeError("Enable assertions")


def example(exe):
    low, high, other = map(mask, ("0123", "012345", "012369"))
    ordinary = [mask(t) for t in
                "01478 02578 13578 12678 34678 03579 12489 35689 02479 04689 04567 45789".split()]
    assert high & other == low
    rows = [(low, 3), (high, 4), (other, 4)] + [(s, 4) for s in ordinary]
    assert sorted(a+b-5-(s & t).bit_count() for (s, a), (t, b) in combinations(rows, 2))[:4] == [-2,-2,-1,0]
    E = 1023
    bases = {v for v in range(E+1) if v.bit_count() == 5
             and all((v & s).bit_count() <= a for s, a in rows)}
    assert len(bases) == 226
    rank = [max((s & v).bit_count() for v in bases) for s in range(E+1)]
    assert all(rank[s] + rank[E^s] - 5 >= min(3, s.bit_count(), 10-s.bit_count())
               for s in range(E+1))
    # A four-circuit and two four-cocircuits.
    assert rank[low] == 3 and all(rank[low^i] == 3 for i in bits(low))
    assert rank[high] == 4 and all(rank[high|i] == 5 for i in bits(E^high))
    assert rank[other] == 4 and all(rank[other|i] == 5 for i in bits(E^other))
    assert rank[384] == 2  # contract 7,8 and delete 9
    assert {s for s in range(128) if s.bit_count() == 3 and (s|384) not in bases} == {
        mask(t) for t in "014 025 135 126 346".split()}
    # All three bounds are indispensable facets. The matroid is connected.
    for S, a in rows[:3]:
        pts = [v for v in bases if (v & S).bit_count() == a]
        # Differences of adjacent bases on the face span exactly the
        # componentwise zero-sum subspace of their exchange graph.
        edges = {v ^ w for v, w in combinations(pts, 2) if (v ^ w).bit_count() == 2}
        def component(i):
            old = 0
            while old != i:
                old = i
                for e in edges:
                    if e & i:
                        i |= e
            return i
        assert {component(1 << i) for i in range(10)} == {S, E ^ S}
    families = [bases]
    for s in range(1, 512):
        if not 2 <= s.bit_count() <= 8:
            continue
        levels = {}
        for v in bases:
            levels.setdefault((s & v).bit_count(), set()).add((v & s, v & ~s))
        products = {k for k, pairs in levels.items()
                    if len({a for a, b in pairs})*len({b for a, b in pairs}) == len(pairs)}
        assert products != set(levels)
        for k in sorted(products - {min(levels), max(levels)}):
            families += [{v for v in bases if (v & s).bit_count() <= k},
                         {v for v in bases if (v & s).bit_count() >= k}]
    status = [strong(f) for f in families]
    assert status[0] and len(status) == 29
    assert not any(a and b for a, b in zip(status[1::2], status[2::2]))
    data = ''.join(f'10 {len(f)} ' + ' '.join(map(str, sorted(f))) + '\n' for f in families)
    output = subprocess.run([exe], input=data, text=True, capture_output=True,
                            timeout=30, check=True).stdout.splitlines()
    assert len(output) == len(status)
    assert all('matroid 1' in line and ('SBO 1' in line) == good
               for good, line in zip(status, output))
    print("star bases", len(bases), "pairs", len(bases)*(len(bases)-1)//2)
    print("three special facets, P7 minor, no product cut,", len(status)//2, "split levels, no SBO split")


def budgets():
    # r and q are ordered, since the argument fixes the orientation of C.
    remaining = set()
    for r, q in product(range(3, 31), repeat=2):
        n = r+q
        if n < 10:
            continue
        top = min(r-1, q-1)
        assert 2+top <= n-4
        assert 2+max(min(r-2, q-1), min(r-1, q-2)) <= n-5
        assert min(r+1, q+1) <= n-4
        assert min(r+1, q) <= n-5
        assert min(r, q+1) <= n-5
        for b in range(3, min(top, r-2)+1):
            for d in range(2, min(r-1, q-2)+1):
                if n-5 < b+d <= min(r+1, q+2):
                    remaining.add((r, q, b, d))
    assert remaining == {(5, 5, 3, 3), (6, 5, 4, 3)}
    print("leaf witness budgets (r,q,b,d)", sorted(remaining))
    # With four available positions, two disjoint leaf pairs cannot
    # supply a witness avoiding each two-element subset of the targets.
    for target_count in (3, 4):
        for targets in combinations(range(4), target_count):
            for first in combinations(range(4), 2):
                second = set(range(4)) - set(first)
                assert any(set(pair) & set(first) and set(pair) & second
                           for pair in combinations(targets, 2))


if __name__ == "__main__":
    budgets()
    example(sys.argv[1])
