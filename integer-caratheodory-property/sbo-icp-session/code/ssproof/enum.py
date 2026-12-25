import sys, pickle, time
from kcube import *
m=int(sys.argv[1])
t=time.time(); G=group(m); reps=codes(m,G)
print('m',m,'orbits of codes',len(reps),time.time()-t)
out=[]
for mask in reps:
    X=mask2set(mask,m)
    V=[v for v in range(1<<m) if v not in X]
    # full-dim?  (complement of an independent set, m>=3 => full-dim) check rank
    base=V[0]; D=[[((v>>i)&1)-((base>>i)&1) for i in range(m)] for v in V[1:]]
    if rank(D,m)<m: continue
    ok,w=is_idp(X,m)
    out.append((mask,ok,cond_N(X,m)))
print('fulldim',len(out),'IDP',sum(o[1] for o in out),'N',sum(o[2] for o in out),
      'IDP&notN',sum(o[1] and not o[2] for o in out),'N&notIDP',sum(o[2] and not o[1] for o in out), time.time()-t)
pickle.dump(out,open('codes%d.pkl'%m,'wb'))
