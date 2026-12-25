"""Compare bad (index>1) and good vertices of D(p): total face dimension, per e."""
import sys, random
from collections import Counter
import numpy as np
from scipy.optimize import linprog
import splitlat as S
def vert(n, V, r1, r2, p, e, cvec):
    t = p[e]; i1 = [j for j in range(len(V)) if V[j, e] == 1]; i0 = [j for j in range(len(V)) if V[j, e] == 0]
    n1, n0 = len(i1), len(i0); Aeq = np.zeros((n + 2, n1 + n0)); beq = np.zeros(n + 2)
    Aeq[:n, :n1] = t * V[i1].T; Aeq[:n, n1:] = (1 - t) * V[i0].T; beq[:n] = p; Aeq[n, :n1] = 1; Aeq[n + 1, n1:] = 1; beq[n] = beq[n + 1] = 1
    res = linprog(np.concatenate([V[i1] @ cvec, np.zeros(n0)]), A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
    q1 = V[i1].T @ res.x[:n1]; q0 = V[i0].T @ res.x[n1:]
    K1 = S.int_kernel(S.tight_rows(q1, e, n, r1, r2, True), n); K0 = S.int_kernel(S.tight_rows(q0, e, n, r1, r2, False), n)
    return S.index_of(K0 + K1), len(K0), len(K1)
rng = random.Random(int(sys.argv[2])); st = Counter()
for li, line in enumerate(open(sys.argv[1])):
    a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
    C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
    V = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    for s in range(int(sys.argv[3])):
        k = rng.randint(2, len(C)); idx = rng.sample(range(len(C)), k)
        w = np.array([rng.random() for _ in idx]); w /= w.sum(); p = (w[:, None] * V[idx]).sum(0)
        for e in range(n):
            if not (1e-6 < p[e] < 1 - 1e-6): continue
            vs = [vert(n, V, r1, r2, p, e, np.array([rng.gauss(0, 1) for _ in range(n)])) for _ in range(6)]
            if all(v[0] == 1 for v in vs): continue
            mx = max(v[1] + v[2] for v in vs)
            for v in vs:
                st[('bad' if v[0] != 1 else 'good', 'maxdim' if v[1] + v[2] == mx else 'lowdim')] += 1
print(dict(st))
