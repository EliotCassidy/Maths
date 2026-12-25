"""Farkas certificates for abstract Lemma A''' configurations (float LP, for insight only).
maximize eps s.t. capture constraints s_x + eps <= (d-1)t (t terms of w), s_x' + eps <= (d'-1)t' (terms of u),
block sums, eps <= p_e <= 1-eps, s_x >= eps, s_x' >= eps.  Print dual multipliers of the binding constraints."""
import sys, itertools, numpy as np
from scipy.optimize import linprog
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
inst = Inst(spec, []); B = inst.M2B; n = inst.n
blk = {e: j for j, b in enumerate(inst.blocks) for e in range(n) if b >> e & 1}
def name(e, x, xp, w, u):
    t = ('A' if x >> e & 1 and xp >> e & 1 else 'B' if x >> e & 1 else "B'" if xp >> e & 1 else 'C')
    t += ('w' if w >> e & 1 else 'u' if u >> e & 1 else 'r')
    return '%d:%s%d' % (e, t, blk[e])
def lp(x, xp, w, u):
    N = n + 1  # p_0..p_{n-1}, eps
    A = []; b = []; lab = []
    def row(coef, const, label):  # coef.p + c_eps*eps <= const
        A.append(coef); b.append(const); lab.append(label)
    def slackrow(xx):  # s_xx = sum_{e not in xx} p_e - 1 -> coefficients
        return [1.0 if not xx >> e & 1 else 0.0 for e in range(n)], -1.0
    for (cw, xx, v) in (('w', x, w), ('u', xp, u)):
        d = pc(v & ~xx); sc, s0 = slackrow(xx)
        for e in range(n):
            # term t = p_e (e in v) or 1-p_e
            c = sc[:]
            if v >> e & 1: c[e] -= (d - 1); const = -s0
            else: c[e] += (d - 1); const = (d - 1) - s0
            row(c + [1.0], const, 'cap_%s(t=%s)' % (cw, name(e, x, xp, w, u)))
        row([-z for z in sc] + [1.0], s0, 'slackpos_%s' % cw)
    for e in range(n):
        row([-1.0 if i == e else 0 for i in range(n)] + [1.0], 0, 'p>0 %s' % name(e, x, xp, w, u))
        row([1.0 if i == e else 0 for i in range(n)] + [1.0], 1, 'p<1 %s' % name(e, x, xp, w, u))
    Aeq = [[1.0 if blk[e] == j else 0 for e in range(n)] + [0] for j in range(len(spec))]; beq = [c for s, c in spec]
    res = linprog([0] * n + [-1.0], A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(None, None)] * N, method='highs')
    return res, lab
x = B[0]; shown = 0
for xp in B:
    if pc(x ^ xp) < 4: continue
    for w in B:
        if w in (x, xp) or pc(w & ~x) < 3: continue
        for u in B:
            if u & w or u in (x, xp) or pc(u & ~xp) < 3: continue
            A_ = x & xp; R_ = inst.E & ~(w | u); de = pc(x & ~xp); a_ = pc(w & xp & ~x); b_ = pc(u & x & ~xp)
            if max(0, a_ - 1 - pc(A_ & u)) + max(0, b_ - 1 - pc(A_ & w)) <= pc(A_ & R_) + de - 2: continue
            res, lab = lp(x, xp, w, u)
            eps = -res.fun
            duals = res.ineqlin.marginals
            used = [(round(-m, 4), l) for m, l in zip(duals, lab) if abs(m) > 1e-9]
            print('eps*=%.4f' % eps, 'x', name.__name__ and [name(e, x, xp, w, u) for e in range(n)])
            for m, l in sorted(used, reverse=True): print('   ', m, l)
            shown += 1
            if shown >= int(sys.argv[2]): sys.exit()
