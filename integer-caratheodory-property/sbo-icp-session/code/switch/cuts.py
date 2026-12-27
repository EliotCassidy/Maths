"""Brute-force the one-visit hypothesis and cut test on four blocks."""
from itertools import permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

V = range(4)
arcs = list(permutations(V, 2))
universe = range(1 << len(arcs))
ins = [sum(1 << e for e, (a, b) in enumerate(arcs) if b == v) for v in V]
outs = [sum(1 << e for e, (a, b) in enumerate(arcs) if a == v) for v in V]
balanced = [m for m in universe if all((m & i).bit_count() == (m & o).bit_count()
                                       for i, o in zip(ins, outs))]
cuts = []
for v in V:
    choices = []
    for S in range(16):
        if S >> v & 1:
            continue
        choices.append(sum(1 << j for j, (a, b) in enumerate(arcs)
                           if (a == v or S >> a & 1) and not S >> b & 1))
    cuts.append(choices)
back = [sum(1 << j for j, (a, b) in enumerate(arcs) if p[a] > p[b])
        for p in permutations(V)]
counts = Counter()
for g in universe:
    allowed = [m for m in balanced if m & g == m]
    throughput = [max((m & o).bit_count() for m in allowed) for o in outs]
    assert throughput == [min((g & c).bit_count() for c in choices) for choices in cuts]
    if max(throughput) <= 1:
        counts[min((g & b).bit_count() for b in back)] += 1
        # Expand a circulation to the permutation of arcs that are followed
        # by another arc, fixing every unused arc. Enumerate permutations of
        # each active set directly and forbid fixed points there.
        for m in allowed:
            E = [e for e in range(len(arcs)) if m >> e & 1]
            assert sum(all(arcs[i][1] == arcs[j][0] for i, j in zip(E, P))
                       for P in permutations(E)) == 1
print('graphs', len(universe), 'unit at all blocks by minimum feedback size', sorted(counts.items()))
