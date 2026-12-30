"""Last zero-degree case, using a terminal strongly connected component."""
from collections import defaultdict
from itertools import product
from check import allowed, direction, graph, lift, verify


def recurrent(live):
    """Every state in the terminal component has a predecessor there."""
    while live:
        entered = defaultdict(int)
        for S, selections in graph(live).items():
            for T, U, options in selections:
                for Q, N in options:
                    bits = live[S] & live[Q]
                    if bits and any(allowed(T, U, N)):
                        entered[Q] |= bits
        if entered == live:
            break
        live = dict(entered)
    return live


def simultaneous(live):
    def choices(s):
        return product(*(range(max(0, -x), min(s[0], s[1]-x)+1)
                         for x in direction(s)))

    edges = defaultdict(list)
    for S, selections in graph(live).items():
        for T, U, options in selections:
            step = []
            for Q, N in options:
                if not live[S] & live[Q]:
                    continue
                for M in allowed(T, U, N):
                    # The ray filters have forced a bijection of intact groups.
                    assert all(sum(x > 0 for x in row) == 1 for row in M)
                    assert all(sum(x > 0 for x in col) == 1 for col in zip(*M))
                    roles = [T[row.index(max(row))] for row in M]
                    step.append((Q, N, roles))
            edges[S].append(step)

    states = {(S, h): live[S] for S in live for h in product(*map(choices, S))}
    print("joint initial", len(states))
    while True:
        before = states.copy()
        for (S, h), mask in before.items():
            totals = dict(zip(S, h))
            for step in edges[S]:
                union = 0
                for Q, N, roles in step:
                    new = totals.copy()
                    for n, p in zip(N, roles):
                        new[n] = tuple(x-y for x, y in zip(totals[p], direction(n)))
                    union |= states.get((Q, tuple(new[t] for t in Q)), 0)
                mask &= union
            if mask:
                states[S, h] = mask
            else:
                del states[S, h]
        if states == before:
            return states


if __name__ == '__main__':
    assert __debug__
    live = verify(15, 'zero')
    for axis in range(3):
        live = lift(live, graph(live), 'zero', axis)
        print("repeat axis", axis, len(live))
    live = recurrent(live)
    print("after predecessor test", len(live))
    result = simultaneous(live)
    print("joint final", len(result))
    assert not result
