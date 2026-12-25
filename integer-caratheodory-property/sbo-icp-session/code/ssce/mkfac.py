import sys
from gx import Poly
d = int(sys.argv[1])
for l in open(sys.argv[2]):
    m = int(l)
    V = [tuple((x >> j) & 1 for j in range(d)) for x in range(1 << d) if m >> x & 1]
    F = Poly(V).facets
    print(m, len(F))
    for a, b, _ in F: print(' '.join(map(str, a)), b)
