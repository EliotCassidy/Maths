# parallel slice of ss.py: python ssp.py m part nparts
import sys, pickle, time
sys.argv=[sys.argv[0],sys.argv[1],'idp',sys.argv[2],sys.argv[3]]
import ss
from kcube import *
m=int(sys.argv[1]); part=int(sys.argv[3]); npart=int(sys.argv[4])
data=[d for d in pickle.load(open('codes%d.pkl'%m,'rb')) if d[1]]
done=set()
try:
    for line in open('ss5_idp.out'):
        done.add(int(line.split()[0]))
except Exception: pass
out={}; t0=time.time()
for idx,(mask,idp,N) in enumerate(data):
    if idx%npart!=part or mask in done: continue
    X=mask2set(mask,m)
    per=[ss.check(X,[e]) for e in range(m)]
    allr=ss.check(X,list(range(m))) if any(u is not None for u in per) else None
    out[mask]=dict(idp=idp,per=per,all=allr)
    print(mask,'failing e:',[e for e in range(m) if per[e] is not None],'SS:','OK' if allr is None else 'FAIL '+str(allr),round(time.time()-t0,1),flush=True)
pickle.dump(out,open('ssp%d_%d.pkl'%(m,part),'wb'))
