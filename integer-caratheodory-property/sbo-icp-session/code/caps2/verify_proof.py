"""Exact check of the hand proof of Lemmas A''' and B''' (caps2 report), on every type-configuration of a spec.
For each A''' configuration:
  * classify: exceptional  <=>  E = F = 0 and G = 1 and delta - b_{j0} <= 1   (E,F,G as in the report);
  * certificate: per-block lower bounds for sigma_j = p(S_j - x_j) + p(S_j - x'_j):
        (I)   b_j + mu' A_w + mu A_u + M A_R + mu C_w + mu' C_u         (used in every block, except:)
        (III) mu (B_w + B'_w + 2 C_w) + mu' (B_u + B'_u + 2 C_u)          (in block j0 when E=F=0, G=1)
    are summed and compared with 2 + (d-1) mu + (d'-1) mu' at (mu,mu') in {(0,0),(1,0),(0,1),(1/2,1/2)}
    (the bound is linear on each half of the triangle mu,mu'>=0, mu+mu'<=1 cut by mu=mu', M=max(mu,mu')),
    exact Fractions.  Certificate valid  =>  A''' holds for that configuration (Theorem in report).
  * z3: exact feasibility of the full A''' system (strict captures, interior, s>0).
For B''': certificate (I) in every block vs 2 + (d_w-1) mu + (d_u-1) mu', plus z3 on the full system.
usage: verify_proof.py spec [noz3]"""
import sys, time
from fractions import Fraction as Fr
from tc import *
import lps, lpsB
PTS = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(1, 2), Fr(1, 2))]

def boundI(v, mu, mup):
    G = lambda a, t: g(v, a, t); M = max(mu, mup); b = sum(G('B', t) for t in VT)
    return b + mup * G('A', 'w') + mu * G('A', 'u') + M * G('A', 'R') + mu * G('C', 'w') + mup * G('C', 'u')
def boundIII(v, mu, mup):
    G = lambda a, t: g(v, a, t)
    return mu * (G('B', 'w') + G('Bp', 'w') + 2 * G('C', 'w')) + mup * (G('B', 'u') + G('Bp', 'u') + 2 * G('C', 'u'))
def tot(cf, a, ts): return sum(g(v, a, t) for v in cf for t in ts)

def classifyA(cf):
    delta = tot(cf, 'B', VT)
    E = delta - tot(cf, 'Bp', ['w']) + tot(cf, 'A', ['u'])
    F = delta - tot(cf, 'B', ['u']) + tot(cf, 'A', ['w'])
    G = tot(cf, 'A', ['R'])
    j0 = None; exc = False
    if E == 0 and F == 0 and G == 1:
        j0 = [j for j, v in enumerate(cf) if g(v, 'A', 'R')][0]
        b0 = sum(g(cf[j0], 'B', t) for t in VT)
        exc = delta - b0 <= 1
    return E, F, G, j0, exc

def certA(cf):
    E, F, G, j0, exc = classifyA(cf)
    d = tot(cf, 'Bp', ['w']) + tot(cf, 'C', ['w']); dp = tot(cf, 'B', ['u']) + tot(cf, 'C', ['u'])
    worst = None
    for mu, mup in PTS:
        lb = sum(boundIII(v, mu, mup) if j == j0 else boundI(v, mu, mup) for j, v in enumerate(cf))
        diff = lb - (2 + (d - 1) * mu + (dp - 1) * mup)
        worst = diff if worst is None else min(worst, diff)
    return worst >= 0, exc, worst

def certB(cf):
    dw = tot(cf, 'Bp', ['w']) + tot(cf, 'C', ['w']); du = tot(cf, 'Bp', ['u']) + tot(cf, 'C', ['u'])
    return all(sum(boundI(v, mu, mup) for v in cf) - (2 + (dw - 1) * mu + (du - 1) * mup) >= 0 for mu, mup in PTS)

if __name__ == '__main__':
    spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
    usez3 = not (len(sys.argv) > 2 and sys.argv[2] == 'noz3')
    t0 = time.time()
    st = {}
    nlab = 0
    for cf in configs_A(spec):
        nlab += mult(spec, cf)
        ok, exc, worst = certA(cf)
        feas = lps.feasible(spec, cf, 'full')[0] if usez3 else None
        key = ('cert' if ok else 'nocert', 'exc' if exc else 'nonexc', {True: 'FEAS', False: 'infeas', None: '-'}[feas])
        st[key] = st.get(key, 0) + 1
        if (not ok and not exc) or (ok and feas): print('PROBLEM', cf, ok, exc, feas, worst, flush=True)
    stB = {}; nlabB = 0
    for cf in configs_B(spec):
        nlabB += mult(spec, cf)
        ok = certB(cf); feas = lpsB.feasB(spec, cf) if usez3 else None
        key = ('cert' if ok else 'nocert', {True: 'FEAS', False: 'infeas', None: '-'}[feas])
        stB[key] = stB.get(key, 0) + 1
        if not ok or feas: print('PROBLEM-B', cf, ok, feas, flush=True)
    print(sys.argv[1], 'A:', st, 'labelled', nlab, '| B:', stB, 'labelled', nlabB, '|', int(time.time() - t0), 's', flush=True)
