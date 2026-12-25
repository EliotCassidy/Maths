"""Caps class experiment (SAMPLING, LP in floats): for p in int Q, does some fractional e admit a vertex of the
*matroid* split polytope D^P(p) (P = B(M2)) that avoids every cap facet on the relevant side?
Such a vertex is a vertex of D^Q(p) of type I/I, hence good (Cor. S1): Lemma SS at p.
D^P(p) in q1-coordinates: q1 in B(M2/e), q0=(p - t q1)/(1-t) in B(M2 \\ e).
usage: dp_avoid.py npairs npoints seed"""
import sys, random, itertools, json
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core
def popc(x): return bin(x).count('1')
def rankf(B, n):
    R = cert.rank_table(B, n); return R
def split_vertices(R, n, r, e, p, nobj, rng):
    """sample vertices of D^P(p) via random objectives. R = rank table of M2 on n elements."""
    Ep = [f for f in range(n) if f != e]; m = len(Ep); t = p[e]
    full = (1 << n) - 1; A_ub = []; b_ub = []
    for S in range(1, 1 << m):
        A = sum(1 << Ep[i] for i in range(m) if S >> i & 1)
        row = [1.0 if S >> i & 1 else 0.0 for i in range(m)]
        rc = R[A | 1 << e] - 1            # rank in M/e  (e not a loop assumed)
        rd = R[A]                          # rank in M\e (e not a coloop assumed)
        pA = sum(p[f] for f in range(n) if A >> f & 1)
        A_ub.append(row); b_ub.append(rc)                                     # q1(A) <= r_{M/e}(A)
        A_ub.append([-x for x in row]); b_ub.append(-(pA - (1 - t) * rd) / t)  # q1(A) >= (p(A)-(1-t) r_{M\e}(A))/t
    A_eq = [[1.0] * m]; b_eq = [r - 1]
    A_ub = np.array(A_ub); b_ub = np.array(b_ub); out = []
    for _ in range(nobj):
        c = rng.normal(size=m)
        res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, 1)] * m, method='highs')
        if res.status == 0:
            q1 = np.zeros(n); q1[Ep] = res.x; q1[e] = 1
            q0 = (np.array(p) - t * q1) / (1 - t); q0[e] = 0
            out.append((q0, q1))
    return out
def run(npairs, npts, seed, kind='gam'):
    rng = random.Random(seed); nrng = np.random.default_rng(seed)
    n8, V8, _ = cert.vamos(); pool = []
    for L, E in seeds16.random_extensions(V8, 8, 150, rng, maxgen=3):
        if mops.sbo(E, 9) and seeds16.is_paving(E, 9) and seeds16.is_paving(mops.dual(E, 9), 9):
            pool.append((E, mops.circuit_hyperplanes(E, 9)))
    tot = dict(points=0, avoid_some_e=0, fail=0); fails = []
    done = 0
    while done < npairs:
        M1, CH = rng.choice(pool); M2, lab = t_core.rand_M2(rng, 9, 4, kind, [q[0] for q in pool])
        if not M2: continue
        C = sorted(set(M1) & set(M2)); X = [H for H in CH if H in set(M2)]
        if len(C) < 12 or not X or not mops.sbo(M2, 9): continue
        if t_core.dimV(C, 9) < 6: continue
        R = cert.rank_table(M2, 9); done += 1
        V = np.array([[(x >> j) & 1 for j in range(9)] for x in C], dtype=float)
        # cap facet vertex sets: neighbours of H in C
        for _ in range(npts):
            H = rng.choice(X); Hs = [j for j in range(9) if H >> j & 1]
            nb = [i for i, x in enumerate(C) if popc(x & H) == 3]
            lam = nrng.dirichlet(np.ones(len(C)) * 0.3)
            if len(X) >= 2 and rng.random() < 0.4:
                H2 = rng.choice(X); nb2 = [i for i, x in enumerate(C) if popc(x & H2) == 3]
                if nb and nb2:
                    w = rng.uniform(0.85, 0.999); a = rng.uniform(0.2, 0.8)
                    lam = (1 - w) * lam; lam[nb] += w * a * nrng.dirichlet(np.ones(len(nb)) * 0.5); lam[nb2] += w * (1 - a) * nrng.dirichlet(np.ones(len(nb2)) * 0.5)
            elif nb and rng.random() < 0.8:
                mu = nrng.dirichlet(np.ones(len(nb)) * 0.5); w = rng.uniform(0.6, 0.98)
                lam = (1 - w) * lam; lam[nb] += w * mu
            p = lam @ V
            frac = [e for e in range(9) if 1e-6 < p[e] < 1 - 1e-6]
            ok = False
            for e in frac:
                for q0, q1 in split_vertices(R, 9, 4, e, p, 12, nrng):
                    bad = False
                    for Hh in X:
                        Hl = [j for j in range(9) if Hh >> j & 1]
                        if e in Hl:
                            if q1[Hl].sum() > 3 - 1e-7: bad = True; break
                        else:
                            if q0[Hl].sum() > 3 - 1e-7: bad = True; break
                    if not bad: ok = True; break
                if ok: break
            tot['points'] += 1; tot['avoid_some_e' if ok else 'fail'] += 1
            if not ok: fails.append(dict(M1=M1, M2=M2, p=list(p)))
    tot['kind']=kind; print(json.dumps(tot)); json.dump(fails[:20], open('logs16/dp_avoid_fails_%d.json' % seed, 'w'))
if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'gam')
