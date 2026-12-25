import sys, json, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, dp_exact, t_core
F=json.load(open(sys.argv[1])); f=F[int(sys.argv[2])]
M1,M2,FB=f['M1'],f['M2'],f['FB']; p=[Fr(x) for x in f['p']]
CH=mops.circuit_hyperplanes(M1,9); XN=[H for H in CH if H in set(FB)]
V=[b for b in FB if b not in set(XN)]
print('face bases',len(FB),'X in face',len(XN),'Q-face vertices',len(V),'dim',t_core.dimV(FB,9))
print('p',[str(x) for x in p])
fixed=[j for j in range(9) if len(set((b>>j)&1 for b in FB))==1]; print('fixed coords',fixed)
print('X',[[j for j in range(9) if H>>j&1] for H in XN], 'p(H)',[str(sum(p[j] for j in range(9) if H>>j&1)) for H in XN])
RN=cert.rank_table(FB,9); nrng=np.random.default_rng(5)
for e in range(9):
    if not (0<p[e]<1): continue
    S=dp_exact.Split(RN,9,4,e,p); verts=set(); nav=0
    for _ in range(400):
        x=S.float_vertex(nrng.normal(size=S.m))
        if x is None: continue
        ex=S.exact_vertex(x)
        if not ex: continue
        key=tuple(ex[1])
        if key in verts: continue
        verts.add(key); nav+=dp_exact.avoids(ex[0],ex[1],XN,e,4)
    print('e',e,'t',p[e],'exact vertices',len(verts),'avoiding',nav)
