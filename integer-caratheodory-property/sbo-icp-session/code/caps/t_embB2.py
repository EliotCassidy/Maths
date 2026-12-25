import sys, numpy as np
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code')
from lib13 import *
import splitlat as S, exist as EX
rng = random.Random(1)
def tr(bits): return sum(1 << (2 * i + b) for i, b in enumerate(bits))
XB = [tr([1, 1, 1, 1])] + [tr([int(j == i) for j in range(4)]) for i in range(4)]
pa = [37/77, 40/77, 4/7, 43/77]
pB = []
for a in pa: pB += [a, 1 - a]
def run(spec, X, p, label):
    inst = Inst(spec, X); n = inst.n
    B1 = sparse_bases(n, inst.r, X); r1, r2 = S.ranks(B1, n), S.ranks(inst.M2B, n)
    V = np.array([[(v >> i) & 1 for i in range(n)] for v in inst.V], dtype=float)
    out = {}
    for e in range(n):
        ix = [EX.split_index(n, V, r1, r2, np.array(p), e, np.array([rng.gauss(0, 1) for _ in range(n)])) for _ in range(60)]
        out[e] = sorted(set(map(str, ix)))
    print(label, out, flush=True)
run([(2, 1)] * 4, XB, pB, 'B alone')
y0 = (1 << 8) | (1 << 9)
for eps in [0.2, 0.05, 0.01]:
    yb = [(1 - eps) + eps / 2] * 2 + [eps / 2] * 2
    run([(2, 1)] * 4 + [(4, 2)], [x | y0 for x in XB], pB + yb, 'embedded eps=%g' % eps)
