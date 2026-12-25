"""EXACT decision: is there p in int conv V (V full-dim in {0,1}^d) such that every coordinate e fails,
i.e. p lies in no closed good (index-1) full-dimensional join at e?  By ssproof Prop. 4 (closedness) this is
equivalent to the existence of a Lemma SS counterexample point (for cube-coordinate splits) in Q.
Bad region of e is open, so we may also require p in the open interior of some bad full-dim join (hint)."""
import z3, sys, time
from fractions import Fraction as Fr
from gx import *
def lin(w, c, X):
    terms = [z3.RealVal(str(a)) * X[i] for i, a in enumerate(w) if a != 0]
    return (z3.Sum(terms) if terms else z3.RealVal(0)) + z3.RealVal(str(c))
def all_fail(V, es=None, timeout=600000, hint=True):
    d = len(V[0]); X = [z3.Real('p%d' % i) for i in range(d)]
    s = z3.Solver(); s.set('timeout', timeout)
    eqs, ineqs, Q = interior_conditions(V); k = Q.k
    s.add(z3.And([lin(w, c, X) == 0 for w, c in eqs] + [lin(w, c, X) > 0 for w, c in ineqs]))
    info = {}
    for e in (es if es is not None else range(d)):
        J = joins_at(V, e, want='full')
        good = [j for j in J if j.index == 1]; bad = [j for j in J if j.index > 1]
        info[e] = (len(good), len(bad))
        if not bad: return 'unsat-trivial', None, info    # e never fails
        for j in good:   # p outside closed join: some facet inequality strictly violated
            s.add(z3.Or([lin(w, c, X) < 0 for w, c in j.ineqs]))
        if hint: s.add(z3.Or([z3.And([lin(w, c, X) > 0 for w, c in j.ineqs]) for j in bad]))
    r = s.check()
    if r == z3.sat:
        m = s.model(); return 'sat', [Fr(str(m.eval(x, model_completion=True).as_fraction())) for x in X], info
    return str(r), None, info
if __name__ == '__main__':
    d = int(sys.argv[1])
    for m in map(int, sys.argv[2:]):
        V = [tuple((x >> j) & 1 for j in range(d)) for x in range(1 << d) if m >> x & 1]
        t = time.time(); r, p, info = all_fail(V)
        print(m, len(V), r, p and [str(x) for x in p], info, '%.1fs' % (time.time() - t), flush=True)
