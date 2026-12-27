"""All mixed triples from endpoint bijections on the seven-port core."""

from itertools import product, permutations, combinations

lines = [{0, 1, 2}, {0, 3, 6}, {1, 5, 6}, {2, 4, 6}, {3, 4, 5}]
types = {"p": [1, 2, 3], "x": [1, 2, 3, 0], "t": [1, 2, 0]}


def paths(t):
    basis = [frozenset(s) for s in combinations(range(7), 3) if set(s) not in lines]
    row = {a: tuple(len(a & lines[h]) for h in types[t]) for a in basis}
    for a, b in permutations(basis, 2):
        for bij in permutations(b - a):
            mixed = {frozenset(a & b | set(y)) for y in product(*zip(a - b, bij))}
            yield row[a], row[b], {row[w] for w in mixed if w in row}
