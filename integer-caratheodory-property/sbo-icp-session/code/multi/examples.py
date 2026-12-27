"""Exact check of a pair of enlarged affine planes and five crossing blocks."""

from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "oct"))
from local import is_sbo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import affdim

if not __debug__:
    raise RuntimeError("Enable assertions")


def enlarged():
    # 8 is the basepoint. Points 9..12 duplicate 0..3, respectively.
    label = list(range(9)) + list(range(4))
    bases = set()
    for b in combinations(range(13), 3):
        q = {label[i] for i in b}
        if len(q) == 3 and (sum(i % 3 for i in q) % 3 or sum(i // 3 for i in q) % 3):
            bases.add(frozenset(b))
    for a in bases:
        for b in bases:
            assert all(any((a - {i}) | {j} in bases for j in b - a) for i in a - b)
    assert is_sbo(bases)
    return bases


def mask(b):
    return sum(1 << j for j in b)


def check():
    bases = enlarged()
    slots = [0, 1, 2, 3, 4, 0, 1, 2, 5, 3, 4, 0, 1]
    right = [(i + 2) % 5 if i != 5 else 5 for i in slots]
    U, V = [], []
    for block in (slots, right):
        dest = U if block is slots else V
        for b in bases:
            s = frozenset(block[i] for i in b)
            if len(s) == 3:
                dest.append((b, s))
    Q = {mask(a) | (mask(b) << 13) for a, s in U for b, t in V if s.isdisjoint(t)}
    # Reconstruct the 2-sum separately by testing extensions of block choices.
    groups = [[j for j, c in enumerate(slots + right) if c == i] for i in range(5)]
    P = set()
    for t in product(*groups):
        a, b = set(i for i in t if i < 13), set(i - 13 for i in t if i >= 13)
        if (a in bases and b | {8} in bases) or (b in bases and a | {8} in bases):
            P.add(mask(t))
    assert {q & ~((1 << 8) | (1 << 21)) for q in Q} == P and len(P) == len(Q)
    assert affdim(sorted(P), 26) == affdim(sorted(Q), 26)
    print("Local bases", len(bases), "common bases", len(P), "dimension", affdim(sorted(P), 26))


if __name__ == "__main__":
    check()
