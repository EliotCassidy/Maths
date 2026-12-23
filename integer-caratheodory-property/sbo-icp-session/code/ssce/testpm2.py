"""random pairs of graphic matroids (and random paving), common-base polytope faces: is every chart image 0/±1-closed?"""
import random, itertools, sys
from chart import *
from gx import Poly, bits
R = random.Random(int(sys.argv[1])); trials = int(sys.argv[2])
def forest_bases(edges, nv, r):
    out = []
    for S in itertools.combinations(range(len(edges)), r):
        par = list(range(nv))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        ok = True
        for i in S:
            a, b = f(edges[i][0]), f(edges[i][1])
            if a == b: ok = False; break
            par[a] = b
        if ok: out.append(sum(1 << i for i in S))
    return out
tot = 0; notc = 0; maxd = 0
for t in range(trials):
    nv = R.choice([4, 5]); m = R.randint(nv + 2, 9); r = nv - 1
    G1 = [(R.randrange(nv), R.randrange(nv)) for _ in range(m)]; G2 = [(R.randrange(nv), R.randrange(nv)) for _ in range(m)]
    B1 = forest_bases(G1, nv, r); B2 = forest_bases(G2, nv, r)
    C = sorted(set(B1) & set(B2))
    if len(C) < 4: continue
    V = [vec(b, m) for b in C]
    W, J = project(V); Wq = Poly(W)
    for fm in Wq.faces():
        F = [Wq.pts[i] for i in bits(fm)]
        if len(F) <= 3: continue
        Fp, _ = project(F)
        if len(Fp[0]) < 3: continue
        ok, bad = pm1_closed(Fp); tot += 1; maxd = max(maxd, len(Fp[0]))
        if not ok:
            notc += 1
            if notc <= 3: print('NOT closed: dim', len(Fp[0]), 'V', Fp, 'extra', bad[:3], flush=True)
print('faces', tot, 'not closed', notc, 'max dim', maxd)
