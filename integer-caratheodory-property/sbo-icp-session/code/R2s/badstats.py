"""Statistics of bad full-dim split joins of an example: index, primes, support sizes of common mod-l flows,
and whether G0 or G1 is an edge / the type (dims)."""
import sys
from collections import Counter
from examples import ALL
from anat import *
from allbad import ss_joins, describe
ex = sys.argv[1]; n, B1, B2, names = ALL[ex]()
C, V = common(B1, B2, n); Q = Poly(V); fl = Q.face_lattice(); r1 = rank_fn(B1, n); r2 = rank_fn(B2, n)
print(ex, 'dim', Q.d, flush=True)
cnt = Counter(); shown = Counter()
for e in range(n):
    if len({v[e] for v in V}) < 2: continue
    for G0, G1, ix in ss_joins(Q, e):
        if ix == 1: continue
        comps, ker = anatomy(n, B1, B2, C, e, [C[i] for i in G0], [C[i] for i in G1], r1, r2)
        sig = (ix, fl[G0], fl[G1], tuple((l, len(K), min(len(y) for y in K)) for l, K in ker.items() if K))
        cnt[sig] += 1
        if shown[sig] < int(sys.argv[2] if len(sys.argv) > 2 else 0):
            shown[sig] += 1; print('e', names[e], sig); describe(n, B1, B2, C, names, Q, e, G0, G1, ix, r1, r2)
for k, v in sorted(cnt.items()): print(k, v)
