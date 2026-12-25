import random, itertools, sys
from chart import *
from gx import Poly, bits
R = random.Random(int(sys.argv[1])); trials = int(sys.argv[2])
def sparse_paving(n, r, nh):
    Hs = []
    for _ in range(nh * 5):
        H = frozenset(R.sample(range(n), r))
        if all(len(H & G) <= r - 2 for G in Hs): Hs.append(H)
        if len(Hs) >= nh: break
    nonb = {sum(1 << i for i in H) for H in Hs}
    return [sum(1 << i for i in S) for S in itertools.combinations(range(n), r) if sum(1 << i for i in S) not in nonb]
tot = 0; notc = 0; maxd = 0
for t in range(trials):
    n = R.choice([7, 8, 9]); r = R.choice([3, 4])
    B1 = sparse_paving(n, r, R.randint(2, 12)); B2 = sparse_paving(n, r, R.randint(2, 12))
    # make M2 sometimes a partition-ish matroid: keep
    C = sorted(set(B1) & set(B2))
    if len(C) < 5: continue
    V = [vec(b, n) for b in C]
    W, J = project(V); Wq = Poly(W)
    for fm in Wq.faces():
        F = [Wq.pts[i] for i in bits(fm)]
        if len(F) <= 3: continue
        Fp, _ = project(F)
        if len(Fp[0]) < 3 or len(Fp[0]) > 7: continue
        ok, bad = pm1_closed(Fp); tot += 1; maxd = max(maxd, len(Fp[0]))
        if not ok:
            notc += 1
            if notc <= 3: print('NOT closed: dim', len(Fp[0]), 'n', n, 'extra', bad[:3], flush=True)
print('faces', tot, 'not closed', notc, 'max dim', maxd)
