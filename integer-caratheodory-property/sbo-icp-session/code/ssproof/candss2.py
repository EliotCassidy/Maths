import sys, random
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w2')
import numpy as np, core as C
from fractions import Fraction as Fr
from collections import Counter
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
n=int(L[0]); A=list(map(int,L[1].split()[2:])); B=list(map(int,L[2].split()[2:]))
P=C.Pair(n,A,B)
p=[Fr(1,2),Fr(81,172),Fr(85,172),Fr(91,258),Fr(1,2),Fr(91,258),Fr(87,172),Fr(0),Fr(81,172),Fr(91,258)]
print('face dim',C.face_dim(P,p))
rng=random.Random(2)
for e in range(n):
    if 0<p[e]<1:
        sp=C.Split(P,p,e); seen={}
        for o in range(60):
            q1f=sp.lp_vertex([np.array([rng.gauss(0,1) for _ in range(n)])])
            if q1f is None: continue
            q1=sp.exact_from_float(q1f)
            if q1 is None: seen.setdefault('noexact',0); continue
            seen[tuple(q1)]=C.analyse(sp,q1)['index']
        print('e',e,'t',p[e],'distinct exact vertices',len([k for k in seen if k!='noexact']),'indices',Counter(v for k,v in seen.items() if k!='noexact'))
