"""Small exact checks for the Hall cut and a nonpartition transversal example."""

import sys
from itertools import product, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import affdim, ag23

if not __debug__:
    raise RuntimeError("Enable assertions")


def match(rows, required):
    # Right vertex labels are single bits. Return all full left assignments.
    for seq in product(*rows):
        if len(set(seq)) == len(seq) and sum(seq) & required == required:
            yield seq


def tiny():
    # 3 required left vertices, right vertex 0 required, ports 1,2 | 3,4.
    A, B = 6, 24
    counts = [0, 0]
    for code in range(1 << 15):
        rows = [tuple(1 << j for j in range(5) if code >> (5 * i + j) & 1) for i in range(3)]
        bases = list(match(rows, 1))
        valid = {s for s in bases if (sum(s) & A).bit_count() == 1}
        if not valid:
            continue
        deficiency = min((sum(s) & A).bit_count() for s in bases)
        h = 1 - deficiency
        counts[h] += 1
        # Split all ports. New right ports are 5..8, old ports are required.
        graph = rows + [(1 << j, 1 << (j + 4)) for j in range(1, 5)]
        candidates = []
        for mask in range(8):
            X = [i for i in range(3) if mask >> i & 1] + [3, 4]
            Y = sum({v for i in X for v in graph[i] if v <= 16})
            candidates.append((len(X) - Y.bit_count(), X, Y))
        delta, X, Y = max(candidates)
        assert delta == deficiency
        Z = [i for i in range(7) if i not in X]
        inner = [graph[i] for i in X]
        if h:
            inner.append(tuple(1 << i for i in range(5) if Y >> i & 1))
        local = list(match(inner, Y))
        # Keep distinct boundary edge labels when identifying their endpoints.
        outer = [tuple(v for v in graph[i] if h or not (v & Y)) for i in Z]
        exterior = [s for s in match(outer, 31 ^ Y) if (sum(s) & Y).bit_count() == h]
        restored = set()
        for u, v in product(local, exterior):
            if h and u[-1] != (sum(v) & Y):
                continue
            full = dict(zip(X, u))
            full.update(zip(Z, v))
            restored.add(tuple(full[i] for i in range(3)))
        assert restored == valid
    print("All 32768 graphs. Feasible cases by surplus", counts)


def planes():
    # Five shared slots on a cycle. Every external point may use either
    # endpoint of its designated cycle edge. Private slots are 5 through 8.
    adj = []
    for t in range(3):
        for j in range(9):
            if t < 2 and j < 4:
                adj.append({5 + 2 * t + j // 2})
            else:
                edge = (j - 4 if t < 2 else j) % 5
                adj.append({edge, (edge + 1) % 5})
    # The transversal has a three-circuit, so is not a capacity-one partition.
    assert adj[4] == adj[13] == adj[18] == {0, 1}
    plane = set(ag23())
    slots = [{i for i, row in enumerate(adj) if j in row} for j in range(9)]
    assert all(
        len(set().union(*(slots[j] for j in J))) >= len(J)
        for mask in range(1, 512)
        for J in [[j for j in range(9) if mask >> j & 1]]
    )
    # Rank of each complement is at most seven because it misses two slots.
    # Witnesses for seven suffice to certify equality.
    for t in (0, 1):
        reach = {0}
        for i, options in enumerate(adj):
            if i // 9 != t:
                reach |= {mask | 1 << j for mask in reach for j in options if not mask >> j & 1}
        assert max(mask.bit_count() for mask in reach) == 7

    # Count by bases of the direct sum, testing slot assignments by subset DP.
    def masks(t, base):
        seen = {0}
        for i in range(9):
            if base >> i & 1:
                seen = {m | 1 << j for m in seen for j in adj[9 * t + i] if not m >> j & 1}
        return seen

    choices = [{b: masks(t, b) for b in plane} for t in range(3)]
    joint = set()
    for a, b, c in product(plane, repeat=3):
        if any(
            not (x & y) and (511 ^ (x | y)) in choices[2][c]
            for x in choices[0][a]
            for y in choices[1][b]
        ):
            joint.add(a | b << 9 | c << 18)
    # Alternatively use the two required dummies on the shared slots.
    # Each dummy chooses one slot, then expand by all local bases using it.
    leaves = [
        {
            j: [b for b in plane if ((3 << (5 + 2 * t)) | (1 << j)) in choices[t][b]]
            for j in range(5)
        }
        for t in (0, 1)
    ]
    rebuilt = {
        a | b << 9 | c << 18
        for i, j in permutations(range(5), 2)
        for a in leaves[0][i]
        for b in leaves[1][j]
        for c in plane
        if (31 ^ (1 << i) ^ (1 << j)) in choices[2][c]
    }
    assert rebuilt == joint
    print("Transversal example", len(joint), "common bases, dimension", affdim(sorted(joint), 27))


if __name__ == "__main__":
    tiny()
    planes()
