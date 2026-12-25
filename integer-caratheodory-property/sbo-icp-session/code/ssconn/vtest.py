"""Conjecture V (general matroid pairs): at p in relint Q = B(M1) cap B(M2), some fractional e has a vertex of
D^{P2}_e(p) lying in D^{P1}_e(p), or a vertex of D^{P1}_e(p) lying in D^{P2}_e(p).
(By Lemma G of ssconn_REPORT such a vertex is a good split vertex of Q, so V implies Lemma SS at p.)
Vertices: float LP with random objectives + exact Fraction re-derivation (dp_exact.Split); membership of both sides
in the other matroid's minors checked exactly on all subsets.  SAMPLING (vertex search not exhaustive).
lib: check_V(n, B1, B2, p, nrng, nobj) -> (e, which) or None"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
import dp_exact, cert
def popc(x): return bin(x).count('1')
def in_side(q, R, n, e, side, r):
    """q (Fractions, length n) with q_e = side: is q in B(M\\e) (side 0) or B(M/e)+e (side 1)?"""
    Ep = [f for f in range(n) if f != e]; m = len(Ep)
    den = 1
    for f in Ep: den = den * q[f].denominator // np.gcd(den, q[f].denominator)
    qi = [int(q[f] * den) for f in Ep]
    if sum(qi) != (r - side) * den: return False
    for S in range(1, 1 << m):
        A = 0; s = 0
        for i in range(m):
            if S >> i & 1: A |= 1 << Ep[i]; s += qi[i]
        rk = int(R[A | (1 << e)]) - 1 if side else int(R[A])
        if s > rk * den: return False
    return True
def check_V(n, B1, B2, R1, R2, p, nrng, nobj=40):
    r = popc(B1[0]); frac = [e for e in range(n) if 0 < p[e] < 1]
    for e in sorted(frac, key=lambda e: abs(p[e] - Fr(1, 2))):
        for which, (Ra, Rb) in (('P2', (R2, R1)), ('P1', (R1, R2))):
            S = dp_exact.Split(Ra, n, r, e, p); seen = set()
            for _ in range(nobj):
                x = S.float_vertex(nrng.normal(size=S.m))
                if x is None: continue
                ex = S.exact_vertex(x)
                if not ex: continue
                k = tuple(ex[1])
                if k in seen: continue
                seen.add(k)
                if in_side(ex[0], Rb, n, e, 0, r) and in_side(ex[1], Rb, n, e, 1, r): return e, which
    return None
def rand_point(V, n, rng):
    wt = [Fr(rng.randint(1, 9)) for _ in V]
    k = rng.random()
    if k < 0.5:   # concentrate on a random subset (near a face)
        S = rng.sample(range(len(V)), max(2, len(V) // rng.randint(2, 5)))
        for i in S: wt[i] *= rng.randint(5, 80)
    s = sum(wt); return [sum((wt[i] for i, x in enumerate(V) if x >> j & 1), Fr(0)) / s for j in range(n)]
if __name__ == '__main__':
    # usage: vtest.py jsonl npts seed [maxlines]   (lines with B1, B2; n inferred)
    fn, npts, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); maxl = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
    rng = random.Random(seed); nrng = np.random.default_rng(seed); tot = dict(inst=0, pts=0, ok=0); miss = []
    for li, L in enumerate(open(fn)):
        if li >= maxl: break
        f = json.loads(L); B1, B2 = f['B1'], f['B2']
        if not B1 or not B2: continue
        n = f.get('n') or (f.get('r') or {}).get('n') or max(max(B1), max(B2)).bit_length()
        V = sorted(set(B1) & set(B2))
        if len(V) < 3: continue
        R1 = cert.rank_table(B1, n); R2 = cert.rank_table(B2, n); tot['inst'] += 1
        for _ in range(npts):
            p = rand_point(V, n, rng); res = check_V(n, B1, B2, R1, R2, p, nrng); tot['pts'] += 1
            if res: tot['ok'] += 1
            else: miss.append(dict(line=li, p=[str(c) for c in p])); print('MISS', li, [str(c) for c in p], flush=True)
    print(json.dumps(tot), flush=True); json.dump(miss, open('out/vmiss_%s_%d.json' % (os.path.basename(fn), seed), 'w'))
