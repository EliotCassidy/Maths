"""AV-closed sampling on the control instances (out/ctrl_*.jsonl).  usage: avc_ctrl.py npts seed files..."""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
import avc, cert, ssc, collections
def popc(x): return bin(x).count('1')
npts, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); nrng = np.random.default_rng(seed)
stat = collections.Counter(); misses = []
for fn in sys.argv[3:]:
    for L in open(fn):
        f = json.loads(L)
        if f.get('status') != 'ok': continue
        n, r, B1, N = f['n'], f['r'], f['B1'], f['B2']; X = ssc.caps_of(B1, N, n); V = sorted(set(B1) & set(N))
        R = cert.rank_table(N, n); key = ('sbo1' if f['sbo1'] else 'nsbo1', 'sbo2' if f['sbo2'] else 'nsbo2', 'K4X' if f['K4X'] else '-', f['SSconn'])
        for _ in range(npts):
            wt = [Fr(rng.randint(1, 9)) for _ in V]; H = rng.choice(X); nb = [i for i, x in enumerate(V) if popc(x & H) == r - 1]
            if nb and rng.random() < 0.7:
                for i in nb: wt[i] *= rng.randint(5, 60)
            s = sum(wt); p = [sum((wt[i] for i, x in enumerate(V) if x >> j & 1), Fr(0)) / s for j in range(n)]
            if any(sum(p[j] for j in range(n) if Hh >> j & 1) >= r - 1 for Hh in X): continue
            res = avc.certify_closed(R, n, r, X, p, nrng, nobj=80)
            stat[key + ('pts',)] += 1
            if res is None: stat[key + ('MISS',)] += 1; misses.append(dict(f=fn, B1=B1, B2=N, p=[str(x) for x in p], key=key))
for k, v in sorted(stat.items()): print(k, v)
json.dump(misses[:200], open('out/avc_ctrl_miss_%d.json' % seed, 'w'))
