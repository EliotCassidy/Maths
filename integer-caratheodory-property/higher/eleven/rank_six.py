"""Exclude a rank-six eight-vertex minimum support at degree eleven or twelve."""
from itertools import permutations
from math import gcd

from splits import (block_vectors, combinations_with_replacement, dot, product,
                    rref, solutions)
from seven import binary_rows, rank


def canonical(a):
    g = gcd(*a)
    assert g
    b = tuple(sorted(x//g for x in a))
    return min(b, tuple(-t for t in reversed(b)))


def circuits():
    """Possible relations on seven positions, padded to eight."""
    for a in combinations_with_replacement(range(-6, 7), 7):
        if sum(a) or a[-1] < 2 or a.count(0) > 1 or a != canonical(a):
            continue
        if rank(binary_rows(a)) == 5:
            yield tuple(sorted(a + (0,)))


def models():
    C = set(circuits())
    D = set()
    for c in C:
        i = c.index(0)
        D.update((0,) + z for z in permutations(c[:i]+c[i+1:]))
    print("padded patterns, oriented permutations fixing a zero", len(C), len(D))
    for c in sorted(C):
        rows = [x for x in product((0, 1), repeat=8)
                if not x[0] and any(x) and not dot(x, c)]
        for d in sorted(D):
            if any(not (a or b) for a, b in zip(c, d)):
                continue
            Y = [x for x in rows if not dot(x, d)]
            if len(Y) < 5 or rank(Y) < 5:
                continue
            relations = {tuple(u*b-v*a for a, b in zip(c, d))
                         for u, v in zip(c, d)}
            if all(canonical(r) in C for r in relations):
                yield Y, {tuple(t//gcd(*r) for t in r) for r in relations}


def cheap(L, m, blocks):
    for r in blocks:
        degree = sum(r)
        for t in range(1, sum(m)//degree + 1):
            # The signed vector can have negative entries, its total is >= 0.
            for a in solutions(L, tuple(x-t*y for x, y in zip(m, r))):
                out = [x for x in a if x] + [t]*degree
                if len(out) < 8 or (len(out) == 8 and sum(x > 1 for x in out) < 2):
                    return True
    return False


def main(k=11):
    models_seen = passing_parity = passing_direct = 0
    for Y, relations in models():
        models_seen += 1
        L = rref(Y)
        assert len(L) == 5
        parity = [p for p in product((0, 1), repeat=8) if any(p)
                  and sum(p) % 2 == 0 and all(dot(p, y) % 2 == 0 for y in Y)]
        blocks = sorted({r for c in relations for r in block_vectors(c)}, key=sum)
        for extra in combinations_with_replacement(range(8), k-8):
            if any(2*sum(p[i] for i in set(extra)) < sum(p) for p in parity):
                continue
            passing_parity += 1
            m = tuple(1+extra.count(i) for i in range(8))
            if any(min(a) == 0 for a in solutions(L, m)):
                continue
            passing_direct += 1
            assert cheap(L, m, blocks), (Y, m)
    print("models, after parity, after direct moves", models_seen,
          passing_parity, passing_direct)
    assert (models_seen, passing_parity, passing_direct) == {
        11: (440, 3360, 740), 12: (440, 23820, 2540)}[k]
    print("No rank-six eight-column minimum support survives.")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, choices=[11, 12], default=11)
    main(parser.parse_args().degree)
