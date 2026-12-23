import sys, itertools
from z3full import all_fail
d = 5
for m in map(int, sys.argv[1:]):
    V = [tuple((x >> j) & 1 for j in range(d)) for x in range(32) if m >> x & 1]
    res = []
    for es in itertools.combinations(range(5), 4):
        r, p, info = all_fail(V, es=list(es)); res.append((es, r, p and [str(x) for x in p]))
    print(m, [(es, r) for es, r, p in res], [p for es, r, p in res if p], flush=True)
