"""Doubled instances: N = M1 (+) M2* on 2n elements, paired with the partition into pairs {e, e+n}.
Its common bases are {S + (E-S)' : S common basis of (M1,M2)}, so the polytope is lattice-affinely the same with
x_{e'} = 1 - x_e.  We build it from scratch (bases of N, partition matroid, Edmonds facets) and compare: #V, dim,
#facets, per-element split-join counts, index histogram (doubled), and point verdicts at the same points.
usage: dbl.py jsonl maxinst"""
import sys, json, random
import numpy as np
from mats import dual, direct_sum, partition, popc, sbo
from famlib import Inst, gen_points, candidate_ineqs
fn = sys.argv[1]; MAXI = int(sys.argv[2]); rng = random.Random(11); k = 0
for L in open(fn):
    r = json.loads(L)
    if r.get('status') != 'ok' or not r.get('B1') or r['nV'] > 70: continue
    if not sum(v for kk, v in r['hist'].items() if int(kk) > 1): continue
    n = r['n']; B1, B2 = r['B1'], r['B2']; C = sorted(set(B1) & set(B2)); V = [tuple((b >> i) & 1 for i in range(n)) for b in C]
    N = direct_sum(B1, n, dual(B2, n), n); Pm = partition([[e, e + n] for e in range(n)], [1] * n, 2 * n)
    C2 = sorted(set(N) & set(Pm)); V2 = [tuple((b >> i) & 1 for i in range(2 * n)) for b in C2]
    # vertex correspondence
    idx = {tuple(v[:n]): i for i, v in enumerate(V2)}; assert all(tuple(1 - t for t in v[n:]) == v[:n] for v in V2)
    perm = [idx[v] for v in V]
    I = Inst(V, args=('bad', '500'), ineqs=candidate_ineqs(B1, B2, n))
    # candidates for (N, pairs): rank inequalities of the two summands of N separately, of the pairs, and x >= 0
    from famlib import rank_vectors
    r1 = rank_vectors(B1, n); r2d = rank_vectors(dual(B2, n), n)
    ine2 = [(S, int(r1[S])) for S in range(1, 1 << n)] + [(S << n, int(r2d[S])) for S in range(1, 1 << n)]
    ine2 += [((1 << e) | (1 << (e + n)), 1) for e in range(n)] + [(-(1 << e), 0) for e in range(2 * n)]
    I2 = Inst(V2, args=(), ineqs=ine2)
    h2 = {kk: v // 2 for kk, v in I2.hdr['hist'].items()}
    sj_ok = all(I2.hdr['sj'][e] == I.hdr['sj'][e] and I2.hdr['sj'][e + n] == I.hdr['sj'][e] for e in range(n))
    P = gen_points(I, rng, 200, kinds=('inbad', 'dir', 'nearfac', 'fcen'))
    lam1 = [l for kk, l in P]; lam2 = []
    for l in lam1:
        z = np.zeros(len(V2)); z[perm] = l; lam2.append(z)
    R1 = I.test(lam1); R2 = I2.test(lam2); mism = 0
    for a, b in zip(R1, R2):
        if a is None or b is None:
            mism += (a is None) != (b is None); continue
        if (a['SS'], a['PY'], a['R2any'], a['R2all'], a['nfail']) != (b['SS'], b['PY'], b['R2any'], b['R2all'], b['nfail'] // 2) or b['st'][:n] != a['st'] or b['st'][n:] != a['st']: mism += 1
    print('inst d', I.d, 'd2', I2.d, '#V', len(V), len(V2), 'facets', len(I.fac), len(I2.fac), 'hist', I.hdr['hist'], 'hist2/2', h2, 'sj equal', sj_ok, 'points', len(P), 'mismatch', mism, flush=True)
    I.close(); I2.close(); k += 1
    if k >= MAXI: break
