# Test conjecture P': top-level (PY) holds for every distance-2 code except (m odd, X = a full parity class)
import sys,random,time,pickle
from pycore import *
m=int(sys.argv[1]); N=int(sys.argv[2]); seed=int(sys.argv[3]); mode=sys.argv[4]
random.seed(seed)
even=[v for v in range(1<<m) if pc(v)%2==0]
t0=time.time(); res=[]
for it in range(N):
    if mode=='parsub':   # parity class minus a few points
        r=random.choice([1,1,2,3,5,8])
        X=sorted(random.sample(even,len(even)-r))
    elif mode=='paradd':  # random dense code: random subset of parity class with density
        dens=random.choice([0.5,0.7,0.85,0.95])
        X=[v for v in even if random.random()<dens]
    else: # random maximal code (no N)
        pts=list(range(1<<m)); random.shuffle(pts); X=[]
        for v in pts:
            if all(pc(v^x)>=2 for x in X): X.append(v)
    r,w=py_query(X,m,timeout=3600000)
    if w: assert interior(w,X,m) and py_ok_at(w,X,m) is None
    res.append((X,r,w,cond_N(X,m)))
    print(len(X),r,w,round(time.time()-t0,1),flush=True)
    if r=='sat': pickle.dump((m,X,w),open('NONNFAIL_%d_%s_%d_%d.pkl'%(m,mode,seed,it),'wb'))
pickle.dump(res,open('nonN_%d_%s_%d.pkl'%(m,mode,seed),'wb'))
