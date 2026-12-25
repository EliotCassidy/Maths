import z3
from tc import *
from lps import classvars
def systemB(spec, cf, mode='full', kap=None, lam=None):
    P = classvars(spec, cf); mu, mup = z3.Reals('mu mup'); C = []
    dw = sum(g(v, 'Bp', 'w') + g(v, 'C', 'w') for v in cf)
    du = sum(g(v, 'Bp', 'u') + g(v, 'C', 'u') for v in cf)
    for j, ((s, c), v) in enumerate(zip(spec, cf)):
        C.append(z3.Sum([v[IDX[t]] * P[(j, t)] for t in TYPES if (j, t) in P]) == c)
    for (j, t), q in P.items():
        C += [q > 0, q < 1] if mode == 'full' else [q >= 0, q <= 1]
        C.append(mu <= (q if t[1] == 'w' else 1 - q)); C.append(mup <= (q if t[1] == 'u' else 1 - q))
    slack = lambda xs: z3.Sum([cf[j][IDX[t]] * q for (j, t), q in P.items() if t[0] not in xs]) - 1
    sx = slack(('A', 'B')); sx0 = slack(('A', 'Bp'))
    if mode == 'full':
        C += [sx0 > 0, sx0 <= sx, sx < (dw - 1) * mu, sx < (du - 1) * mup]
    else:  # relaxation: (1-kap) sx + kap sx0 < lam (dw-1) mu + (1-lam)(du-1) mup
        C += [mu >= 0, mup >= 0, (1 - kap) * sx + kap * sx0 < lam * (dw - 1) * mu + (1 - lam) * (du - 1) * mup]
    return C
def feasB(spec, cf, **kw):
    S = z3.Solver(); S.add(systemB(spec, cf, **kw)); return S.check() == z3.sat
