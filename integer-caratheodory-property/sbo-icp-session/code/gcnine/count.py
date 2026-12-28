"""count.py TREES N R: labelled counts of the cell types from generating functions.
A(x,u) counts networks with a base point: x marks the other elements (exponentially), u the
rank minus one.  With s, p the series and parallel joins,
   p = exp(x+s)-1-(x+s),   s = (exp(u(x+p))-1-u(x+p))/u,   A = x+s+p.
A tree with one other node K replaces every element of K by such a network, so the count is
N! [x^N u^(R-r(K))] A^|K| / |Aut K|.  Series-parallel networks: (N-1)! [x^(N-1) u^(R-1)] A.
The enumerated file must give the same labelled count for every node."""
import sys
from fractions import Fraction as Q
from itertools import permutations
from math import factorial
from trees import nodes
N, R = int(sys.argv[2]), int(sys.argv[3])
def mul(a, b):
    c = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if i + k <= N: c[i+k, j+l] = c.get((i+k, j+l), 0) + x * y
    return c
def add(*z):
    c = {}
    for a in z:
        for k, x in a.items(): c[k] = c.get(k, 0) + x
    return c
def tail(a):  # exp(a)-1-a
    out, t = {}, a
    for n in range(2, N + 1):
        t = {k: x / n for k, x in mul(t, a).items()}; out = add(out, t)
    return out
x = {(1, 0): Q(1)}; s, p = {}, {}
for _ in range(N):
    s, p = {(i, j-1): c for (i, j), c in tail({(i, j+1): c for (i, j), c in add(x, p).items()}).items()}, tail(add(x, s))
A = add(x, s, p)
got = {}
for l in open(sys.argv[1]):
    k, a, _ = l.split(); got[int(k)] = got.get(int(k), 0) + factorial(N) // int(a)
for name, t, B in nodes():
    r = next(iter(B)).bit_count()
    if name == 0: want = factorial(N-1) * A.get((N-1, R-1), 0)
    else:
        aut = sum(all(sum(1 << g[e] for e in range(t) if b >> e & 1) in B for b in B) for g in permutations(range(t)))
        P = {(0, 0): Q(1)}
        for _ in range(t): P = mul(P, A)
        want = factorial(N) * P.get((N, R-r), 0) / aut
    print('node', name, 'labelled', got.get(name, 0), 'expected', want); assert want == got.get(name, 0)
print('ACCEPTED', sum(got.values()))
