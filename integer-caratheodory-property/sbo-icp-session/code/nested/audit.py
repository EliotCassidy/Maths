"""Direct finite checks for the nested pair in Theorem 22."""
from itertools import combinations, product
from pathlib import Path
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pavingnode"))
from check import mask, bits, strong

if not __debug__:
    raise RuntimeError("Enable assertions")


def example(exe):
    low, high = mask("1239"), mask("012349")
    singletons = [mask(t) for t in
                  "01478 02578 13578 12678 34678 02456 04679 04589 14568 23458 02367 01569 35679".split()]
    assert high & low == low
    rows = [(high, 4), (low, 3)] + [(s, 4) for s in singletons]
    gaps = [a+b-5-(s & t).bit_count() for (s, a), (t, b) in combinations(rows, 2)]
    assert gaps[0] == -2 and min(gaps[1:]) == 0
    E = 1023
    bases = {v for v in range(E+1) if v.bit_count() == 5
             and all((v & s).bit_count() <= a for s, a in rows)}
    assert len(bases) == 229
    rank = [max((s & v).bit_count() for v in bases) for s in range(E+1)]
    assert all(rank[s] + rank[E^s] - 5 >= min(3, s.bit_count(), 10-s.bit_count())
               for s in range(E+1))
    # A four-circuit and a four-cocircuit.
    assert rank[low] == 3 and all(rank[low^i] == 3 for i in bits(low))
    assert rank[high] == 4 and all(rank[high|i] == 5 for i in bits(E^high))
    assert rank[384] == 2  # contract 7,8 and delete 9
    assert {s for s in range(128) if s.bit_count() == 3 and (s|384) not in bases} == {
        mask(t) for t in "014 025 135 126 346".split()}
    # Both bounds are indispensable facets. The matroid is connected.
    for S, a in rows[:2]:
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
    assert status[0] and len(status) == 25
    assert not any(a and b for a, b in zip(status[1::2], status[2::2]))
    data = ''.join(f'10 {len(f)} ' + ' '.join(map(str, sorted(f))) + '\n' for f in families)
    output = subprocess.run([exe], input=data, text=True, capture_output=True,
                            timeout=30, check=True).stdout.splitlines()
    assert len(output) == len(status)
    assert all('matroid 1' in line and ('SBO 1' in line) == good
               for good, line in zip(status, output))
    print("nested bases", len(bases), "pairs", len(bases)*(len(bases)-1)//2)
    print("two nested facets, P7 minor, no product cut, 12 split levels, no SBO split")


def arithmetic():
    # Bound (4) and the two upper bounds in section 4.
    low = set()
    final = set()
    for r in range(3, 31):
        for n in range(max(9, 2*r), 3*r+10):
            for name, a, size in (("J", r-1, r), ("C", r-2, r-1), ("H", r-1, r+1)):
                m = n-r-size+2*(r-1+a-r)
                assert m == n-(4 if name == "J" else 5)
                height = min(a, n-r-size+a)
                if 2+height > m:
                    low.add((r, n, name))
                if r < 4 or 2*(r-1) <= m:
                    continue
                if name == "J":
                    assert r+1 <= m
                elif name == "C":
                    assert r <= m
                elif n-r > m and 3+2 > m:
                    final.add((r, n))
    assert low == {(4, 9, "H")} and final == {(4, 9)}
    print("small budgets", sorted(low), sorted(final))
    # Every pair can use C (both sources inside) or H (both targets
    # outside). Check that all edges then have a common choice.
    count = 0
    for b in range(3, 10):
        for support in product((1, 2, 3), repeat=b):
            if all(x & y for x, y in combinations(support, 2)):
                assert all(x & 1 for x in support) or all(x & 2 for x in support)
                count += 1
    print("common row choices", count)
    # Test the simultaneous deficit inequalities on integer grids.
    count = 0
    for s in range(2, 15):
        for p, q, t in product(range(1, s), repeat=3):
            if p+max(q, t) > s:
                continue
            alpha, beta = s-p, p
            for b in range(2, 10):
                assert b*alpha+(b-1)*beta == b*s-p
                for d, e in ((b, q), (b-1, t)):
                    assert (d-1)*alpha+d*beta <= d*s-e
            count += 1
    print("two simultaneous deficits", count)


if __name__ == "__main__":
    arithmetic()
    example(str(Path(sys.argv[1]).resolve()))
