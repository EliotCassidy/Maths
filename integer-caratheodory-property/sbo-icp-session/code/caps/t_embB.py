"""Example B (sparse paving SBO, pairs, all-bad coordinate a1) embedded as the fibre y=y0 of an instance with an
extra (4:2) block: X = {x_B + y0} (+ optionally codewords in other fibres). Float LP split sampling (code/exist.py)."""
import sys, numpy as np
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code')
from lib13 import *
import splitlat as S, exist as EX
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
# blocks i=0..3: a_i = 2i, b_i = 2i+1 ; block 4 = {8,9,10,11} capacity 2
def tr(bits):  # bits[i]=1 means b_i
    return sum(1 << (2 * i + b) for i, b in enumerate(bits))
XB = [tr([1, 1, 1, 1])] + [tr([int(j == i) for j in range(4)]) for i in range(4)]
spec = [(2, 1)] * 4 + [(4, 2)]
y0 = (1 << 8) | (1 << 9)
for variant in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
    X = [x | y0 for x in XB]
    if variant >= 1:  # add extra codewords in other fibres, keeping distance >= 4
        cand = [m for m in Inst(spec, []).M2B if m not in X]
        rng.shuffle(cand)
        for m in cand:
            if len(X) >= 5 + 3 * variant: break
            if all(pc(m ^ x) >= 4 for x in X): X.append(m)
    inst = Inst(spec, X)
    n = inst.n
    B1 = sparse_bases(n, inst.r, X); B2 = inst.M2B
    print('variant', variant, 'X', X, 'fulldim', inst.fulldim(), 'SBO', sbo_bases(B1, n), flush=True)
    r1, r2 = S.ranks(B1, n), S.ranks(B2, n)
    V = np.array([[(v >> i) & 1 for i in range(n)] for v in inst.V], dtype=float)
    stats = {}
    for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 40):
        # points: near the fibre y0 (weight 1-eps on random fibre-y0 vertices) or generic
        f0 = [i for i, v in enumerate(inst.V) if v & 0xF00 == y0]
        eps = rng.choice([0.3, 0.1, 0.02])
        w = np.array([rng.random() * (1 - eps) / len(f0) if i in f0 else rng.random() * eps / (len(V) - len(f0)) for i in range(len(V))])
        p = (w[:, None] * V).sum(0) / w.sum()
        res = {}
        for e in range(n):
            ix = [EX.split_index(n, V, r1, r2, p, e, np.array([rng.gauss(0, 1) for _ in range(n)])) for _ in range(25)]
            res[e] = 1 in ix
        key = tuple(e for e in range(n) if not res[e])
        stats[key] = stats.get(key, 0) + 1
    print('elements with no good vertex found -> count:', stats, flush=True)
