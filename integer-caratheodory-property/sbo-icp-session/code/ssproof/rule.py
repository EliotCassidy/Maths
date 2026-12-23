import sys, pickle, glob
from kcube import *
import ss
m=int(sys.argv[1]); thr=int(sys.argv[2]) if len(sys.argv)>2 else 3
R={}
for f in glob.glob('ssp%d_*.pkl'%m): R.update(pickle.load(open(f,'rb')))
if m==4: R.update({k:v for k,v in pickle.load(open('ss4_all.pkl','rb')).items() if v['idp']})
P=ss.P
def slice_code(X,e,b): return [x for x in X if (x>>e)&1==b]
def obstructed(X,e,b,thr):
    S=slice_code(X,e,b)
    return any(pc(x^y)>=thr for x in S for y in S if x<y)
def omega(X,e):
    sides=[b for b in (0,1) if obstructed(X,e,b,thr)]
    if not sides: return z3.RealVal(-1)
    ws=[(1-P[e]) if b==0 else P[e] for b in sides]
    return ws[0] if len(ws)==1 else z3.If(ws[0]>ws[1],ws[0],ws[1])
nf=0; viol=0; h1=0
for mask,r in sorted(R.items()):
    X=mask2set(mask,m)
    for e in range(m):
        if r['per'][e] is None: continue
        nf+=1
        S0,S1=slice_code(X,e,0),slice_code(X,e,1)
        ob=[obstructed(X,e,b,thr) for b in (0,1)]
        if any(ob): h1+=1
        W=[omega(X,f) for f in range(m)]
        s=z3.Solver(); s.add(intQ_z3(X,m,P)); s.add(z3.And([W[e]<=W[f] for f in range(m)]))
        for f0,f1,ix,B0,B1 in joins(X,m,e):
            if ix==1: s.add(z3.Not(lin_z3(join_relint(f0,f1,X,m,e),P)))
        res=s.check()
        if res!=z3.unsat: viol+=1
        print(mask,e,'X0',[format(x,'0%db'%m) for x in S0],'X1',[format(x,'0%db'%m) for x in S1],'obstructed',ob,'rule',res,flush=True)
print('failing (code,e):',nf,'with obstructed slice:',h1,'rule violations:',viol)
