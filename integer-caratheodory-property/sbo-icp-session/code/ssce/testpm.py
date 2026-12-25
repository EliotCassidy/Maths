import sys
from chart import *
from gx import Poly, Face, bits
n, B1, B2 = load_pair('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt')
C = sorted(set(B1) & set(B2)); V = [vec(b, n) for b in C]
Q = Poly(V); print('dim', Q.k, 'nverts', len(V))
W, J = project(V); print('chart', J, 'pm1 closed', pm1_closed(W))
# all faces
Wq = Poly(W); cnt = 0; nc = 0
for fm in Wq.faces():
    F = [Wq.pts[i] for i in bits(fm)]
    if len(F) <= 2: continue
    Fp, _ = project(F); ok, bad = pm1_closed(Fp); cnt += 1; nc += not ok
    if not ok and len(Fp[0]) >= 3: print('face dim', len(Fp[0]), 'not pm1-closed, extra', bad[:4])
print('faces checked', cnt, 'not closed', nc)
