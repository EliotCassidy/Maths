"""Finite local checks for rank_three_network.md and split_obstruction.md."""
from fractions import Fraction
from itertools import combinations, permutations
from seven_elements import TRIPLES, families, strongly_orderable

if not __debug__:
    raise RuntimeError("Enable assertions")


def pasch(lines):
    # Four triples at six distinct pairwise intersections.
    for four in combinations(lines, 4):
        points = {u & v for u, v in combinations(four, 2)}
        if len(points) == 6 and 0 not in points:
            return True
    return False


def no_private_points():
    for n in range(3, 7):
        lines = [i for i in range(1 << n) if 3 <= i.bit_count() < n]
        tested = dense = 0
        for F in families(lines):
            tested += 1
            if all(sum(x >> j & 1 for x in F) >= 2 for j in range(n)):
                dense += 1
                assert pasch(F)
        print("Ground size, families, dense, all dense excluded", n, tested, dense)


def mask(s):
    return sum(1 << "pabcdxy".index(i) for i in s)


def exchange():
    # Restrict to the two intersection triples and the two outside points.
    A, B = mask("pab"), mask("pcd")
    candidates = [i for i in range(128) if 3 <= i.bit_count() < 7
                  and (A & i).bit_count() <= 1 and (B & i).bit_count() <= 1]
    models = checks = 0
    for extra in families(candidates):
        lines = (A, B) + extra
        if pasch(lines):
            continue
        models += 1
        bases = {t for t in TRIPLES if not any(t & h == t for h in lines)}
        for x in "xy":
            for y in "xy":
                U, V = mask("cd"+x), mask("ab"+y)
                assert U in bases and V in bases
                left = [1 << i for i in range(7) if (U & ~V) >> i & 1]
                right = [1 << i for i in range(7) if (V & ~U) >> i & 1]
                for order in permutations(right):
                    checks += 1
                    assert any((U ^ i ^ j) in bases and j & A
                               for i, j in zip(left, order))
    print("Local line systems and path pairings checked", models, checks)


def obstruction():
    E = "abcdepq"
    forbidden = {"abe", "cde", "adp", "bcq"}
    bases = {''.join(s) for s in combinations(E, 3)} - forbidden
    family = sum(1 << j for j, t in enumerate(TRIPLES)
                 if ''.join(x for i, x in enumerate(E) if t >> i & 1) in bases)
    assert strongly_orderable(family)
    common = {s for s in bases if all(len(set(s) & set(T)) == 1
                                     for T in ("ac", "bd", "epq"))}
    assert common == set("ade bce abp cdp bcp abq cdq adq".split())

    def total(terms):
        assert terms.keys() <= common and min(terms.values()) >= 0
        return tuple(sum(t for s, t in terms.items() if i in s) for i in E)

    w = (11, 11, 11, 11, 8, 7, 7)
    assert total(dict(ade=4, bce=4, abp=7, cdq=7)) == w
    half = Fraction(7, 2)
    endpoints = [(Fraction(1, 2), dict(adq=7, abp=half, cdp=half)),
                 (Fraction(15, 2), dict(bcp=7, abq=half, cdq=half))]
    for t, terms in endpoints:
        z = total(terms)
        assert sum(terms.values()) == 14
        y = total(dict(ade=t, bce=8-t))
        assert tuple(u+v for u, v in zip(y, z)) == w
        assert max(sum(z[E.index(i)] for i in s) for s in forbidden) == 28
        assert t.denominator == 2
    print("SBO checked on base pairs", len(bases)*(len(bases)-1)//2)
    print("Common bases, split endpoints", len(common), *(t for t, _ in endpoints))
    # Each block uses seven pairs, eight singles on e, seven more singles.
    pair_counts = (2+2, 2+3, 2+3)
    block = tuple(p+a+b for p, a, b in zip(pair_counts, (2, 3, 3), (3, 2, 2)))
    assert block == (9, 10, 10)
    lifted = w[:5]+block+block
    assert sum(lifted) == 5*22 and min(lifted[:4]+lifted[5:]) > 8
    assert min(22-b for b in lifted) > 8
    print("Lifted weights", lifted)


if __name__ == "__main__":
    no_private_points()
    exchange()
    obstruction()
