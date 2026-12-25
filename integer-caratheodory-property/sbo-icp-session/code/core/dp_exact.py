"""EXACT certificates for Conjecture AV (caps class): at a rational interior point p, find an element e and an
exact vertex (q0,q1) of the matroid split polytope D^P_e(p) (P = B(M2)) with q0(H) < r-1 for all caps H not containing
e and q1(H) < r-1 for all caps H containing e.  Float LP proposes vertices; each is re-derived in Fractions from its
tight constraints (unique solution, all constraints re-checked exactly).  By Cor. S1 such a vertex is a good split
vertex of Q, so this certifies Lemma SS at p.
usage: dp_exact.py npairs npts seed kind mode(sbo|ctrl)"""
import sys, random, json, itertools
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core
def popc(x): return bin(x).count('1')
def solve_exact(rows, rhs, m):
    """unique solution of rows x = rhs (Fractions) or None"""
    M = [list(map(Fr, r)) + [Fr(b)] for r, b in zip(rows, rhs)]
    piv = []; row = 0
    for c in range(m):
        pr = next((i for i in range(row, len(M)) if M[i][c] != 0), None)
        if pr is None: return None
        M[row], M[pr] = M[pr], M[row]; inv = 1 / M[row][c]; M[row] = [x * inv for x in M[row]]
        for i in range(len(M)):
            if i != row and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(c); row += 1
    for i in range(row, len(M)):
        if M[i][m] != 0: return None
    return [M[i][m] for i in range(m)]
class Split:
    def __init__(self, R, n, r, e, p):
        self.n, self.r, self.e, self.p = n, r, e, p; self.Ep = [f for f in range(n) if f != e]; m = self.m = len(self.Ep)
        t = self.t = p[e]; self.C = []   # constraints (row, kind, bound): row.q1 <= b
        for S in range(1, 1 << m):
            A = sum(1 << self.Ep[i] for i in range(m) if S >> i & 1); row = [1 if S >> i & 1 else 0 for i in range(m)]
            pA = sum((p[f] for f in range(n) if A >> f & 1), Fr(0))
            self.C.append((row, Fr(int(R[A | 1 << e]) - 1)))
            self.C.append(([-x for x in row], -(pA - (1 - t) * int(R[A])) / t))
        for i in range(m):
            row = [0] * m; row[i] = 1; self.C.append((row, Fr(1))); self.C.append(([-x for x in row], Fr(0)))
        self.Aub = np.array([c[0] for c in self.C], dtype=float); self.bub = np.array([float(c[1]) for c in self.C])
    def float_vertex(self, c):
        res = linprog(c, A_ub=self.Aub, b_ub=self.bub, A_eq=[[1.0] * self.m], b_eq=[self.r - 1], bounds=[(None, None)] * self.m, method='highs')
        return res.x if res.status == 0 else None
    def exact_vertex(self, x):
        sl = self.bub - self.Aub @ x; tight = [i for i in range(len(self.C)) if abs(sl[i]) < 1e-8]
        rows = [self.C[i][0] for i in tight] + [[1] * self.m]; rhs = [self.C[i][1] for i in tight] + [Fr(self.r - 1)]
        # pick independent subset greedily (float rank), then solve exactly
        sel = []; cur = []
        for rw, b in zip(rows, rhs):
            if np.linalg.matrix_rank(np.array(cur + [rw], dtype=float)) > len(cur): cur.append(rw); sel.append((rw, b))
            if len(cur) == self.m: break
        if len(cur) < self.m: return None
        q = solve_exact([s[0] for s in sel], [s[1] for s in sel], self.m)
        if q is None: return None
        if sum(q) != self.r - 1: return None
        for rw, b in self.C:
            if sum(a * v for a, v in zip(rw, q) if a) > b: return None
        q1 = [Fr(0)] * self.n; q1[self.e] = Fr(1)
        for i, f in enumerate(self.Ep): q1[f] = q[i]
        q0 = [(self.p[f] - self.t * q1[f]) / (1 - self.t) for f in range(self.n)]
        return q0, q1
def avoids(q0, q1, X, e, r):
    for H in X:
        Hs = [j for j in range(len(q0)) if H >> j & 1]
        v = sum(q1[j] for j in Hs) if e in Hs else sum(q0[j] for j in Hs)
        if v >= r - 1: return False
    return True
def certify(R, n, r, X, p, nrng, nobj=60):
    frac = [e for e in range(n) if 0 < p[e] < 1]
    order = sorted(frac, key=lambda e: abs(p[e] - Fr(1, 2)))
    for e in order:
        S = Split(R, n, r, e, p)
        for _ in range(nobj):
            x = S.float_vertex(nrng.normal(size=S.m))
            if x is None: continue
            ex = S.exact_vertex(x)
            if ex and avoids(ex[0], ex[1], X, e, r): return e
    return None
if __name__ == '__main__':
    npairs, npts, seed, kind, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
    rng = random.Random(seed); nrng = np.random.default_rng(seed)
    n8, V8, _ = cert.vamos(); pool = []
    for L, E in seeds16.random_extensions(V8, 8, 300, rng, maxgen=4):
        if not (seeds16.is_paving(E, 9) and seeds16.is_paving(mops.dual(E, 9), 9)): continue
        s = mops.sbo(E, 9)
        if (mode == 'sbo' and s) or (mode == 'ctrl' and not s): pool.append((E, mops.circuit_hyperplanes(E, 9)))
    tot = dict(points=0, certified=0); done = 0; miss = []
    while done < npairs:
        M1, CH = rng.choice(pool); M2, lab = t_core.rand_M2(rng, 9, 4, kind, [q[0] for q in pool])
        if not M2: continue
        C = sorted(set(M1) & set(M2)); X = [H for H in CH if H in set(M2)]
        if len(C) < 12 or not X or not mops.sbo(M2, 9) or t_core.dimV(C, 9) < 6: continue
        R = cert.rank_table(M2, 9); done += 1
        for _ in range(npts):
            H = rng.choice(X); nb = [i for i, x in enumerate(C) if popc(x & H) == 3]
            w = [Fr(rng.randint(1, 9)) for _ in C]
            if nb and rng.random() < 0.8:
                for i in nb: w[i] *= rng.randint(5, 60)
            s = sum(w); lam = [x / s for x in w]
            p = [sum((lam[i] for i, x in enumerate(C) if x >> j & 1), Fr(0)) for j in range(9)]
            if any(sum(p[j] for j in range(9) if Hh >> j & 1) >= 3 for Hh in X): continue   # need int Q (strict caps)
            e = certify(R, 9, 4, X, p, nrng)
            tot['points'] += 1; tot['certified'] += e is not None
            if e is None: miss.append(dict(M1=M1, M2=M2, p=[str(x) for x in p]))
    tot.update(kind=kind, mode=mode); print(json.dumps(tot), flush=True)
    json.dump(miss[:30], open('logs16/dpx_miss_%s_%s_%d.json' % (mode, kind, seed), 'w'))
