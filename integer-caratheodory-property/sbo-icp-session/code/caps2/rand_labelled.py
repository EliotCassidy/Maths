"""Independent sanity check on labelled configurations (no type reduction, no use of the proof's case split):
random relevant spec instances, random x, x', w, u satisfying the A''' hypotheses (resp. x, x0, w, u for B'''),
float LP  min  s_x + s_x' - (d-1) mu - (d'-1) mu'  over p in prod Delta (closed), mu <= terms of w, mu' <= terms of u.
The proof says the minimum is >= 0 (A''': unless the configuration is exceptional).  usage: rand_labelled.py spec N seed"""
import sys, random
import numpy as np
from scipy.optimize import linprog
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
N = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
blocks = []; n = 0
for s, c in spec: blocks.append(list(range(n, n + s))); n += s
def rbase(): return frozenset(e for (s, c), b in zip(spec, blocks) for e in rng.sample(b, c))
def rdisj(w):
    return frozenset(e for (s, c), b in zip(spec, blocks) for e in rng.sample([f for f in b if f not in w], c))
def lpmin(x, xp, w, u, dw, du):
    # vars p_0..p_{n-1}, mu, mup ; objective sum_{e not in x} p + sum_{e not in xp} p - 2 - (dw-1)mu - (du-1)mup
    c = [(e not in x) + (e not in xp) for e in range(n)] + [-(dw - 1), -(du - 1)]
    A = []; b = []
    for e in range(n):
        r = [0.0] * (n + 2); r[n] = 1.0
        if e in w: r[e] = -1.0; A.append(r); b.append(0.0)
        else: r[e] = 1.0; A.append(r); b.append(1.0)
        r = [0.0] * (n + 2); r[n + 1] = 1.0
        if e in u: r[e] = -1.0; A.append(r); b.append(0.0)
        else: r[e] = 1.0; A.append(r); b.append(1.0)
    Aeq = [[1.0 if e in bl else 0.0 for e in range(n)] + [0, 0] for bl in blocks]; beq = [cc for s, cc in spec]
    res = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(0, 1)] * n + [(0, None)] * 2, method='highs')
    return res.fun - 2
tA = tB = 0; worstA = worstB = 9
while tA < N or tB < N:
    x = rbase(); xp = rbase(); w = rbase(); u = rdisj(w)
    if tA < N and len(x ^ xp) >= 4 and len(w - x) >= 3 and len(u - xp) >= 3 and w != xp and u != x:
        A = x & xp; B = x - xp
        # exceptional?  E=F=0, |A|=1, A&(w|u)=0, delta - b_{j0} <= 1
        E = len(B) - len((xp - x) & w) + len(A & u); F = len(B) - len(B & u) + len(A & w); G = len(A - w - u)
        exc = False
        if E == 0 and F == 0 and G == 1:
            a = next(iter(A)); j0 = [j for j, bl in enumerate(blocks) if a in bl][0]
            exc = len(B) - len(B & set(blocks[j0])) <= 1
        if not exc:
            v = lpmin(x, xp, w, u, len(w - x), len(u - xp)); worstA = min(worstA, v); tA += 1
    # B''': x0, w = x0 - f + g
    x0 = rbase(); j = rng.randrange(len(spec))
    f = rng.choice([e for e in blocks[j] if e in x0]); gg = rng.choice([e for e in blocks[j] if e not in x0])
    w = (x0 - {f}) | {gg}; u = rdisj(w); x = rbase()
    if tB < N and len(x ^ x0) >= 4 and len(w - x) >= 3 and len(u - x) >= 3 and u != x0:
        # s_x + s_x0 >= (d_w-1)mu + (d_u-1)mu'
        v = lpmin(x, x0, w, u, len(w - x), len(u - x)); worstB = min(worstB, v); tB += 1
print(sys.argv[1], 'A samples', tA, 'min', round(worstA, 9), '| B samples', tB, 'min', round(worstB, 9), flush=True)
