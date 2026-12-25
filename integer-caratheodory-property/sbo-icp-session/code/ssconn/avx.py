"""EXACT point-free test of Conjecture AV-closed on Q = conv(B(N) \\ X):
  every p in Q lies in a closed full-dimensional split join J = conv(G0 u G1) of the MATROID polytope P = B(N)
  (at some e) whose decomposition p = (1-p_e) q0 + p_e q1 satisfies the closed caps q0(H) <= r-1 (e not in H),
  q1(H) <= r-1 (e in H).
On J, a0 = (1-p_e) q0 and a1 = p_e q1 are linear in p, so each condition is a linear inequality on J (exact Fractions).
z3: is there an open set of int Q avoiding all these closed regions?  unsat <=> AV-closed holds at every p in Q.
Also reports, for the record, whether the D^P vertex can be tight on two caps of one side (double-tight).
lib: run(n, B2, X, tmo) -> dict"""
import sys, os, json, time, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
from fractions import Fraction as Fr
from famlib import FastPoly, candidate_ineqs
import ssc
def popc(x): return bin(x).count('1')
def inv(M):
    m = len(M); A = [list(map(Fr, row)) + [Fr(int(i == j)) for j in range(m)] for i, row in enumerate(M)]
    for c in range(m):
        p = next(i for i in range(c, m) if A[i][c] != 0); A[c], A[p] = A[p], A[c]; iv = 1 / A[c][c]; A[c] = [x * iv for x in A[c]]
        for i in range(m):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [row[m:] for row in A]
def indep_dirs(Y, vid, d):
    g = vid[0]; D = []
    for v in vid[1:]:
        w = [Fr(a - b) for a, b in zip(Y[v], Y[g])]
        if rank(D + [w]) > len(D): D.append(w)
    return g, D
def rank(R):
    R = [r[:] for r in R]; rk = 0; m = len(R[0]) if R else 0
    for c in range(m):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(len(R)):
            if i != rk and R[i][c] != 0:
                f = R[i][c] / R[rk][c]; R[i] = [a - f * b for a, b in zip(R[i], R[rk])]
        rk += 1
    return rk
def run(n, B2, X, tmo=600, per_e=False):
    t0 = time.time(); r = popc(B2[0])
    VP = [tuple((x >> j) & 1 for j in range(n)) for x in sorted(B2)]
    Qz, facP, E = ssc.zconn(VP, candidate_ineqs(B2, B2, n), [], n)
    ch = Qz.ch; d = Qz.d; Y = Qz.Y; v0 = ch.v0; Bm = ch.B
    def func(c):   # c.x as (vector over y, constant)
        return [sum(c[j] * Bm[k][j] for j in range(n)) for k in range(d)], sum(c[j] * v0[j] for j in range(n))
    Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver(); s.set('timeout', int(tmo * 1000))
    lin = lambda a: z3.Sum([z3.RealVal(a[i]) * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    s.add(eps > 0)
    for F, (a, b) in facP: s.add(lin(a) <= b - eps)
    capf = []
    for H in X:
        a, c0 = func([H >> j & 1 for j in range(n)]); s.add(lin(a) + c0 <= r - 1 - eps); capf.append((H, a, c0))
    nj = 0; dbl = 0; perE = {}
    base = list(s.assertions())
    for e, joins in E.items():
        if per_e:
            se = z3.Solver(); se.set('timeout', int(tmo * 1000)); se.add(*base)
        ae, ce = func([int(j == e) for j in range(n)])           # p_e = ae.y + ce
        for J in joins:
            g0, D0 = indep_dirs(Y, J['g0'], d); g1, D1 = indep_dirs(Y, J['g1'], d)
            cols = D0 + D1 + [[Fr(a - b) for a, b in zip(Y[g1], Y[g0])]]
            if len(cols) != d: raise RuntimeError('join dim')
            Mi = inv([[cols[k][i] for k in range(d)] for i in range(d)])   # coeffs = Mi (y - Y[g0])
            # a0(y) in chart (scaled point (1-s) q0) = (1-s) Y[g0] + sum alpha_i D0_i, s = p_e
            # write everything as affine functions of y: coeff_k(y) = Mi[k].(y - Yg0)
            def coeff(k): return [Mi[k][i] for i in range(d)], -sum(Mi[k][i] * Y[g0][i] for i in range(d))
            ors = [lin(a) >= b + eps for a, b in J['H']]
            for H, aH, cH in capf:
                if H >> e & 1:   # side 1: a1 = y - a0 ; condition x(H)(q1) p_e <= (r-1) p_e, x(H)(a1-scaled) = aH.a1 + cH*p_e
                    pass
                # a0 chart point: A0(y) = (1 - pe) Yg0 + sum_i alpha_i D0_i ; x(H) at scaled point: aH.A0 + cH (1-pe)
                # build linear form L(y) = aH.A0(y) + cH (1 - pe(y)) as (vector, const)
                vec = [Fr(0)] * d; cst = Fr(0)
                # (1-pe) * (aH.Yg0 + cH)
                k0 = sum(aH[i] * Y[g0][i] for i in range(d)) + cH
                vec = [vec[i] - ae[i] * k0 for i in range(d)]; cst += (1 - ce) * k0
                for i, Dv in enumerate(D0):
                    cv, cc = coeff(i); w = sum(aH[k] * Dv[k] for k in range(d))
                    vec = [vec[k] + w * cv[k] for k in range(d)]; cst += w * cc
                if not H >> e & 1:   # (1-pe) q0(H) <= (r-1)(1-pe)
                    lhs_v = [vec[k] + (r - 1) * ae[k] for k in range(d)]; lhs_c = cst - (r - 1) * (1 - ce)
                else:                # pe q1(H) = p(H) - (1-pe) q0(H) <= (r-1) pe
                    lhs_v = [aH[k] - vec[k] - (r - 1) * ae[k] for k in range(d)]; lhs_c = cH - cst - (r - 1) * ce
                ors.append(lin(lhs_v) + lhs_c >= eps)
            s.add(z3.Or(ors)); nj += 1
            if per_e: se.add(z3.Or(ors))
        if per_e and joins: perE[e] = str(se.check())
    res = s.check(); out = dict(d=d, joinsP=nj, AVclosed=str(res), time=round(time.time() - t0, 2))
    if per_e: out['per_e'] = perE
    if res == z3.sat:
        m = s.model(); y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv]
        out['witness'] = [str(c) for c in ch.from_chart(y)]
    return out
if __name__ == '__main__':
    import itertools
    def mk(s): return sum(1 << i for i in s)
    T = [mk(s) for s in ([0, 2, 5], [0, 4, 3], [2, 4, 1], [5, 3, 1])]
    B2 = [mk([a, b, c]) for a in (0, 1) for b in (2, 3) for c in (4, 5)]
    print('K4 control', run(6, B2, T))
    # Theorem SC tiny case: octahedron, one cap
    B2 = [mk(c) for c in itertools.combinations(range(4), 2)]
    print('octahedron 1 cap', run(4, B2, [mk([0, 1])]))
