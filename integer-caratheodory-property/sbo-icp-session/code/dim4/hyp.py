from lib import *
import pickle
R=pickle.load(open('run4.pkl','rb')); P=cube_pts(4)
from collections import Counter
C=Counter()
def lvl(V,e,b): return frozenset(tuple(x for i,x in enumerate(v) if i!=e) for v in V if v[e]==b)
cube3=frozenset(cube_pts(3))
def is_cma(S):  # cube minus antipodal pair
    if len(S)!=6: return False
    M=cube3-S; a,b=list(M); return all(x+y==1 for x,y in zip(a,b))
for m,r in R.items():
    if r['tag']!='idp': continue
    V=[P[i] for i in range(16) if m>>i&1]
    for e in range(4):
        L0,L1=lvl(V,e,0),lvl(V,e,1)
        key=(is_cma(L0) or is_cma(L1), r['per'][e] is not None, len(L0)==6 or len(L1)==6)
        C[key]+=1
print(C)
