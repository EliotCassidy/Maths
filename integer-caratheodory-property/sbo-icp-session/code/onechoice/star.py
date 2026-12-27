"""Three affine planes meeting five common blocks. Exact enumeration and sampled gluings."""

import sys
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ngam"))
from mlib import affdim, ag23, partition, saturated

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "oct"))
from local import is_sbo

if not __debug__:
    raise RuntimeError("Enable assertions")

plane = set(ag23())
sets = {frozenset(i for i in range(9) if b >> i & 1) for b in plane}
for a in sets:
    for b in sets:
        assert all(any((a - {i}) | {j} in sets for j in b - a) for i in a - b)
assert is_sbo(sets)

# The first two planes have two internal blocks each. The third has none.
slots = range(5)
internal = [[i, i + 1] for i in (0, 2, 9, 11)]
central = [[18 + j for j in range(9) if j % 5 == i] for i in slots]
shared = [[4 + i, 13 + i] + central[i] for i in slots]
original = {
    v for v in partition(internal + shared) if all((v >> t) & 511 in plane for t in (0, 9, 18))
}

# First 10 bits represent two required vertices in the reduced graph.
network = [
    v
    for v in partition([[i, 5 + i] + [e - 8 for e in central[i]] for i in slots])
    if (v >> 10) in plane and (v & 31).bit_count() == ((v >> 5) & 31).bit_count() == 1
]
leaves = [sorted(plane.intersection(partition([[0, 1], [2, 3], [4 + j]]))) for j in slots]


def state(v, t):
    return ((v >> (5 * t)) & 31).bit_length() - 1


def expand(v, a, b):
    return (v >> 10) << 18 | a | (b << 9)


assert original == {
    expand(v, a, b) for v in network for a in leaves[state(v, 0)] for b in leaves[state(v, 1)]
}
print(
    "Reduced bases",
    len(network),
    "common bases",
    len(original),
    "dimension",
    affdim(sorted(original), 27),
)

rng = Random(31)


def sample(items, length, n):
    for _ in range(1000):
        support = rng.sample(items, length)
        if saturated(support, n)[0]:
            return support
    raise RuntimeError("No saturated sample")


def coordinates(weights, n):
    return [sum(c * (v >> i & 1) for v, c in weights.items()) for i in range(n)]


for trial in range(100):
    net = {v: rng.randrange(5, 65) for v in sample(network, 9, 19)}
    target = [0] * 18 + coordinates(net, 19)[10:]
    # Retain dummy coordinates until their respective substitutions.
    pairs = {(v, 0): c for v, c in net.items()}
    for t in (0, 1):
        output = {}
        local = {}
        active = sorted({state(v, t) for v in net})
        for _ in range(500):
            double = rng.sample(active, min(2, len(active)))
            choices = {j: rng.sample(leaves[j], 1 + (j in double)) for j in active}
            if saturated([b for group in choices.values() for b in group], 9)[0]:
                break
        else:
            raise RuntimeError("No saturated local sample")
        for j in active:
            group = [(key, c) for key, c in pairs.items() if state(key[0], t) == j]
            total = sum(c for key, c in group)
            u = rng.randrange(1, total) if j in double else total
            first, second = choices[j][0], choices[j][-1]
            local[first] = u
            if j in double:
                local[second] = total - u
            for (v, done), c in group:
                amount = min(u, c)
                for base, mass in [(first, amount), (second, c - amount)]:
                    if mass:
                        key = (v, done | base << (9 * t))
                        assert key not in output
                        output[key] = mass
                u -= amount
            assert u == 0
        # The local choices need independent saturated supports.
        assert saturated(list(local), 9)[0]
        target[9 * t : 9 * (t + 1)] = coordinates(local, 9)
        pairs = output
    global_weights = {(v >> 10) << 18 | done: c for (v, done), c in pairs.items()}
    assert len(global_weights) == len(pairs)
    assert set(global_weights) <= original and coordinates(global_weights, 27) == target
    assert saturated(list(global_weights), 27)[0]
print("100 double substitutions verified by exact elimination")
