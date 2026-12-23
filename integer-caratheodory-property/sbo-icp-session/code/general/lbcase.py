from pav import *
import sys
# coords: Y={0,1}, Z1={2..2+a}, Z0 = next z0 coords
a=int(sys.argv[1]); z0=int(sys.argv[2]); m=2+1+a+z0
full=(1<<m)-1
Y=0b11; Z1=sum(1<<k for k in range(2,3+a)); Z0=sum(1<<k for k in range(3+a,m))
K0=(Y|Z0,0); K1=(Y|Z1, Y)   # c1 = 1 on Y, 0 on Z1
X=[K0,K1]; print('compat',compat(K0,K1,m))
w = Y | sum(1<<k for k in range(3,3+a))   # w=1 on Y, agrees with c1 (0) on coord 2, differs on a coords
P=[z3.Real('p%d'%i) for i in range(m)]
s=z3.Solver(); s.add(zinterior(P,X,m)); s.add(zslack(P,K1,m)>=zslack(P,K0,m))
s.add(zcapt(P,w,K1,m), zcapt(P,w^full,K1,m))
r=s.check(); print(r)
if r==z3.sat:
    p=getp(s.model(),P); print(p, interior(p,X,m), captured(p,w,K1,m), captured(p,w^full,K1,m), sl(p,K0,m), sl(p,K1,m))
