# control: M(K4) x opposite pairs at p=1/2 must have no good point; adding P7 or T comps must not create a rule at total < 1 unless the grid says so. Cross-check single comps with rule2g.find
import sys; from pt import *; import refute as R; from rule2g import find
import numpy as np
K=84; U=[b for b in range(64) if pc(b)==3]; K4=[b for b in U if b not in (7,49,42,28)]; op=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
comps=[(Pair(6,K4,op),[42]*6),(Pair(7,*R.P7['nongammoid']),[36]*7),(Pair(7,*R.P7['gammoid']),[35,36,37,36,36,35,37])]
print(K,len(comps))
for i,(T,w) in enumerate(comps):
    s=T.slack(w,K); print(i,len(T.h),len(s)); print(*s); [print(*h) for h in T.h]
    c=find(T.Q,np.array(s),np.array(T.h),count=True) if min(s)>0 else 'boundary: '+str(find(T.Q,np.array(s),np.array(T.h)))
    print(i,'rule1p',len(T.rule1p(w,K)),'find count',c,file=sys.stderr)
