"""One rank-four block with a full two-by-two set of turns."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'routing'))
from seed import A, B, H, J, relabel

if not __debug__:
    raise RuntimeError("Enable assertions")

edges = [(i, i) for i in range(9)] + [(i, j) for i in (0, 2) for j in (1, 3)]


def instance():
    rows = set()
    factors = []
    for side, (bases, bounds) in enumerate(((A, H), (B, J))):
        for s, rank in list(bounds) + [(1 << i, 1) for i in range(9)]:
            mask = sum(1 << i for i, e in enumerate(edges) if s >> e[side] & 1)
            if mask.bit_count() > rank:
                rows.add((mask, rank))
        F = set()
        for v in range(1 << len(edges)):
            if v.bit_count() == 4:
                used = {e[side] for i, e in enumerate(edges) if v >> i & 1}
                if len(used) == 4 and sum(1 << i for i in used) in bases:
                    F.add(v)
        factors.append(F)
    assert factors[0] & factors[1] == {
        v for v in range(1 << len(edges)) if v.bit_count() == 4 and
        all((v & s).bit_count() <= r for s, r in rows)}
    return factors, rows


if __name__ == '__main__':
    (M, N), rows = instance()
    V = M & N
    if sys.argv[1:] == ['--bases']:
        for F in (M, N):
            print(len(edges), len(F), *sorted(F))
    else:
        assert sys.argv[1:] in (['normal'], ['reverse'])
        if sys.argv[1] == 'reverse':
            p = list(reversed(range(len(edges))))
            V = set(relabel(V, p))
            rows = {(relabel([s], p)[0], r) for s, r in rows}
        print(len(edges), 4, len(V), len(rows))
        print(*sorted(V))
        for s, r in sorted(rows):
            print(s, r)
