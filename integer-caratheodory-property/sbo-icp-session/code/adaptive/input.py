"""Generate the vertex and inequality lists of G or the graphic control."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "marked"))
from check import load

if not __debug__:
    raise RuntimeError("Enable assertions")

if sys.argv[1:] == ["--graphic"]:
    path = Path(__file__).resolve().parents[1] / "peel2" / "k4.in"
    n, k, *L = map(int, path.read_text().split())
    A, B = set(L[:k]), set(L[k + 1 :])
    Q = A & B
    assert Q == {14, 21, 35, 56}
    H = sorted({(s, max((s & b).bit_count() for b in M)) for M in (A, B) for s in range(1, 63)})
    # Remove tautologies implied by the total, boxes and stronger bounds.
    H = [
        (s, r)
        for s, r in H
        if r < min(s.bit_count(), 3)
        and not any(t != s and h + (s & ~t).bit_count() <= r for t, h in H)
    ]
    r = 3
else:
    assert sys.argv[1:] in ([], ["--reverse"])
    name, n, _, sides = list(load())[-1]
    assert name == "G"
    Q = sides[0][0] & sides[1][0]
    H = sorted({tuple(row) for _, H, _, _ in sides for row in H})
    r = 6
    assert (n, len(Q), len(H)) == (13, 1086, 55)

if sys.argv[1:] == ["--reverse"]:

    def reverse(b):
        return int(format(b, "013b")[::-1], 2)

    Q = {reverse(b) for b in Q}
    H = [(reverse(S), h) for S, h in H]

assert all(b.bit_count() == r for b in Q)
print(n, r, len(Q), len(H))
print(*sorted(Q))
for a, b in H:
    print(a, b)
