"""Finite audits independent of the case-tree search, with exact integer arithmetic."""
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def mask(row):
    return sum(1 << int(i) for i in row)


def bits(x):
    return [1 << i for i in range(x.bit_length()) if x >> i & 1]


def strong(bases):
    # A strong ordering is a perfect matching of the differences for
    # which the subcube on the matched pairs lies in the list of bases.
    def test(a, b):
        fixed = a & b
        left = bits(a ^ fixed)
        for right in permutations(bits(b ^ fixed)):
            if all(fixed + sum(p) in bases for p in product(*zip(left, right))):
                return True
        return False

    return all(test(a, b) for a, b in combinations(sorted(bases), 2))


def mixed(exe, scratch):
    rows = [(mask(t), 4) for t in
            "014789 02578 13578 12678 34678 25679 01259 23457 01237 03568 13456 45689 12369".split()]
    low = mask("0246")
    rows.append((low, 3))
    for (s, a), (t, b) in combinations(rows, 2):
        j = a+b-5-(s & t).bit_count()
        assert j >= 0 and (a == b or j != 1)
    E = 1023
    bases = {v for v in range(E+1) if v.bit_count() == 5
             and all((v & s).bit_count() <= a for s, a in rows)}
    assert len(bases) == 228
    rank = [max((s & v).bit_count() for v in bases) for s in range(E+1)]
    assert all(rank[s] + rank[E^s] - 5 >= min(3, s.bit_count(), 10-s.bit_count())
               for s in range(E+1))
    # A four-circuit and a four-cocircuit.
    high = rows[0][0]
    assert rank[low] == 3 and all(rank[low^i] == 3 for i in bits(low))
    assert rank[high] == 4 and all(rank[high|i] == 5 for i in bits(E^high))
    assert rank[384] == 2  # contract 7,8 and delete 9
    assert {s for s in range(128) if s.bit_count() == 3 and (s|384) not in bases} == {
        mask(t) for t in "014 025 135 126 346".split()}
    # The tree checker reads the bases in increasing order of masks.
    ordered = [v for v in range(1024) if v.bit_count() == 5]
    (scratch / "mixed").write_text("".join(str(int(v in bases)) for v in ordered) + "\n")
    minor_rows = []
    for i in range(10):
        containing = [v for v in ordered if v >> i & 1]
        # Removing the common bit preserves mask order. Complementing the
        # whole set turns these masks into complementary deletion tests.
        for dual in (True, False):
            row = "".join(str(int((v ^ (E if dual else 0)) in bases)) for v in containing)
            assert len(row) == 126
            minor_rows.append(row)
    (scratch / "minors").write_text("\n".join(minor_rows) + "\n")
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
    assert status[0] and len(status) == 23
    assert not any(a and b for a, b in zip(status[1::2], status[2::2]))
    data = ''.join(f'10 {len(f)} ' + ' '.join(map(str, sorted(f))) + '\n' for f in families)
    output = subprocess.run([exe], input=data, text=True, capture_output=True,
                            timeout=30, check=True).stdout.splitlines()
    assert len(output) == len(status)
    assert all('matroid 1' in line and ('SBO 1' in line) == good
               for good, line in zip(status, output))
    # Paired reduction against a partition into five pairs.
    pairs = [33 << j for j in range(5)]
    partner = {sum(t) for t in product(*(bits(p) for p in pairs))}
    paired = {v | ((E^w) << 10) for v in bases for w in partner
              if all(((v >> i) & 1) + (((E^w) >> i) & 1) == 1 for i in range(10))}
    assert paired == {v | ((E^v) << 10) for v in bases & partner}
    print('mixed 228 bases, 25878 base pairs, 0 product cuts, 11 split levels, 0 SBO splits')
    print('paired example common bases', len(paired))


def local():
    # Enumerate all labelled rank-three families on six elements with
    # prescribed bottom diagonal. Test strong orderability directly.
    cube = [sum(1 << (2*i + ((z >> i) & 1)) for i in range(3)) for z in range(8)]
    free = [x for x in range(64) if x.bit_count() == 3 and x not in cube[:4]]
    assert len(free) == 16
    patterns = set()
    for maskbits in range(1 << 16):
        B = {cube[0], cube[3]} | {x for i, x in enumerate(free) if maskbits >> i & 1}
        # A failed single exchange already excludes strong orderability.
        if any(not any((a ^ e ^ f) in B for f in bits(b & ~a))
               for a in B for b in B for e in bits(a & ~b)):
            continue
        if strong(B):
            patterns.add(tuple(int(v in B) for v in cube[4:]))
    assert (0, 1, 1, 0) not in patterns
    assert (1, 0, 0, 1) in patterns  # both mixed corners can persist without the label test
    valid = set()
    for a, b, c, d in patterns:
        if not (b or c):
            continue  # simultaneous persistence excluded by equal row labels
        if a and d:
            continue  # the colors would be connected
        if not (a or d):
            continue  # parity or a whole forbidden square
        valid.add((a, b, c, d))
    assert len(valid) == 6
    print('six-point families', 1 << 16, 'SBO top patterns', len(patterns))
    # M(K4) and the opposite pairs, read from the earlier control.
    row = list(map(int, (Path(__file__).resolve().parents[1] / "peel2/k4.in").read_text().split()))
    ground, size = row[:2]
    graph, pairs = set(row[2:2+size]), set(row[3+size:])
    assert ground == 6 and len(pairs) == row[2+size] == 8
    common = graph & pairs
    assert strong(pairs) and not strong(graph) and len(common) == 4
    assert all(sum((v >> i) & 1 for v in common) == 2 for i in range(6))
    assert not any((63 ^ v) in common for v in common)
    # For pivots i,j, enumerate membership of c,z in H,K. Both
    # unit changes must be repeated to have both gaps equal to two.
    double = [(ch, ck, zh, zk) for ch, ck, zh, zk in product((0, 1), repeat=4)
              if 1+zh-ch == 2 and 1+ck-zk == 2]
    assert double == [(0, 1, 1, 0)]
    # Strict integer budget, and possible sizes once s > 1/3.
    outcomes = set()
    for j, i, o, l in product(range(5), repeat=4):
        excess = j + max(i-1, 0) + max(o-1, 0)
        if excess + l >= 2 or j+i+o < 2:
            continue
        if i and o and j+i+o == 2:  # excluded parity
            continue
        assert excess == 1 and not l
        if i > 1 or o > 1:  # incompatible with s > 1/3
            continue
        outcomes.add((j, i, o))
    assert outcomes == {(1, 0, 1), (1, 1, 0), (1, 1, 1)}
    print('cube top patterns', len(valid), 'surviving budgets', sorted(outcomes))
    # Test the asymmetric removal polygon after replacing the second
    # height drop by 1. Include the case where the true drop is 2.
    count = 0
    for b, d, drop, s in product(range(2, 9), range(2, 9), (1, 2), range(2, 11)):
        for p in range(1, s):
            for q in range(1, s-p+1):
                u, v = s-p, p
                assert b*u+(b-1)*v == b*s-p
                assert (d-drop)*u+d*v <= d*s-q
                assert (d-1)*u+d*v <= d*s-q
                count += 1
    print('asymmetric integer checks', count)


if __name__ == '__main__':
    local()
    mixed(str(Path(sys.argv[1]).resolve()), Path(sys.argv[2]))
