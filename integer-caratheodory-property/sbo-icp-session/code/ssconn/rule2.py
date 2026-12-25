"""For (p,e) where AV-closed fails at e (sampled vertices), record which caps cut the vertices (side 0 / side 1)."""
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
            for e in [e for e in range(n) if 0 < p[e] < 1]:
                S = dp_exact.Split(R, n, r, e, p); ok = False; cut = set(); nv = 0
                for _ in range(40):
                    x = S.float_vertex(nrng.normal(size=S.m))
                    if x is None: continue
                    ex = S.exact_vertex(x)
                    if not ex: continue
                    nv += 1
                    if avc.caps_ok(ex[0], ex[1], X, e, r) is not None: ok = True; break
                    for Hh in X:
                        sd = Hh >> e & 1; q = ex[sd]
                        if sum(q[j] for j in range(n) if Hh >> j & 1) > r - 1: cut.add((Hh, sd))
                n0 = sum(1 for Hh in X if not Hh >> e & 1); n1 = len(X) - n0
                key = ('ok' if ok else 'FAIL', 'onesided' if n0 == 0 or n1 == 0 else 'twosided')
                st[key] += 1
                if not ok:
                    s0 = sum(1 for c in cut if c[1] == 0); s1 = len(cut) - s0; st[('FAILcut', s0, s1)] += 1
                    if s0 * s1 == 0:
                        Hs = [c[0] for c in cut]; st[("ONEdist", tuple(sorted(popc(a & b) for i, a in enumerate(Hs) for b in Hs[i+1:])), r)] += 1
                    if s0 * s1 > 0:
                        H0 = [c[0] for c in cut if c[1] == 0]; H1 = [c[0] for c in cut if c[1] == 1]
                        st[('FAILdist', tuple(sorted(popc(a & b) for a in H0 for b in H1)))] += 1
print(sorted(st.items(), key=str))
