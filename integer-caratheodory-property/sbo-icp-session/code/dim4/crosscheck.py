import sys, random, pickle, numpy as np
sys.path.insert(0,'../w2'); sys.path.insert(0,'../w')
from lib import *
import geo
D=pickle.load(open('enum4.pkl','rb')); P=cube_pts(4)
rng=random.Random(1)
def inrel(Ppts,p):
    dim,eqs,fs=facets(Ppts)
    return all(sum(c[i]*p[i] for i in range(4))==b for c,b in eqs) and all(sum(a[i]*p[i] for i in range(4))<b for a,b,_ in fs)
special={1725,5821,6631,7911,27581}
ms=[m for m,o,w in D['idp']]
sample=[m for m in ms if m in special]+rng.sample(ms,40)
tot=0; bad=0; nvert=0
for m in sample:
    V=[P[i] for i in range(16) if m>>i&1]
    for trial in range(3):
        w=[Fr(rng.randint(1,30)) for _ in V]; s=sum(w)
        p=[sum(w[j]*V[j][i] for j in range(len(V)))/s for i in range(4)]
        for e in range(4):
            mine=[(ix,len(aff_data(G0)[1]) if len(G0)>1 else 0,len(aff_data(G1)[1]) if len(G1)>1 else 0) for G0,G1,ix in joins_at(V,e) if inrel(G0+G1,p)]
            assert mine, (m,p,e)
            Vn=np.array(V,dtype=float); pf=np.array([float(x) for x in p])
            for o in range(8):
                r=geo.split_vertex(Vn,pf,e,np.array([rng.gauss(0,1) for _ in range(4)]))
                if r is None: continue
                tot+=1
                if (r[0],r[1],r[2]) not in [(a,b,c) for a,b,c in mine]: bad+=1; print('MISMATCH',m,p,e,r[:3],mine)
            nvert+=len(mine)
print('LP vertices checked',tot,'mismatches',bad,'exact join-vertices',nvert)
