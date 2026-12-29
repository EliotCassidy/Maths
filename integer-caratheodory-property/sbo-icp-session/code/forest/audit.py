"""Direct finite checks for the two stars in Theorem 31."""
from itertools import combinations, product
from pathlib import Path
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pavingnode"))
from check import mask, bits, strong

if not __debug__:
    raise RuntimeError("Enable assertions")


def example(exe):
    A = list(map(mask, ("0139", "013679", "012389")))
    B = list(map(mask, ("234569", "4569", "2345")))
    ordinary = [mask(t) for t in "01478 02578 13578 12678 34678".split()]
    assert A[1] & A[2] == A[0] and B[1] | B[2] == B[0]
    rows = [(s, 3 if s.bit_count() == 4 else 4) for s in A + B + ordinary]
    assert sorted(a+b-5-(s & t).bit_count() for (s, a), (t, b) in combinations(rows, 2))[:7] == [-2]*4+[-1]*2+[0]
    E = 1023
    bases = {v for v in range(E+1) if v.bit_count() == 5
             and all((v & s).bit_count() <= a for s, a in rows)}
    assert len(bases) == 219
    rank = [max((s & v).bit_count() for v in bases) for s in range(E+1)]
    assert all(rank[s] + rank[E^s] - 5 >= min(3, s.bit_count(), 10-s.bit_count())
               for s in range(E+1))
    for s, a in rows[:6]:
        assert rank[s] == a
        if a == 3:
            assert all(rank[s^i] == 3 for i in bits(s))
        else:
            assert all(rank[s|i] == 5 for i in bits(E^s))
    assert rank[384] == 2  # contract 7,8 and delete 9
    assert {s for s in range(128) if s.bit_count() == 3 and (s|384) not in bases} == {
        mask(t) for t in "014 025 135 126 346".split()}
    # All six bounds are indispensable facets. The matroid is connected.
    for S, a in rows[:6]:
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
    print("two-star bases", len(bases), "pairs", len(bases)*(len(bases)-1)//2)
    print("six special facets, P7 minor, no product cut,", len(status)//2, "split levels, no SBO split")


def subsets(E, k):
    return [frozenset(t) for t in combinations(sorted(E), k)]


def local():
    # Up to relabeling these are all forward stars of rank five on ten.
    E = frozenset(range(10))
    C = frozenset(range(4))
    checked = repeats = 0
    for leaves in range(4):
        rows = [C] + [C | {4+2*i, 5+2*i} for i in range(leaves)]

        def slack(X, S):
            return (3 if S == C else 4) - len(X & S)

        def allowed(X):
            return all(slack(X, S) >= 0 for S in rows)

        for V in subsets(E, 5):
            if not allowed(V):
                continue
            tight = [S for S in rows if slack(V, S) == 0]
            switches = [(i, j) for i in V for j in E-V if not allowed(V ^ {i, j})]
            for i, j in switches:
                for p, u in product(V-{i}, E-V-{j}):
                    if all(p in S and u not in S for S in tight):
                        checked += 1
                        assert allowed(V ^ {i, j, p, u})
            for (i, j), (p, u) in combinations(switches, 2):
                if i == p or j == u:
                    continue
                repeats += 1
                assert C in tight and V-C == {i, p}
                # A cross edge within a mark pair preserves all row counts.
                assert any(all((a in S) == (b in S) for S in rows)
                           for a, b in ((i, u), (p, j)))
                if not C & {j, u}:
                    assert all(slack(V, S) == slack(V ^ {i,j,p,u}, S) for S in rows)
    print("cancellation tests", checked, "repeated labels", repeats)


def forced():
    # In section 6 take a,h,c,f = 0..3, z,y,u,w = r..r+3.
    # Enumerate any one violated row at each end of the four-switch test.
    tests = 0
    for r, q in product(range(4, 8), repeat=2):
        E = frozenset(range(r+q))
        V = frozenset(range(r))
        R = V - {0, 1, 2, 3}
        z, y, u, w = range(r, r+4)
        C = (V - {0, 1}) | {y}
        D = [C, C | {1,z}, C | {0,u}]
        X = V ^ {3, w}
        Y = R | {u,z,y,w}

        def cap(S):
            return r-2 if len(S) == r-1 else r-1

        def candidates(X):
            for S in subsets(X, r-1) + [X] + [X | {i} for i in E-X]:
                if len(S & V) <= cap(S) and all(
                        len(S & T) <= cap(S)+cap(T)-r for T in D):
                    yield S

        pairs = []
        for S, T in product(candidates(X), candidates(Y)):
            if r in (len(S), len(T)):
                continue
            if len(S) == len(T) and len(S-T) > 2:
                continue
            if len(S) != len(T) and not (S < T or T < S):
                continue
            pairs.append((S, T))
        assert pairs == [(R | {0,1,w}, R | {w,u,z})]
        S, T = pairs[0]
        for J in (Z for k in (r-1, r+1) for Z in subsets(E, k)):
            if not {w,z,y} <= J or J & {0,1,3} or (u in J) != (2 in J):
                continue
            if cap(J) - len(V & J) == 3:
                tests += 1
                assert len(T & J) == cap(J)-1
    print("forced row patterns", 16, "height-three intersection checks", tests)


def budgets():
    # Enumerate the bounds of sections 5 and 8. m = b or b+1.
    large = set()
    noncommon = set()
    for r, q in product(range(3, 26), repeat=2):
        if r+q < 10:
            continue
        for b in range(3, min(r, q)):
            for d in range(2, min(r, q)):
                if b+d < r+q-5:
                    continue
                if b+d <= max(min(r+1, q+2), min(r+2, q+1)):
                    large.add((r, q))
                if b+d+1 <= max(min(r, q+1), min(r+1, q)):
                    raise AssertionError("extra switch with common witness")
            # Mark counts on three different witnessing leaves all hit.
            for m in (b, b+1):
                for k in range(m, r-1):
                    absent = q+1-r+k
                    if m > absent or q > 6:
                        continue
                    for marks in product(((0,1), (0,2), (1,1)), repeat=3):
                        if sum(h for l,h in marks) > m:
                            continue
                        if sum(l for l,h in marks) > r-k or sum(2-l for l,h in marks) > absent:
                            continue
                        if any(not (r+q-5 <= b+r+1-k-l and r+1-k-l <= q-2)
                               for l,h in marks):
                            continue
                        assert m == k == b and q == 5
                        assert any(h == 1 and b+r+1-k-l >= 6 for l,h in marks)
                        noncommon.add((r,q,b))
    assert all(max(r,q) <= 7 for r,q in large)
    assert {(min(r,q), max(r,q)) for r,q in large if max(r,q) <= 6 and r+q < 12} == {
        (4,6), (5,5), (5,6)}
    print("noncommon budgets (r,q,b)", sorted(noncommon))


if __name__ == "__main__":
    local()
    forced()
    budgets()
    example(sys.argv[1])
