"""For sampled p in P and each e (0<p_e<1): is (U_i, L_i) paramodular for i=1,2, where on E-e
U_i(X) = r_i(X+e)-1, L_i(Y) = (p(Y) - (1-t) r_i(Y))/t ?  Cross-inequality, rescaled by t:
   p(X&Y) <= t [r(X+e) - r(X-Y+e)] + (1-t) [r(Y) - r(Y-X)]   for all X, Y subsets of E-e."""
import sys, random
from collections import Counter
import numpy as np
import splitlat as S

def paramodular(n, r, p, e):
    t = p[e]; full = ((1 << n) - 1) & ~(1 << e)
    subs = np.array([m for m in range(1 << n) if m & (1 << e) == 0], dtype=np.int64)
    bits = ((subs[:, None] >> np.arange(n)[None, :]) & 1).astype(float)
    pv = np.zeros(1 << n); pv[subs] = bits @ p
    worst = 0.0
    for X in subs:
        Y = subs
        lhs = pv[X & Y]
        rhs = t * (r[X | (1 << e)] - r[(X & ~Y) | (1 << e)]) + (1 - t) * (r[Y] - r[Y & ~X])
        worst = max(worst, float((lhs - rhs).max()))
    return worst

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[2])); samples = int(sys.argv[3])
    st = Counter(); ex = []
    for li, line in enumerate(open(sys.argv[1])):
        a = list(map(int, line.split())); n = a[0]; ka = a[1]; A = a[2:2+ka]; kb = a[2+ka]; B = a[3+ka:3+ka+kb]
        if n > 10: continue
        C = [x for x in A if x in set(B)]; r1, r2 = S.ranks(A, n), S.ranks(B, n)
        V = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
        for s in range(samples):
            k = rng.randint(2, len(C)); idx = rng.sample(range(len(C)), k)
            w = np.array([rng.random() for _ in idx]); w /= w.sum(); p = (w[:, None] * V[idx]).sum(0)
            es = [e for e in range(n) if 1e-6 < p[e] < 1 - 1e-6]
            good = [e for e in es if max(paramodular(n, r1, p, e), paramodular(n, r2, p, e)) < 1e-9]
            st['points'] += 1; st['some e paramodular'] += bool(good); st['all e paramodular'] += len(good) == len(es)
            if not good and len(ex) < 3: ex.append((li, p.round(3).tolist()))
    print(dict(st)); print(ex)
