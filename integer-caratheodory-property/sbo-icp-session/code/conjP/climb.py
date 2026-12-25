"""Heuristic adversarial search for (PY) failures: maximise
F_X(p) = min_v max_{x far} min_{k in D}[(|D|-1) q^x_k - s_x]  over p in Q (floats, HiGHS LP),
then anneal over (N)-codes X.  Any candidate with F>0 is re-verified exactly by z3 (pycore.py_query)."""
import sys,random,time,pickle
import numpy as np
from scipy.optimize import linprog
from pycore import *
m=int(sys.argv[1]); iters=int(sys.argv[2]); seed=int(sys.argv[3])
random.seed(seed); np.random.seed(seed)
FULL=(1<<m)-1
def qvec(x): # q^x_k = a_k p_k + b_k
    a=np.array([1.0 if not bit(x,k) else -1.0 for k in range(m)]); b=np.array([0.0 if not bit(x,k) else 1.0 for k in range(m)])
    return a,b
def margin(p,v,x):
    D=v^x; d=pc(D)
    if d<3: return -9
    a,b=qvec(x); qq=a*p+b; s=qq.sum()-1
    return min((d-1)*qq[k]-s for k in range(m) if bit(D,k))
def F(p,X,V):
    best=9; arg={}
    for v in V:
        mm=-9; ax=None
        for x in X:
            g=margin(p,v,x)
            if g>mm: mm=g; ax=x
        arg[v]=ax; best=min(best,mm)
    return best,arg
def lp(X,V,arg):
    # variables p (m), t ; maximise t
    A=[];bb=[]
    for v in V:
        x=arg[v]
        if x is None: return None
        D=v^x; d=pc(D)
        if d<3: return None
        a,b=qvec(x)
        for k in range(m):
            if not bit(D,k): continue
            # (d-1)(a_k p_k + b_k) - (sum a p + sum b - 1) >= t
            row=-(d-1)*a[k]*np.eye(m)[k]+a; c=(d-1)*b[k]-(b.sum()-1)
            A.append(list(row)+[1.0]); bb.append(c)
    for x in X: # s_x >= 0
        a,b=qvec(x); A.append(list(-a)+[0.0]); bb.append(b.sum()-1)
    res=linprog(c=[0]*m+[-1],A_ub=A,b_ub=bb,bounds=[(0,1)]*m+[(None,1)],method='highs')
    if res.status!=0: return None
    return res.x[:m],-res.fun
def bestF(X,starts=6):
    V=[v for v in range(1<<m) if v not in set(X)]
    if not X: return -9,None
    best=-9;bp=None
    for st in range(starts):
        p=np.random.rand(m)*0.6+0.2 if st%2 else np.random.rand(m)
        for it in range(8):
            f,arg=F(p,X,V)
            if f>best: best=f;bp=p.copy()
            r=lp(X,V,arg)
            if r is None: break
            p2,t=r
            if np.allclose(p2,p): break
            p=p2
        f,arg=F(p,X,V)
        if f>best: best=f;bp=p.copy()
    return best,bp
def okN(X): return is_code(X) and cond_N(X,m)
def mutate(X):
    X=list(X)
    r=random.random()
    if r<0.5 or not X:
        cand=[v for v in range(1<<m) if v not in X and all(pc(v^x)>=2 for x in X)]
        random.shuffle(cand)
        for v in cand:
            if cond_N(X+[v],m): return X+[v]
        return X
    elif r<0.75:
        X.remove(random.choice(X)); return X
    else: # move one point to a neighbour-of-neighbour
        x=random.choice(X); X.remove(x)
        for _ in range(20):
            y=x^(1<<random.randrange(m))^(1<<random.randrange(m))
            if y not in X and all(pc(y^z)>=2 for z in X) and cond_N(X+[y],m): return X+[y]
        return X+[x]
def init():
    pts=list(range(1<<m)); random.shuffle(pts); X=[]
    for v in pts:
        if random.random()<0.5 and all(pc(v^x)>=2 for x in X) and cond_N(X+[v],m): X.append(v)
    return X
X=init(); cur,_=bestF(X); T=0.05; t0=time.time(); record=-9
for it in range(iters):
    Y=mutate(X)
    if not okN(Y): continue
    f,p=bestF(Y)
    if f>cur or random.random()<np.exp((f-cur)/T):
        X,cur=Y,f
    if f>record:
        record=f; print(it,'record F=%.5f |X|=%d'%(f,len(Y)),sorted(Y),list(np.round(p,4)),round(time.time()-t0),flush=True)
    if f>1e-7:
        r,w=py_query(Y,m)
        print('  z3:',r,w,flush=True)
        if r=='sat':
            pickle.dump((m,sorted(Y),w),open('CLIMBFAIL_%d_%d_%d.pkl'%(m,seed,it),'wb')); break
    T*=0.999
print('end record',record)
