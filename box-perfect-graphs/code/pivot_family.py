import itertools, sys, numpy as np
from mntu import *
from families import fast_mntu
from constructions import cycle_matrix
def A_from(S, F):
    n = len(S)
    rows = [[1] * (n + 1)]
    for i in range(n):
        rows.append([1] + [1 - S[i][j] for j in range(n)] if i in F else [0] + list(S[i]))
    return rows
for n in (3, 5):
    for line in open("../data/mntu_dlex_%d.txt" % n):
        S = [list(r) for r in parse_line(line)]
        good = []
        for k in range(n + 1):
            for F in itertools.combinations(range(n), k):
                if fast_mntu(A_from(S, set(F))): good.append(F)
        print(n, ["".join(map(str, r)) for r in S], "flip sets F giving mnTU A:", good)
