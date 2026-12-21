"""Last degree-eleven exclusions. Run after checking triples.txt.

Profiles are numbered from zero in their order in triples.txt.
No temporary data or solver output is read.
"""
from ast import literal_eval
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from eight import (HERE, block_vectors, compatible, dot, moves, options, patterns,
                   possible, profiles, rank, second_pair, signs)
from splits import insert, rref, solutions


def read_states():
    states = {}
    for line in (HERE/"triples.txt").read_text().splitlines():
        if line.startswith("(("):
            key, rows = line.split(" possible rows: ")
            states[literal_eval(key)] = tuple(tuple(map(int, x)) for x in rows.split())
    assert len(states) == 63
    return states


def mixed(count):
    return count in (1, 2)


def maximizing_moves(states):
    """The three extra copies have a known sum after each tied move."""
    out, ties = {}, {}
    for (c, m), X in states.items():
        assert sorted(m) == [1]*5 + [2]*3
        extra = tuple(t-1 for t in m)
        required = []
        for G in moves(m, list(options(c))):
            if max(t for r, t in G) != 2:
                continue
            new = tuple(sum(r[j] for r, t in G if t == 2) for j in range(8))
            assert sum(new) == 3
            if all(not mixed(dot(x, extra)) or mixed(dot(x, new)) for x in X):
                required.append(G)
        Y = tuple(x for x in X if mixed(dot(x, extra)) or
                  all(not mixed(sum(dot(x, r) for r, t in G if t == 2))
                      for G in required))
        if rank(Y) == 6:
            out[c, m] = Y
            ties[c, m] = required
    return out, ties


def close(exe, states):
    while states:
        subset, ties = maximizing_moves(states)
        reduced = compatible(exe, subset, ties)
        if states == reduced:
            return reduced, ties
        states = reduced
    return {}, {}


def parity_reduction(a, Y):
    """Maximize twice the saving over even subsets with zero bitwise sum."""
    best = {(0, 0): 0}
    for t, col in zip(a, zip(*Y), strict=True):
        if not t:
            continue
        mask = sum(bit << j for j, bit in enumerate(col))
        delta = 1 if t == 1 else -1
        for (u, p), v in list(best.items()):
            key = (u ^ mask, 1-p)
            best[key] = max(best.get(key, -len(a)), v+delta)
    return 2*sum(t > 0 for t in a) - best[0, 0] < 16


def residual_pair(Y, m):
    """Find a degree-two atom and a direct identity of cost at most seven."""
    b = tuple(dot(x[:8], m) for x in Y)
    for q in (2, 3):
        for J in combinations_with_replacement(range(len(Y[0])), 2*q):
            h = []
            for x in Y:
                t = sum(x[j] for j in J)
                if t % q:
                    break
                h.append(t//q)
            else:
                L = rref(x+(t,) for x, t in zip(Y, h))
                for a in solutions(L, m, 2):
                    if a[-1] and sum(t > 0 for t in a[:-1]) <= 5:
                        assert sum(a) + a[-1] == 11
                        assert tuple(dot(x+(t,), a) for x, t in zip(Y, h)) == b
                        return True
    return False


def exclude(Y, m, allowed):
    L = rref(Y)
    if not possible(L, m, 8, allowed, 14):
        return "fiber"
    if any(parity_reduction(a, Y) for a in solutions(L, m)):
        return "parity"
    if len(Y[0]) == 12:
        assert residual_pair(Y, m)
        return "pair identity"
    assert not second_pair(Y, m, allowed)
    return "pair split"


def two_pairs(state, X):
    """Enumerate the two simultaneous IDP splits for profile 24."""
    c, m = state
    r = (2, 1, 0, 0, 0, 0, 0, -1)
    s = (3, 2, 0, 0, 0, 0, -1, -2)
    assert r in block_vectors(c) and s in block_vectors(c)
    assert sum(r) == sum(s) == 2
    left = (2, 2, 0, 1, 1, 1, 0, 0)
    assert tuple(a+b+d+e for a, b, d, e in zip(left, r, s, c)) == m
    # Retained old vertices and the two atoms are independent modulo c.
    assert rank([c, r, s] + [tuple(int(i == j) for j in range(8))
                             for i, t in enumerate(left) if t]) == 8
    lifts = {x: [x+bits for bits in product((0, 1), repeat=4)
                 if sum(bits[:2]) == dot(x, r) and sum(bits[2:]) == dot(x, s)]
             for x in X}
    rows = sum(lifts.values(), [])
    spaces = set()
    for B in combinations(X, 6):
        if rank(B) != 6:
            continue
        for Z in product(*(lifts[x] for x in B)):
            cols = list(zip(*Z))
            if cols[8] > cols[9] or cols[10] > cols[11]:
                continue
            L = rref(Z)
            if L not in spaces:
                spaces.add(L)
                spaces.update(insert(L, x) for x in rows)
    for L in sorted(spaces):
        yield tuple(x for x in rows if insert(L, x) == L)


def joined_rows(X, G, states):
    """Match five retained singletons and the triple to every maximizing target."""
    assert [t for r, t in G] == [1]*5 + [2]
    assert [sum(r) for r, t in G] == [1]*5 + [3]
    for (_, n), Z in states.items():
        triple = tuple(i for i, t in enumerate(n) if t == 2)
        for perm in permutations(i for i, t in enumerate(n) if t == 1):
            table = {}
            for z in Z:
                for y in (z, tuple(1-t for t in z)):
                    bits = tuple(y[j] for j in triple)
                    sig = tuple(y[j] for j in perm) + (sum(bits),)
                    table.setdefault(sig, []).append(bits)
            Y = tuple(x+bits for x in X
                      for bits in table.get(tuple(dot(x, r) for r, t in G), ()))
            if rank(y[:8] for y in Y) < 6:
                continue
            # The target, in source orientation, must have rank seven.
            dst = [tuple(dot(y[:8], r) for r, t in G[:5])+y[8:] for y in Y]
            if rank([(1,)*8]+dst) == 7:
                yield Y


def triple_spaces(X, G, states):
    spaces = set()
    for Y in joined_rows(X, G, states):
        # If rank is seven, include also all spans of rank six that
        # could have occurred by using only a subset of the matched rows.
        assert rank(Y) in (6, 7)
        spaces.add(Y)
        if rank(Y) == 7:
            for B in combinations(Y, 6):
                if rank(y[:8] for y in B) == 6:
                    L = rref(B)
                    spaces.add(tuple(y for y in Y if insert(L, y) == L))
    assert spaces
    yield from sorted(spaces)


def main():
    initial = read_states()
    keys = list(initial)
    allowed = set().union(*(signs(c, m) for c, X in patterns() for m in profiles(c)))
    assert all(signs(c, m) <= allowed for c, m in keys)
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"compatibility"
        run(["c++", "-std=c++17", "-O3", HERE/"compatibility.cpp", "-o", exe], check=True)
        states, ties = close(exe, initial)
        print("maximizing candidates", len(states), flush=True)
        cuts = (24, 60, 61, 62)
        for i in cuts:
            key = keys[i]
            c, m = key
            X = states[key]
            if i == 24:
                spaces = two_pairs(key, X)
            else:
                G, = ties[key]
                spaces = triple_spaces(X, G, states)
            counts = Counter(exclude(Y, m, allowed) for Y in spaces)
            assert counts
            print("excluded", i, sorted(counts.items()), flush=True)
        reduced = {k: X for k, X in states.items() if keys.index(k) not in cuts}
        remaining, _ = close(exe, reduced)
        assert not remaining
        print("No degree-eleven candidate remains.")


if __name__ == "__main__":
    main()
