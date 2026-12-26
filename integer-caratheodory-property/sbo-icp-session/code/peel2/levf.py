"""strong level rule LCf: p relatively interior, f attains the minimal positive slack m=1; rule among bases with f(v)=1 only (single, or odd pair)."""
from lev import *
import time
def runf(n,A,B,verbose=False,maxit=300,tmo=20000):
    base=Lev(n,A,B,tmo=tmo); res=[]; H=base.Hc; Hall=base.H
    for fi in range(len(base.I)):
        E=np.where(Hall[:,fi]==1)[0]
        if not len(E): res.append((fi,'NOELIG')); continue
        base.S.push(); base.S.add(base.sl[fi]==1); base.Hc=H[E]
        r=base.run(maxit=maxit); base.S.pop(); base.Hc=H
        if r[0]!='PROVED': res.append((fi,base.I[fi],r))
    return res,len(base.I)
if __name__=='__main__':
    part,parts=int(sys.argv[2]),int(sys.argv[3])
    for i,l in enumerate(open(sys.argv[1])):
        if i%parts!=part: continue
        n,A,B=read(l); t=time.time(); r,m=runf(n,A,B); print(i,n,pc(A[0]),m,'bad',len(r),r[:3],round(time.time()-t,1),flush=True)
