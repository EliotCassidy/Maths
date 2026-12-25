import sys,random,time,pickle
from pycore import *
m=int(sys.argv[1]); N=int(sys.argv[2]); seed=int(sys.argv[3]); mode=sys.argv[4]
random.seed(seed)
def maximal(order=None):
    pts=list(range(1<<m)); random.shuffle(pts); X=[]
    for v in pts:
        if any(pc(v^x)==1 for x in X): continue
        if cond_N(X+[v],m): X.append(v)
    return X
def biased(): # prefer points creating partner configs: grow from low weight first
    pts=sorted(range(1<<m),key=lambda v:(random.random()+0.3*pc(v)))
    X=[]
    for v in pts:
        if any(pc(v^x)==1 for x in X): continue
        if cond_N(X+[v],m): X.append(v)
    return X
out=[]; t0=time.time(); seen=set()
while len(out)<N:
    X=maximal() if mode=='max' else biased()
    if mode=='sub':  # random sub-code of a maximal one
        X=[x for x in X if random.random()<0.7]
    k=tuple(sorted(X))
    if k in seen: continue
    seen.add(k)
    r,w=py_query(X,m,timeout=1800000)
    ok=None
    if w: ok=(interior(w,X,m), py_ok_at(w,X,m))
    out.append((k,r,w))
    print(len(X),r,w,ok,round(time.time()-t0,1),flush=True)
    if r=='sat': pickle.dump((m,k,w),open('FAIL_%d_%d_%s_%d.pkl'%(m,seed,mode,len(out)),'wb'))
pickle.dump(out,open('srch_%d_%s_%d.pkl'%(m,mode,seed),'wb'))
print('done',{r:sum(1 for o in out if o[1]==r) for r in set(o[1] for o in out)})
