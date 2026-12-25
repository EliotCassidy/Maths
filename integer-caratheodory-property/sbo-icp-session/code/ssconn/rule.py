"""Which element works for AV-closed?  For random p, record for each fractional e whether a closed-feasible D^P vertex
was found (sampling, exact vertices), and test simple rules.  usage: rule.py npts seed files..."""
import sys, os, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
import dp_exact, avc, cert, ssc
def popc(x): return bin(x).count('1')
npts, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); nrng = np.random.default_rng(seed); st = collections.Counter()
for fn in sys.argv[3:]:
    for L in open(fn):
        f = json.loads(L)
        if f.get('status') != 'ok': continue
        n = f['n']; B1, N = f['B1'], f['B2']; r = popc(N[0]); X = ssc.caps_of(B1, N, n); V = sorted(set(B1) & set(N)); R = cert.rank_table(N, n)
        for _ in range(npts):
            wt = [Fr(rng.randint(1, 9)) for _ in V]; H = rng.choice(X); nb = [i for i, x in enumerate(V) if popc(x & H) == r - 1]
            if nb and rng.random() < 0.8:
                for i in nb: wt[i] *= rng.randint(5, 60)
            s = sum(wt); p = [sum((wt[i] for i, x in enumerate(V) if x >> j & 1), Fr(0)) / s for j in range(n)]
            if any(sum(p[j] for j in range(n) if Hh >> j & 1) >= r - 1 for Hh in X): continue
            frac = [e for e in range(n) if 0 < p[e] < 1]; good = {}
            for e in frac:
                S = dp_exact.Split(R, n, r, e, p); ok = False
                for _ in range(40):
                    x = S.float_vertex(nrng.normal(size=S.m))
                    if x is None: continue
                    ex = S.exact_vertex(x)
                    if ex and avc.caps_ok(ex[0], ex[1], X, e, r) is not None: ok = True; break
                good[e] = ok
            st['pts'] += 1; st['some'] += any(good.values()); st['frac_good_sum'] += sum(good.values()); st['frac_sum'] += len(frac)
            ext = min(frac, key=lambda e: min(p[e], 1 - p[e])); st['R_extreme'] += good[ext]
            mid = min(frac, key=lambda e: abs(p[e] - Fr(1, 2))); st['R_mid'] += good[mid]
            # e in fewest caps on the 'heavy' side: number of caps containing e weighted
            nc = lambda e: sum(1 for Hh in X if Hh >> e & 1); few = min(frac, key=lambda e: min(nc(e), len(X) - nc(e))); st['R_onesided'] += good[few]
            st['all'] += all(good.values())
print(dict(st))
