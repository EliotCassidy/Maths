"""exact per-coordinate status at a rational point"""
from fractions import Fraction as Fr
from gx import *
def rationalize(p, den=1000):
    return [Fr(x).limit_denominator(den) for x in p]
def in_relint(V, p):
    eqs, ineqs, Q = interior_conditions(V)
    return all(sum(a*b for a, b in zip(w, p)) + c == 0 for w, c in eqs) and all(sum(a*b for a, b in zip(w, p)) + c > 0 for w, c in ineqs)
_cache = {}
def status(V, p, es=None):
    key = tuple(V); d = len(V[0]); res = {}
    for e in (es if es is not None else range(d)):
        if not (0 < p[e] < 1): res[e] = '-'; continue
        if (key, e) not in _cache: _cache[(key, e)] = joins_at(V, e)
        cont = [j.index for j in _cache[(key, e)] if j.contains(p)]
        res[e] = ('G' if 1 in cont else 'B') if cont else '0'
        res[e] = (res[e], sorted(cont))
    return res
