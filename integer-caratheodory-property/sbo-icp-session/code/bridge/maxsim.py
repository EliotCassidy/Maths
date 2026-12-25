"""EXACT maxsim via z3 Optimize: maximise #split groups g with p uncovered (margin eps) by every good split join of g."""
import sys, time, json
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
import z3, zfast, ev
from fractions import Fraction as Fr
from famlib import candidate_ineqs
def maxsim(n, B1, B2, tmo=600, V=None, ineqs=None):
    if V is None:
        C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]; ineqs = candidate_ineqs(B1, B2, n)
    Q, fac, E, PYJ, stats = zfast.zdump(V, ineqs); d = Q.d
    G = ev.groups_of(V, n)
    Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); o = z3.Optimize(); o.set('timeout', tmo * 1000)
    lin = lambda a: z3.Sum([a[i] * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    o.add(eps > 0)
    for F, (a, b) in fac: o.add(lin(a) <= b - eps)
    fl = []
    for gi, g in enumerate(G):
        f = z3.Bool('f%d' % gi); fl.append(f)
        if stats[g[0]][1] == 0: o.add(z3.Not(f)); continue
        for H, ph in E[g[0]]: o.add(z3.Implies(f, z3.Or([lin(a) >= b + eps for a, b in H])))
    h = o.maximize(z3.Sum([z3.If(f, 1, 0) for f in fl]))
    r = o.check()
    out = dict(d=d, nV=len(V), ngroups=len(G), res=str(r))
    if r == z3.sat:
        m = o.model(); out['maxsim'] = sum(1 for f in fl if z3.is_true(m.eval(f, model_completion=True)))
        out['set'] = [gi for gi, f in enumerate(fl) if z3.is_true(m.eval(f, model_completion=True))]
        out['x'] = [str(c) for c in Q.ch.from_chart([Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv])]
    return out
if __name__ == '__main__':
    import ex
    for k in sys.argv[1:]:
        n, B1, B2 = ex.ALL[k](); t = time.time(); r = maxsim(n, B1, B2); r['time'] = round(time.time() - t, 1); print(k, json.dumps(r), flush=True)
