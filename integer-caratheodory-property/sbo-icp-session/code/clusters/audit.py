"""Direct finite checks for two nested pairs in Theorem 23."""
from itertools import combinations, product
from pathlib import Path
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pavingnode"))
from check import mask, bits, strong

if not __debug__:
    raise RuntimeError("Enable assertions")


def example(exe):
    pairs = [(mask("0679"), mask("015679")), (mask("2389"), mask("234589"))]
    ordinary = [mask(t) for t in "01478 02578 13578 12678 34678 01346 01235 12456".split()]
    rows = [(s, a) for c, h in pairs for s, a in [(c, 3), (h, 4)]]
    rows.extend((s, 4) for s in ordinary)
    assert all(c & h == c for c, h in pairs)
    for (s, a), (t, b) in combinations(rows, 2):
        j = a+b-5-(s & t).bit_count()
        assert j == -2 if (s, t) in pairs else j >= 0
    E = 1023
    bases = {v for v in range(E+1) if v.bit_count() == 5
             and all((v & s).bit_count() <= a for s, a in rows)}
    assert len(bases) == 224
    rank = [max((s & v).bit_count() for v in bases) for s in range(E+1)]
    assert all(rank[s] + rank[E^s] - 5 >= min(3, s.bit_count(), 10-s.bit_count())
               for s in range(E+1))
    # A four-circuit and a four-cocircuit.
    for low, high in pairs:
        assert rank[low] == 3 and all(rank[low^i] == 3 for i in bits(low))
        assert rank[high] == 4 and all(rank[high|i] == 5 for i in bits(E^high))
    assert rank[384] == 2  # contract 7,8 and delete 9
    assert {s for s in range(128) if s.bit_count() == 3 and (s|384) not in bases} == {
        mask(t) for t in "014 025 135 126 346".split()}
    # All four bounds are indispensable facets. The matroid is connected.
    for S, a in rows[:4]:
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
    print("nested bases", len(bases), "pairs", len(bases)*(len(bases)-1)//2)
    print("four nested facets, P7 minor, no product cut, 14 split levels, no SBO split")


def label_cases():
    # Up to relabeling, each violation group is used once or twice.
    # Bit 1 supports the small row, bit 2 the large row. For cross
    # pairs retain only edges with a common witness.
    count = mixed = 0
    for b in range(3, 10):
        for doubles in range(b//2+1):
            labels = [i//2 if i < 2*doubles else i for i in range(b)]
            cross = [(i, j) for i, j in combinations(range(b), 2) if labels[i] != labels[j]]
            for support in product((1, 2, 3), repeat=b):
                if not all(support[i] & support[j] for i, j in cross):
                    continue
                count += 1
                if all(x & 1 for x in support) or all(x & 2 for x in support):
                    continue
                mixed += 1
                assert support.count(1) == support.count(2) == 1
                assert labels[support.index(1)] == labels[support.index(2)]
                assert support.count(3) == b-2
    print("support patterns", count, "opposite choices", mixed)


def budgets():
    # Check all integer budgets through rank 24. A and B here are
    # kinds of blocking rows, with J denoting a circuit-hyperplane.
    large = set()
    small = set()
    ordinary = set()
    for r in range(3, 25):
        for n in range(max(2*r, 10), 3*r+10):
            cap = {"J": r-1, "C": r-2, "H": min(r-1, n-r-2)}
            for A, B in product(cap, repeat=2):
                threshold = n-4-(A != "J")-(B != "J")
                if 2+cap[B] > threshold and A != "J" and B == "J":
                    small.add((n, r))
                for b in range(3, cap[A]+1):
                    for d in range(2, cap[B]+1):
                        if not threshold < b+d <= r+1:
                            continue
                        large.add((n, r))
                        assert n <= 12
                        if B == "J":
                            ordinary.add((n, r, b, d))
                        if n == 12:
                            assert A != "J" and B != "J" and b+d == 7
                            assert b+d > max(r, n-r)
    assert small == {(10, 5)}
    assert ordinary == {(10, 5, 3, 3)}
    print("large matching sizes (n,r) before the gain bound", sorted(large))
    # True row inequalities on either side evaluated against the
    # strengthened polygon, including a non-unit drop on the other side.
    cases = 0
    for s in range(2, 11):
        for p, q, t, u in product(range(1, s), repeat=4):
            if max(p, q)+max(t, u) > s:
                continue
            alpha, beta = s-max(p, q), max(p, q)
            for b in range(2, 7):
                for h, excess in ((b, p), (b-1, q)):
                    assert h*alpha+(h-1)*beta <= h*s-excess
                for d, excess in ((b, t), (b-1, u)):
                    for drop in range(1, min(2, d)+1):
                        assert (d-drop)*alpha+d*beta <= d*s-excess
            cases += 1
    print("two-sided deficit checks", cases)


if __name__ == "__main__":
    label_cases()
    budgets()
    example(str(Path(sys.argv[1]).resolve()))
