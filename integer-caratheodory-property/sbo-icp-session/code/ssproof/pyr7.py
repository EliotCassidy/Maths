import sys, pickle, random, time
from kcube import *
m=int(sys.argv[1]); N=int(sys.argv[2]); seed=int(sys.argv[3])
random.seed(seed)
P=[z3.Real('p%d'%i) for i in range(m)]
def facets_Q(X):
    F=[]
    for i in range(m):
        a=[0]*m; a[i]=1; F.append((a,1,('c',i,1)))
        a=[0]*m; a[i]=-1; F.append((a,0,('c',i,0)))
    for x in X:
        s=[sgn(x,i) for i in range(m)]
        F.append(([-c for c in s], -1-sum(s[i]*((x>>i)&1) for i in range(m)), ('x',x)))
    return F
def PY(X):
    V=[v for v in range(1<<m) if v not in set(X)]; F=facets_Q(X)
    s=z3.Solver(); s.set('timeout',600000); s.add(intQ_z3(X,m,P))
    for v in V:
        vv=bits(v,m); bads=[]
        for a,b,tag in F:
            dist=b-sum(ai*vi for ai,vi in zip(a,vv))
            if dist>=2:
                lam=z3.Sum([a[i]*(P[i]-vv[i]) for i in range(m)])/dist
                cons=[lam>0,lam<1]
                for g,h,t2 in F:
                    if t2==tag: continue
                    gv=sum(gi*vi for gi,vi in zip(g,vv))
                    cons.append(z3.Sum([g[i]*(P[i]-vv[i]) for i in range(m)])<lam*(h-gv))
                bads.append(z3.And(cons))
        s.add(z3.Or(bads) if bads else z3.BoolVal(False))
    return s.check()
def randcode(target):
    pts=list(range(1<<m)); random.shuffle(pts); X=[]
    for v in pts:
        if len(X)>=target: break
        if any(pc(v^x)==1 for x in X): continue
        if cond_N(X+[v],m): X.append(v)
    return X
seen=set(); res=[]
t0=time.time()
while len(res)<N:
    X=randcode(random.randint(2,20))
    key=tuple(sorted(X))
    if key in seen: continue
    seen.add(key)
    idp=(is_idp(X,m)[0] if m<=6 else None)
    r=PY(X)
    res.append((key,idp,str(r)))
    print(len(X),'IDP' if idp else 'nonIDP','PY',r,round(time.time()-t0,1),flush=True)
pickle.dump(res,open('pyr%d_rand_%d.pkl'%(m,seed),'wb'))
print('summary: N',len(res),'IDP',sum(1 for r in res if r[1]),'PY unsat (OK)',sum(1 for r in res if r[2]=='unsat'),'IDP&PYfail',sum(1 for r in res if r[1] and r[2]!='unsat'),'nonIDP',sum(1 for r in res if not r[1]))
