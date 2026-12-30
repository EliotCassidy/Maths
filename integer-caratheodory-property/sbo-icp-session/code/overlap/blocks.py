"""Direct lower hull for the common-size gluing in Theorem 7."""
from itertools import combinations
from math import factorial
from collections import Counter
from lift import project, facet

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(blocks, k, allowed):
    n = sum(len(A|B|C) for A,B,C in blocks)
    cols = [f for f in map(frozenset,combinations(range(n),k))
            if all(allowed(f,A,B,C) for A,B,C in blocks)]
    pts = project([[1]+[int(i in f) for i in range(n)] for f in cols])
    d = len(pts[0])
    sizes = [tuple(len(f & (A|B|C)) for A,B,C in blocks) for f in cols]
    costs = [-sum(len(f&B)**2+len(A-f)**2+len(f&(A|B|C))**2 for A,B,C in blocks)
             for f in cols]
    radix = 2*factorial(d+1)*n+1

    def append(row):
        for j,c in enumerate(row):
            costs[j] = costs[j]*radix+c

    # In these examples each local set is determined by its state.
    # Choose the local distributions first.
    for A,B,C in blocks:
        here = [(len(f&B), len(A-f), len(f&(A|B|C)), tuple(sorted(f&C))) for f in cols]
        assert len(set(here)) == len({f&(A|B|C) for f in cols})
        for state in sorted(set(here)):
            append([int(s == state) for s in here])

    # The prefix totals distinguish joint size patterns even when the
    # floor vector is unknown. Use actual counts in the objective.
    for j in range(len(blocks)):
        for prefix in sorted({s[:j] for s in sizes}):
            for i in range(j,len(blocks)):
                append([s[i] if s[:j] == prefix else 0 for s in sizes])

    # With size patterns fixed, couple them successively to local sets.
    partial = sizes[:]
    for A,B,C in blocks:
        partial = [p+(tuple(sorted(f&(A|B|C))),) for f,p in zip(cols,partial)]
        for row in sorted(set(partial)):
            append([int(p == row) for p in partial])
    counts = Counter(facet(pts,costs,s) for s in combinations(range(len(cols)), d))
    assert counts[1] > 0 and set(counts) <= {-1,0,1}
    print("blocks",len(blocks),"shared",sum(len(c) for _,_,c in blocks),
          "joint sizes",len(set(sizes)),"columns",len(cols),
          "subsets",sum(counts.values()),"unit lower",counts[1])


if __name__ == "__main__":
    # L_h = U(1,3), K_h = U(2,3).
    check([({i},{i+1},{i+2,i+3}) for i in (0,4)], 3,
          lambda f,A,B,C: len(f&(B|C)) <= 1 and len((A|C)-f) <= 2)
    # A,B empty. All C groups have cap one, K is free.
    check([(set(),set(),C) for C in ({0,1},{2,3},{4},{5})], 2,
          lambda f,A,B,C: len(f&C) <= 1)
