"""Rank-four seed and local matching inputs. No solver or search package."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "marked"))
from check import load
from mlib import relabel

if not __debug__:
    raise RuntimeError("Enable assertions")

records = {name: data for name, _, _, data in load() if name in ("B", "G")}
A, H, contract, retain = records["B"][0]
perm = [5, 8, 4, 3, 0, 7, 1, 2, 6]
B = set(relabel(A, perm))
J = [(relabel([a], perm)[0], r) for a, r in H]


def star(high):
    edges = [(i, i) for i in range(9)]
    edges += [(i, 1) for i in (0, 2, 3)] if high else [(0, i) for i in (1, 2, 3)]
    rows = set()
    factors = []
    for side, (bases, bounds) in enumerate(((A, H), (B, J))):
        def copies(s):
            return sum(1 << i for i, pair in enumerate(edges) if (s >> pair[side]) & 1)

        for s, r in list(bounds) + [(1 << i, 1) for i in range(9)]:
            if copies(s).bit_count() > r:
                rows.add((copies(s), r))
        F = set()
        for v in range(4096):
            if v.bit_count() != 4:
                continue
            used = {e[side] for i, e in enumerate(edges) if (v >> i) & 1}
            if len(used) == 4 and sum(1 << i for i in used) in bases:
                F.add(v)
        factors.append(F)
    assert factors[0] & factors[1] == {
        v for v in range(4096) if v.bit_count() == 4 and
        all((v & s).bit_count() <= r for s, r in rows)}
    return edges, factors, rows


def emit(high, reverse):
    edges, (F, G), rows = star(high)
    V = F & G
    if reverse:
        p = list(reversed(range(len(edges))))
        V = set(relabel(V, p))
        rows = {(relabel([s], p)[0], r) for s, r in rows}
    print(len(edges), 4, len(V), len(rows))
    print(*sorted(V))
    for s, r in sorted(rows):
        print(s, r)


if __name__ == "__main__":
    if sys.argv[1:] == ["--bases"]:
        for n, lists in [(9, [A, B]), (13, [v[0] for v in records["G"]]),
                         (12, star(False)[1]), (12, star(True)[1])]:
            for F in lists:
                print(n, len(F), *sorted(F))
    else:
        assert len(sys.argv) == 3 and sys.argv[1] in ("low", "high")
        assert sys.argv[2] in ("normal", "reverse")
        emit(sys.argv[1] == "high", sys.argv[2] == "reverse")
