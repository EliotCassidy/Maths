from lib import *
import pickle
R=pickle.load(open('run4.pkl','rb')); P=cube_pts(4)
for m,r in R.items():
    if r['tag']=='idp' and any(u is not None for u in r['per']):
        V=[P[i] for i in range(16) if m>>i&1]
        print(m, len(V), ' '.join(''.join(map(str,v)) for v in V))
        for e in range(4):
            V0=[v for v in V if v[e]==0]; V1=[v for v in V if v[e]==1]
            print('  e',e,'|F0|',len(V0),'|F1|',len(V1),'dimF0',len(aff_data(V0)[1]),'dimF1',len(aff_data(V1)[1]),'witness',r['per'][e])
