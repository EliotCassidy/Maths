import sys, pickle, time, random
from kcube import *
m=int(sys.argv[1]); which=sys.argv[2] if len(sys.argv)>2 else 'idp'
data=pickle.load(open('codes%d.pkl'%m,'rb'))
P=[z3.Real('p%d'%i) for i in range(m)]
def check(X, es, extra=None, timeout=1200000):
    s=z3.Solver(); s.set('timeout',timeout)
    s.add(intQ_z3(X,m,P))
    if extra is not None: s.add(extra)
    nb=0
    for e in es:
        J=joins(X,m,e); bads=[]
        for f0,f1,ix,B0,B1 in J:
            c=lin_z3(join_relint(f0,f1,X,m,e),P)
            if ix==1: s.add(z3.Not(c))
            else: bads.append(c); nb+=1
        s.add(z3.Or(bads) if bads else z3.BoolVal(False))
    r=s.check()
    if r==z3.sat:
        mdl=s.model(); return [Fr(str(mdl.eval(x,model_completion=True).as_fraction())) for x in P]
    return None if r==z3.unsat else 'unknown'
if __name__=="__main__" and len(sys.argv)<4:
    out={}
    t0=time.time()
    for mask,idp,N in data:
        if which=='idp' and not idp: continue
        if which=='non' and idp: continue
        X=mask2set(mask,m)
        per=[check(X,[e]) for e in range(m)]
        allr=check(X,list(range(m))) if any(u is not None for u in per) else None
        out[mask]=dict(idp=idp,per=per,all=allr)
        print(mask,'idp' if idp else 'non','failing e:',[e for e in range(m) if per[e] is not None],'SS:', 'OK' if allr is None else ('FAIL '+str(allr)), round(time.time()-t0,1),flush=True)
    pickle.dump(out,open('ss%d_%s.pkl'%(m,which),'wb'))
