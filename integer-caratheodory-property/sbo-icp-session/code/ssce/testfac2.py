"""do chart images of faces of common-base polytopes have facet normals with |coef| >= 2 ?"""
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
tot = big = 0; ex = None
n0, B1, B2 = load_pair('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt')
pairs = [(n0, B1, B2)]
for t in range(trials):
    n = R.choice([7, 8, 9]); r = R.choice([3, 4]); pairs.append((n, sparse_paving(n, r, R.randint(2, 12)), sparse_paving(n, r, R.randint(2, 12))))
for n, B1, B2 in pairs:
    C = sorted(set(B1) & set(B2))
    if len(C) < 5: continue
    V = [vec(b, n) for b in C]
    W, J = project(V); Wq = Poly(W)
    for fm in Wq.faces():
        F = [Wq.pts[i] for i in bits(fm)]
        if len(F) <= 3: continue
        Fp, _ = project(F)
        if len(Fp[0]) < 3: continue
        tot += 1
        fac = Poly(Fp).facets
        if any(abs(x) > 1 for a, b, _ in fac for x in a):
            big += 1
            if ex is None: ex = (len(Fp[0]), Fp, [a for a, b, _ in fac if any(abs(x) > 1 for x in a)])
print('faces', tot, 'with |coef|>=2 facet', big); print(ex)
