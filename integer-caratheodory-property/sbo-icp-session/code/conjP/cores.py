import sys,random,pickle,time
from pycore import *
import kcube
def core(X,m,minimize=True):
    P=[z3.Real('p%d'%i) for i in range(m)]
    s=z3.Solver(); Xs=set(X)
    for i in range(m): s.add(P[i]>0,P[i]<1)
    S={x:z3.Sum([zq(P,x,k) for k in range(m)])-1 for x in X}
    for x in X: s.add(S[x]>0)
    lits={}
    for v in range(1<<m):
        if v in Xs: continue
        dis=[z3.And([(pc(v^x)-1)*zq(P,x,k)>S[x] for k in range(m) if bit(v^x,k)]) for x in X if pc(v^x)>=3]
        b=z3.Bool('v%d'%v); lits[b]=v
        s.add(z3.Implies(b, z3.Or(dis) if dis else z3.BoolVal(False)))
    assert s.check(list(lits))==z3.unsat
    c=[lits[b] for b in s.unsat_core()]
    if minimize:
        i=0
        while i<len(c):
            t=c[:i]+c[i+1:]
            if s.check([z3.Bool('v%d'%v) for v in t])==z3.unsat: c=t
            else: i+=1
    return c
if __name__=='__main__':
    m=int(sys.argv[1])
    data=pickle.load(open('codes%d.pkl'%m,'rb'))
    hist={}
    for mask,idp,N in data:
        if not N: continue
        X=kcube.mask2set(mask,m)
        c=core(X,m)
        hist[len(c)]=hist.get(len(c),0)+1
        if len(X)>=4 and random.random()<0.15:
            dd=[min(pc(v^x) for x in X) for v in c]
            print('|X|=%d core size %d  dist-to-X of core vertices %s'%(len(X),len(c),dd), 'X',[format(x,'0%db'%m) for x in X],'core',[format(v,'0%db'%m) for v in c])
    print('core size histogram',sorted(hist.items()))
