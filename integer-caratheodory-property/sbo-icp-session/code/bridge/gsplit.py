"""Generalised (Minkowski) splits S_t(r) = {(b0,b1) in R x R : (1-t)b0 + t b1 = r} of a lattice 0/1 polytope R.
EXACT: integer faces/indices (gs.cpp), z3 over Q.  allbad(V, ineqs, t): is there an open set of r in int R where every
full-dimensional vertex pair of S_t(r) has index > 1 ?"""
import sys, subprocess, os
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from fractions import Fraction as Fr
import z3
from famlib import FastPoly, candidate_ineqs
HERE = os.path.dirname(os.path.abspath(__file__))
def pairs(V, ineqs):
    Q = FastPoly(V, ineqs); n = len(V[0]); d = Q.d; fac = list(Q.fac.items())
    lines = ['%d %d %d' % (n, d, len(V))]
    for v, y in zip(Q.V, Q.Y): lines.append(' '.join(map(str, v)) + ' ' + ' '.join(map(str, y)))
    lines.append(str(len(fac)))
    for F, (a, b) in fac: lines.append(' '.join(map(str, a)) + ' %d' % b)
    out = subprocess.run([os.path.join(HERE, 'gs')], input='\n'.join(lines) + '\n', capture_output=True, text=True).stdout.split('\n')
    P = []; hdr = []
    for L in out:
        if L.startswith('G '):
            a, b, c = L[2:].split(':'); P.append((int(a), list(map(int, b.split())), list(map(int, c.split()))))
        elif L.startswith('#'): hdr.append(L)
    return Q, fac, P, hdr
def solve_lin(M, b):
    """solve x M = b (M square list of lists of Fr) -> x"""
    d = len(M); A = [[M[j][i] for j in range(d)] + [b[i]] for i in range(d)]  # M^T x = b
    for c in range(d):
        p = next(i for i in range(c, d) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        for i in range(d):
            if i != c and A[i][c] != 0:
                f = A[i][c] / A[c][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [A[i][d] / A[i][i] for i in range(d)]
def affine_maps(Q, B0, B1, t):
    """b0(r), b1(r) as affine maps r -> (const vec, matrix) in chart coords"""
    Y = [[Fr(c) for c in y] for y in Q.Y]; d = Q.d
    def basis(B):
        g = B[0]; rows = []
        import numpy as np
        for i in B[1:]:
            v = [Y[i][k] - Y[g][k] for k in range(d)]
            if np.linalg.matrix_rank([[float(x) for x in r] for r in rows + [v]]) > len(rows): rows.append(v)
        return g, rows
    g0, U0 = basis(B0); g1, U1 = basis(B1); M = U0 + U1; k0 = len(U0)
    h = [(1 - t) * Y[g0][k] + t * Y[g1][k] for k in range(d)]
    # c(r) = (r - h) M^{-1}; columns of M^{-1} via solving e_k
    Minv_rows = [solve_lin(M, [Fr(int(i == k)) for i in range(d)]) for k in range(d)]  # row k: e_k M^{-1}
    # b0 = g0 + (c0 . U0)/(1-t), c0 = c[:k0]; as function of r: c_j = sum_k (r_k - h_k) Minv[k][j]
    def mk(g, U, off, s):
        A = [[Fr(0)] * d for _ in range(d)]   # b[m] = const[m] + sum_k A[m][k] r_k
        for j, u in enumerate(U):
            for k in range(d):
                coef = Minv_rows[k][off + j] / s
                if coef:
                    for m in range(d): A[m][k] += coef * u[m]
        const = [Y[g][m] - sum(A[m][k] * h[k] for k in range(d)) for m in range(d)]
        return const, A
    return mk(g0, U0, 0, 1 - t), mk(g1, U1, k0, t)
def allbad(Q, fac, P, t, tmo=600, extra=None):
    d = Q.d; r = [z3.Real('r%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver(); s.set('timeout', tmo * 1000)
    lin = lambda a: z3.Sum([a[i] * r[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    s.add(eps > 0)
    for F, (a, b) in fac: s.add(lin(a) <= b - eps)
    if extra: extra(s, r)
    ng = 0
    for ix, B0, B1 in P:
        if ix != 1: continue
        ng += 1; ors = []
        for (c, A), B in (affine_maps(Q, B0, B1, t)[0], B0), (affine_maps(Q, B0, B1, t)[1], B1):
            Bs = set(B)
            for F, (a, b) in fac:
                if Bs <= F: continue
                # a . (c + A r) >= b + eps
                const = sum(a[m] * c[m] for m in range(d)); co = [sum(a[m] * A[m][k] for m in range(d)) for k in range(d)]
                ors.append(z3.Sum([z3.RealVal(co[k]) * r[k] for k in range(d) if co[k]] + [z3.RealVal(const)]) >= b + eps)
        s.add(z3.Or(ors))
    res = s.check()
    if res == z3.sat:
        m = s.model(); y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in r]
        return 'sat', y, ng
    return str(res), None, ng
if __name__ == '__main__':
    import ex, time
    k = sys.argv[1]; ts = [Fr(x) for x in sys.argv[2].split(',')]
    import seeds
    n, B1, B2 = seeds.rainbow(int(k[3:])) if k.startswith('rb:') else ex.ALL[k](); C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    t0 = time.time(); Q, fac, P, hdr = pairs(V, candidate_ineqs(B1, B2, n)); print(k, hdr, len(P), round(time.time() - t0, 1), flush=True)
    for t in ts:
        t0 = time.time(); res, y, ng = allbad(Q, fac, P, t)
        print(k, 't=', t, res, [str(c) for c in Q.ch.from_chart(y)] if y else None, 'goodpairs', ng, round(time.time() - t0, 1), flush=True)
