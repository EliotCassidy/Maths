"""Exact enumeration of all vertices of D^P_e(p) (P = B(N)) for a given rational p, via the full-dim split joins of P
containing p (p generic) -- small instances only.  lib: vertices(n, B2, p) -> {e: [(q0,q1,G0ids,G1ids)]}"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from famlib import candidate_ineqs
import ssc, avx
def vertices(n, B2, p):
    VP = [tuple((x >> j) & 1 for j in range(n)) for x in sorted(B2)]
    Q, fac, E = ssc.zconn(VP, candidate_ineqs(B2, B2, n), [], n)
    y = Q.ch.to_chart([Fr(c) for c in p]); d = Q.d; Y = Q.Y; out = {}
    for e, joins in E.items():
        L = []
        for J in joins:
            if not all(sum(a[i] * y[i] for i in range(d)) <= b for a, b in J['H']): continue
            g0, D0 = avx.indep_dirs(Y, J['g0'], d); g1, D1 = avx.indep_dirs(Y, J['g1'], d)
            cols = D0 + D1 + [[Fr(a - b) for a, b in zip(Y[g1], Y[g0])]]
            Mi = avx.inv([[cols[k][i] for k in range(d)] for i in range(d)])
            co = [sum(Mi[k][i] * (y[i] - Y[g0][i]) for i in range(d)) for k in range(d)]
            s = co[-1]; a0 = [(1 - s) * Y[g0][i] + sum(co[k] * D0[k][i] for k in range(len(D0))) for i in range(d)]
            q0c = [c / (1 - s) for c in a0]; q1c = [(y[i] - a0[i]) / s for i in range(d)]
            q0 = Q.ch.from_chart(q0c); q1 = Q.ch.from_chart(q1c)
            if (tuple(q0), tuple(q1)) not in [(tuple(a), tuple(b)) for a, b, _, _ in L]:
                L.append((q0, q1, [sorted(B2)[i] for i in J['g0']], [sorted(B2)[i] for i in J['g1']]))
        out[e] = L
    return out
