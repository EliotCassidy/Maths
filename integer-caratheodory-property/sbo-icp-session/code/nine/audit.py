"""Audit the census and select the entire <=91 slice in reproducible order."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "onesided"))
from olib import halves, levels, rank_table, splits, stressed_relaxed, tighten

if not __debug__:
    raise RuntimeError("Enable assertions")

T = [a for a in range(512) if a.bit_count() == 4]


def bases(line):
    assert len(line) == 126 and set(line) <= set("01")
    return [t for t, b in zip(T, line) if b == "1"]


def test(exe, families, n=9):
    data = "".join(" ".join(map(str, [n, len(B), *B])) + "\n" for B in families)
    if not data:
        return []
    out = subprocess.run([exe], input=data, capture_output=True, check=True,
                         text=True, timeout=180).stdout.splitlines()
    assert len(out) == len(families)
    result = []
    for line, B in zip(out, families):
        k = len(B)
        bad = int(line.split()[-1])
        assert line == f"n {n} bases {k} matroid 1 SBO {int(not bad)} pairs {k*(k-1)//2} bad {bad}"
        result.append(bad)
    return result


def audit(exe, full, rigid):
    all_types = Path(full).read_text().split()
    core = Path(rigid).read_text().split()
    assert len(set(all_types)) == len(all_types) == 52092
    assert len(set(core)) == len(core) == 2714 and set(core) <= set(all_types)
    for i in range(0, len(all_types), 4000):
        assert not any(test(exe, list(map(bases, all_types[i:i+4000]))))
    print("SBO and exchange checked", len(all_types), file=sys.stderr)
    print("rigid counts", sorted(Counter(s.count("1") for s in core).items()), file=sys.stderr)
    small = sorted((s for s in core if s.count("1") <= 91), key=lambda s: (s.count("1"), s))
    assert len(small) == 12
    for i, line in enumerate(small):
        B = bases(line)
        r = rank_table(9, B)
        for a in range(1, 256):
            if 2 <= a.bit_count() <= 7:
                assert r[a] + r[511 ^ a] >= 6
                assert any(len(x)*len(y) != k for x,y,k in levels(B, a).values())
        cut = splits(9, B)
        bad = test(exe, [h for a,k in cut for h in halves(B, a, k)])
        assert all(x or y for x,y in zip(bad[::2], bad[1::2]))
        tight = stressed_relaxed(9, B)
        assert all(test(exe, [tighten(B, a) for a in tight]))
        if i in (7, 9, 10):
            D = [1 << j for j in range(9) if j not in (0, 6)]
            assert all(r[64 | x | y] == 3 for x, y in combinations(D, 2))
            lines = {sum(z for z in D if r[64 | x | y | z] == 3) for x, y in combinations(D, 2)}
            long = sorted(a for a in lines if a.bit_count() > 2)
            assert len(long) == 5 and all(a.bit_count() == 3 for a in long)
            print("minor", i, "delete 1 contract 64", long, file=sys.stderr)
        print(i, len(B), len(cut), len(tight), file=sys.stderr)
        print(line)
    k4 = list(map(int, (Path(__file__).resolve().parents[1] / "peel2/k4.in").read_text().split()))
    assert test(exe, [k4[2:18], k4[19:]], 6)[0] > 0
    assert set(k4[2:18]) & set(k4[19:]) == {14, 21, 35, 56}


if __name__ == "__main__":
    audit(*sys.argv[1:])
