"""S' at an exact point of each of the 144 hard pairs where NO single base works at level m (point from z3, re-verified here), plus non-gammoid certificate (nong.test) of the pair."""
import sys
from fractions import Fraction as Fr
from math import lcm
import sing, nong
import importlib.util
from win import *            # own exact tools
from sprime import Sp
part,parts=int(sys.argv[1]),int(sys.argv[2])
for i,l in enumerate(open('hard144.txt')):
    if i%parts!=part: continue
    n,A,B=sing.read(l.split(' p ')[0]); L=sing.Sing(n,A,B,tmo=20000); r=L.run(maxit=400)
    if not isinstance(r[1],tuple): print(i,'no point',r[0],flush=True); continue
    w,k=r[1]; w=[Fr(str(x)) for x in w]; k=Fr(str(k)); D=1
    for x in w+[k]: D=lcm(D,x.denominator)
    W0=[int(x*D) for x in w]; K0=int(k*D); Q,H,AA,c,nm=system(n,A,B); s=AA@np.array(W0)+K0*c; assert s.min()>=0; m=int(s[s>0].min()); K=(H[:,s==0]==0).all(1); H=H[K]
    single=bool((H*m<=s).all(1).any()); z=Sp(H,s,K0); lamb=0
    for v in H.tolist():
        j=[a for a in range(len(s)) if v[a]>0]; q=min(Fr(int(s[a]),v[a]) for a in j); lamb+=any(v[a]==1 and s[a]==q for a in j)
    ng=[t for t,M in (('M1',A),('M2',B)) if nong.test(n,M)]
    print(i,n,'|Q|',len(Q),'1/m',round(K0/m,3),'blocked',not single,"rule1'bases",lamb,'S:',z[0],z[1],'lvl',z[4] if False else (z[5] if z[0]=='OK' and False else ''),'bad',z[-1] if z[0]=='OK' else z,'nongammoid',ng,flush=True)
