from lib import *
import pickle
D=pickle.load(open('enum4.pkl','rb')); P=cube_pts(4)
bad=0; cnt=0
for tag in ['idp','nonidp']:
    for m,o,w in D[tag]:
        V=[P[i] for i in range(16) if m>>i&1]
        for e in range(4):
            u,nj=uncovered_point(V,[e],good_only=False); cnt+=1
            if u is not None: bad+=1; print('ALL-JOIN COVER FAILS',m,e,u,flush=True)
print('checked',cnt,'failures',bad)
