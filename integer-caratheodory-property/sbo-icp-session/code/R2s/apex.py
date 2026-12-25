"""Exact apex analysis for class (a): M1 paving (big hyperplanes hyps), M2 = partition (blocks, caps).
Q = prod Delta(c_k,S_k) cap {x(E-H) >= 1 : H}.  For a random exact interior p, compute for every vertex v the exit
facet of the ray v->p (argmin s/D over the valid H-description) and record which vertices are good apexes
(exit at lattice distance 1).  Rules tested:
  PY   : some good apex exists
  ON0  : some good apex lies on a minimal-slack facet Phi0
  NB0  : (Phi0 a cut H0) some good apex v with |v - H0| = 1 (on the cut facet)"""
import sys, random, itertools
from fractions import Fraction as Fr
from lib9 import *

def build(n, hyps, blocks, caps, B1=None):
    B1 = B1 or paving_bases(n, len and sum(caps), hyps)
    B2 = partition_bases(blocks, caps, n)
    C, V = common(B1, B2, n)
    r = sum(caps)
    # valid inequalities: (name, coeff dict / function, rhs) as  g(x) >= 0 with g affine
    ineq = []
    for f in range(n):
        vals = {(c >> f) & 1 for c in C}
        if len(vals) == 2:
            ineq.append(('x%d>=0' % f, lambda x, f=f: x[f]))
            ineq.append(('x%d<=1' % f, lambda x, f=f: 1 - x[f]))
    for H in hyps:
        if any(all(pc(H & b) >= c for b, c in zip(blocks, caps)) for _ in [0]):
            ineq.append(('cut%d' % H, lambda x, H=H: sum(x[f] for f in range(n) if not (H >> f) & 1) - 1))
    return C, V, ineq

def exit_info(v, p, ineq):
    best = None
    for name, g in ineq:
        D = g(v)
        if D <= 0: continue
        ratio = Fr(g(p)) / D
        if best is None or ratio < best[0]: best = (ratio, [(name, D)])
        elif ratio == best[0]: best[1].append((name, D))
    return best

def rand_interior(V, rng, n):
    w = [Fr(rng.randint(1, 50)) for _ in V]; s = sum(w)
    return [sum(wi * v[f] for wi, v in zip(w, V)) / s for f in range(n)]

def analyse(n, C, V, ineq, p):
    slack = {name: g(p) for name, g in ineq}
    s0 = min(slack.values()); Phi0 = [nm for nm in slack if slack[nm] == s0]
    good = []
    for v in V:
        b = exit_info(v, p, ineq)
        if any(D == 1 for _, D in b[1]): good.append(v)
    gfun = dict(ineq)
    on0 = [v for v in good if any(gfun[nm](v) == 0 for nm in Phi0)]
    return {'PY': bool(good), 'ON0': bool(on0), 'ngood': len(good), 'nV': len(V), 'Phi0': Phi0}
