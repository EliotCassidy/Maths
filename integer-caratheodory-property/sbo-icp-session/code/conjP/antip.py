# z3: exists p in int Q with every v in V such that vbar in V captured?   (restricted PY query)
import sys,random,time,pickle
from pycore import *
def anti_query(X,m,same_only=False):
    P=[z3.Real('p%d'%i) for i in range(m)]
    s=z3.Solver(); Xs=set(X); F=(1<<m)-1
    for i in range(m): s.add(P[i]>0,P[i]<1)
    S={x:z3.Sum([zq(P,x,k) for k in range(m)])-1 for x in X}
    for x in X: s.add(S[x]>0)
    def cap(v,x):
        D=v^x;d=pc(D)
        return z3.And([(d-1)*zq(P,x,k)>S[x] for k in range(m) if bit(D,k)])
    npairs=0
    for v in range(1<<m):
        if v in Xs or (v^F) in Xs or v>(v^F): continue
        npairs+=1
        if same_only:
            s.add(z3.Or([z3.And(cap(v,x),cap(v^F,x)) for x in X if pc(v^x)>=3 and pc(v^F^x)>=3] or [z3.BoolVal(False)]))
        else:
            for w in (v,v^F):
                s.add(z3.Or([cap(w,x) for x in X if pc(w^x)>=3] or [z3.BoolVal(False)]))
    r=s.check(); w=None
    if r==z3.sat:
        md=s.model(); w=[Fr(str(md.eval(c,model_completion=True).as_fraction())) for c in P]
    return str(r),w,npairs
if __name__=='__main__':
    import kcube
    for m in (4,5):
        data=pickle.load(open('codes%d.pkl'%m,'rb'))
        cnt={}
        for mask,idp,N in data:
            X=kcube.mask2set(mask,m)
            r,w,n=anti_query(X,m)
            r2,_,_=anti_query(X,m,True)
            cnt[(N,r,r2)]=cnt.get((N,r,r2),0)+1
            if r=='sat' and N: print('  N-code sat',X,w)
        print(m,cnt)
