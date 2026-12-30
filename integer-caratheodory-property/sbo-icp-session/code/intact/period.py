"""Five updates with exactly eleven individual group selections."""
from itertools import permutations, product
from collections import Counter
from check import directions, extend, minors, ray_test


def words():
    perms = [[sum(1 << p[j] for j in range(3) if t >> j & 1) for t in range(8)]
             for p in permutations(range(3))]
    for w in product(range(1, 8), repeat=5):
        if sum(t.bit_count() for t in w) != 11:
            continue
        if any(sum(t >> j & 1 for t in w) < 3 for j in range(3)):
            continue
        if w == min(tuple(p[t] for t in w[i:]+w[:i]) for i in range(5) for p in perms):
            yield w


def verify(w):
    # The doubles in a group visited f times run 0,2,...,f-1,1,0.
    labels = [iter(list(range(2, sum(t >> j & 1 for t in w)))+[1, 0]) for j in range(3)]
    p = tuple(((0, 0, 0), tuple(int(i == j) for i in range(3))) for j in range(3))
    state = ((0, 1),)*3
    path = []
    for mask in w:
        path.append(state)
        after = tuple((next(labels[j]), a) if mask >> j & 1 else (a, b)
                      for j, (a, b) in enumerate(state))
        p = extend(p, state, after)
        if not p:
            return 0
        state = after
    assert state == path[0] and sum(map(len, p)) == 11
    if not all(any(minors(directions(p, t))) for t in path):
        return 0
    assert len(p[0][0]) == 4
    return ray_test(p, path)


if __name__ == '__main__':
    assert __debug__
    outcomes = Counter(verify(w) for w in words())
    print("five steps with eleven selections, words", sum(outcomes.values()),
          "eliminated by stage", sorted(outcomes.items()))
