"""interval tools: set of c such that p0 + c*dirv in relint of a join (affine conditions)"""
from fractions import Fraction as Fr
from itertools import product
def interval(eqs, ineqs, p0, dv):
    """returns None (empty) or (lo, hi, kind) where kind 'open' interval (lo,hi) (lo/hi may be None=inf) or 'pt'"""
    lo = None; hi = None; pt = None
    for w, c in eqs:
        a = sum(x*y for x, y in zip(w, dv)); b = sum(x*y for x, y in zip(w, p0)) + c
        if a == 0:
            if b != 0: return None
        else:
            v = -b / a
            if pt is not None and pt != v: return None
            pt = v
    for w, c in ineqs:
        a = sum(x*y for x, y in zip(w, dv)); b = sum(x*y for x, y in zip(w, p0)) + c
        # a c + b > 0
        if a == 0:
            if b <= 0: return None
        elif a > 0:
            v = -b / a; lo = v if lo is None else max(lo, v)
        else:
            v = -b / a; hi = v if hi is None else min(hi, v)
    if lo is not None and hi is not None and lo >= hi: return None
    if pt is not None:
        if (lo is not None and pt <= lo) or (hi is not None and pt >= hi): return None
        return (pt, pt, 'pt')
    return (lo, hi, 'open')

def in_iv(x, iv):
    a, b, k = iv
    if k == 'pt': return x == a
    return (a is None or x > a) and (b is None or x < b)

def uncovered(dom, ivs):
    """dom = (lo,hi,'open'); return sorted list of test points in dom not covered by any iv (exact).
    Test points: all breakpoints in dom and midpoints between consecutive ones; complete for unions of intervals."""
    lo, hi, _ = dom
    bp = set()
    for a, b, k in ivs:
        for x in (a, b):
            if x is not None and lo < x < hi: bp.add(x)
    bp = sorted(bp); pts = [lo] + bp + [hi]
    test = list(bp) + [(pts[i] + pts[i+1]) / 2 for i in range(len(pts) - 1)]
    return sorted(x for x in test if not any(in_iv(x, iv) for iv in ivs))
