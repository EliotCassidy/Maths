# Pyramid criterion (Lemma PY) for class K: is int Q covered by the good pyramids conv(v ∪ Phi)?
import sys, pickle, time
from kcube import *
m=int(sys.argv[1]); which=sys.argv[2] if len(sys.argv)>2 else 'idp'
data=pickle.load(open('codes%d.pkl'%m,'rb'))
P=[z3.Real('p%d'%i) for i in range(m)]
def facets_Q(X):
    F=[]
    for i in range(m):
        a=[0]*m; a[i]=1; F.append((a,1,('cube',i,1)))     # y_i <= 1
        a=[0]*m; a[i]=-1; F.append((a,0,('cube',i,0)))    # -y_i <= 0
    for x in X:
        # s(x).(y-x) >= 1  <=>  -s.y <= -1 - s.x
        s=[sgn(x,i) for i in range(m)]
        F.append(([-c for c in s], -1-sum(s[i]*((x>>i)&1) for i in range(m)), ('cut',x)))
    return F
def strict_pyr(v,f,F):
    a,b,tag=f; vv=bits(v,m)
    av=sum(ai*vi for ai,vi in zip(a,vv)); dist=b-av
    # lam(p) = a.(p-v)/dist in (0,1);  other facets g: g.(p-v) < lam*(h-g.v)
    lam=z3.Sum([a[i]*(P[i]-vv[i]) for i in range(m)])/dist
    cons=[lam>0, lam<1]
    for g,h,t2 in F:
        if t2==tag: continue
        gv=sum(gi*vi for gi,vi in zip(g,vv))
        cons.append(z3.Sum([g[i]*(P[i]-vv[i]) for i in range(m)]) < lam*(h-gv))
    return z3.And(cons)
res={}
t0=time.time()
for mask,idp,N in data:
    if which=='idp' and not idp: continue
    X=mask2set(mask,m); V=[v for v in range(1<<m) if v not in X]; F=facets_Q(X)
    s=z3.Solver(); s.add(intQ_z3(X,m,P))
    nbad=0
    for v in V:
        bads=[]
        for f in F:
            a,b,tag=f; vv=bits(v,m)
            dist=b-sum(ai*vi for ai,vi in zip(a,vv))
            if dist>=2: bads.append(strict_pyr(v,f,F))
        nbad+=len(bads)
        s.add(z3.Or(bads) if bads else z3.BoolVal(False))
    r=s.check()
    w=None
    if r==z3.sat:
        md=s.model(); w=[Fr(str(md.eval(x,model_completion=True).as_fraction())) for x in P]
    res[mask]=(idp,str(r),w)
    print(mask,'idp' if idp else 'non','PY', 'OK' if r==z3.unsat else ('FAIL' if r==z3.sat else r), w, round(time.time()-t0,1),flush=True)
pickle.dump(res,open('pyr%d_%s.pkl'%(m,which),'wb'))
print('fails',sum(1 for k,v in res.items() if v[1]!='unsat'))
