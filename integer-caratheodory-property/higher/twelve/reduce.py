"""Exclude seven-column minimum supports at degree twelve, in every dimension."""
from ast import literal_eval
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'eleven'))
from splits import (block_vectors, dot, eliminate, extensions, independent_use,
                    insert, possible, rref, signs)


def inputs():
    for line in (HERE / 'seven.txt').read_text().splitlines():
        if line.startswith("(("):
            state, rows = line.split(" possible rows: ")
            yield (*literal_eval(state), tuple(tuple(map(int, x)) for x in rows.split()))


def reduce_list(states):
    allowed = set().union(*(signs(c, m) for c, m, X in states))
    left = list(range(len(states)))
    while left:
        old = len(left)
        for i in left.copy():
            c, m, X = states[i]
            assert len(rref(X)) == 5 and sum(m) == 12
            for r in sorted(block_vectors(c), key=sum):
                if not 2 <= sum(r) <= 3 or min(r) >= 0:
                    continue
                h = (sum(r), *(dot(x, r) for x in X))
                counts = Counter()
                if independent_use(X, m, h) and eliminate(X, m, h, allowed, counts):
                    allowed -= signs(c, m)
                    left.remove(i)
                    print(i, h[0], [(counts[j], counts[j, 'pass']) for j in range(3)],
                          flush=True)
                    break
        if len(left) == old:
            break
    assert left == [17, 24, 25, 26]
    print('After iterated splits', left)
    return allowed


def opposite_pair(state, allowed):
    c, m, X = state
    assert any(sum(r) == 2 and all(dot(x, r) == 1 for x in X)
               for r in block_vectors(c))
    Y = tuple(x + (t, 1-t) for x in X for t in (0, 1))
    assert len(rref(Y)) == 6
    seen = set()
    for B in combinations(Y, 5):
        if len(rref(x[:7] for x in B)) < 5:
            continue
        if tuple(x[-1] for x in B) > tuple(x[-2] for x in B):
            continue
        L = rref(B)
        if L not in seen:
            seen.add(L)
            assert not possible(L, m, 7, allowed, 6)
    return Y, len(seen), possible(rref(Y), m, 7, allowed, 6)


def additional_pair(Z, m, allowed):
    n = len(Z[0])
    for q in (2, 3):
        for J in combinations(range(n), 2*q):
            y = tuple(sum(x[i] for i in J) for x in Z)
            if any(t % q for t in y):
                continue
            h = (2, *(t//q for t in y))
            if independent_use(Z, m, h) and eliminate(Z, m, h, allowed, Counter(), 2):
                return True
    return False


def finish(i, Z, m):
    """Reuse a split of six distinct known columns divided by two."""
    target = tuple(dot(x[:7], m) for x in Z)
    n = len(Z[0])
    # In 25 try 3u+2v+z, where u,v form the pair and z is in the triple.
    # In 17 try 3v0+v1 and two of the additional vertices.
    if i == 25:
        assert n == 12
        choices = [(u, v, j) for u, v in ((7, 8), (8, 7)) for j in (9, 10, 11)]
        residuals = [tuple(3*x[u]+2*x[v]+x[j] for x in Z) for u, v, j in choices]
    else:
        assert i == 17
        residuals = [tuple(3*x[0]+x[1]+x[u]+x[v] for x in Z)
                     for u, v in combinations(range(7, n), 2)]
    for J in combinations(range(n), 6):
        total = tuple(sum(x[j] for j in J) for x in Z)
        if any(t % 2 for t in total):
            continue
        if tuple(t-b for t, b in zip(target, total)) in residuals:
            return True
    return False


def main():
    states = list(inputs())
    assert len(states) == 44
    allowed = reduce_list(states)
    pair_rows = {}
    for i in (17, 24, 25, 26):
        Y, count, ok = opposite_pair(states[i], allowed)
        print('Pair', i, 'rank-five spaces excluded', count, 'rank six passes', ok)
        assert ok == (i != 26)
        pair_rows[i] = Y
    remaining = []
    # Profiles 24 and 25 can be tested on exactly the same lifted row spaces.
    for group, r in [([17], (2, 1, 1, 0, 0, 0, -1)),
                     ([24, 25], (3, 2, 2, 0, 0, -2, -2))]:
        Y = pair_rows[group[0]]
        h = (3, *(dot(x[:7], r) for x in Y))
        for i in group:
            c, m, X = states[i]
            assert pair_rows[i] == Y and r in block_vectors(c) and sum(r) == 3
            assert independent_use(Y, m, h)
        total = 0
        passed, final = Counter(), Counter()
        for L, rows in extensions(Y, h):
            total += 1
            for i in group:
                m = states[i][1]
                if not possible(L, m, 7, allowed, 6):
                    continue
                passed[i] += 1
                Z = tuple(x for x in rows if insert(L, x) == L)
                Z = tuple(zip(*dict.fromkeys(zip(*Z))))
                if not additional_pair(Z, m, allowed):
                    final[i, len(L)] += 1
                    assert i in (17, 25) and finish(i, Z, m)
        for i in group:
            print('Triple', i, 'spaces', total, 'pass fiber', passed[i],
                  'half-sum certificates by spatial rank 6 and 7', final[i, 6], final[i, 7], flush=True)
            if final[i, 6] + final[i, 7]:
                remaining.append(i)
    assert remaining == [17, 25]
    assert sorted(states[17][1]) == [1, 1, 2, 2, 2, 2, 2]
    assert sorted(states[25][1]) == [1, 1, 1, 2, 2, 2, 3]
    print('Profile 25 reduces support. Profile 17 reduces support or forces 25.')
    print('No seven-column minimum support survives.')


if __name__ == '__main__':
    main()
