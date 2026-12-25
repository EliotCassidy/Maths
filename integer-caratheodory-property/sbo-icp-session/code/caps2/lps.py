import z3
from tc import *

def classvars(spec, cf, pref='p'):
    P = {}
    for j, v in enumerate(cf):
        for t in TYPES:
            if v[IDX[t]]: P[(j, t)] = z3.Real('%s_%d_%s%s' % (pref, j, t[0], t[1]))
    return P

def system(spec, cf, mode='full', closed=False):
    """mode 'full': the A''' system (strict captures, int box, s>0).
       mode 'sum' : closed box, mu,mu' <= terms, s_x+s_x' < (d-1)mu+(d'-1)mu' (sum relaxation)."""
    P = classvars(spec, cf); mu, mup = z3.Reals('mu mup')
    C = []
    d = sum(g(v, 'Bp', 'w') + g(v, 'C', 'w') for v in cf)
    dp = sum(g(v, 'B', 'u') + g(v, 'C', 'u') for v in cf)
    for j, ((s, c), v) in enumerate(zip(spec, cf)):
        C.append(z3.Sum([v[IDX[t]] * P[(j, t)] for t in TYPES if (j, t) in P]) == c)
    for (j, t), q in P.items():
        if mode == 'full' and not closed: C += [q > 0, q < 1]
        else: C += [q >= 0, q <= 1]
        C.append(mu <= (q if t[1] == 'w' else 1 - q))
        C.append(mup <= (q if t[1] == 'u' else 1 - q))
    def slack(xs):  # p(E - x) - 1 where xs = set of X-types in x
        return z3.Sum([cf[j][IDX[t]] * q for (j, t), q in P.items() if t[0] not in xs]) - 1
    sx = slack(('A', 'B')); sxp = slack(('A', 'Bp'))
    if mode == 'full':
        C += [sx > 0, sxp > 0, sx < (d - 1) * mu, sxp < (dp - 1) * mup]
    else:
        C += [mu >= 0, mup >= 0, sx + sxp < (d - 1) * mu + (dp - 1) * mup]
    return C, P, (mu, mup)

def feasible(spec, cf, mode='full'):
    S = z3.Solver(); C, P, M = system(spec, cf, mode); S.add(C)
    r = S.check()
    if r == z3.sat:
        m = S.model()
        return True, {k: m.eval(v) for k, v in P.items()}, [m.eval(x) for x in M]
    return False, None, None
