"""independent verification of the two Rule 2* pairs of sumpt.py in the 15-element sums: every subset instead of flats, ranks from the base lists, minors gcd."""
import sys,os
import numpy as np
from math import gcd
from refute import P7,T8A,T8B
def go(kind,u,v,a,b,k=252):
    w=[108]*7+[7*x for x in (19,19,19,20,16,20,15,16)]; N=1<<15; S=np.arange(N); pc=sum((S>>i&1) for i in range(15)); x=sum((S>>i&1)*w[i] for i in range(15)); rows=[]
    ok=all(w[i]-a*(u>>i&1)-b*(v>>i&1)>=0 for i in range(15)); rows+=[(u>>i&1,v>>i&1) for i in range(15) if w[i]-a*(u>>i&1)-b*(v>>i&1)==0]
    for A,T in zip(P7[kind],(T8A,T8B)):
        M=[p|q<<7 for p in A for q in T]; assert u in M and v in M
        r=np.zeros(N,int)
        for m in A: r=np.maximum(r,pc[S&m])
        r2=np.zeros(N,int)
        for m in T: r2=np.maximum(r2,pc[S&(m<<7)])
        r=r+r2; hu=r-pc[S&u]; hv=r-pc[S&v]; rem=r*k-x-a*hu-b*hv; ok&=bool((rem>=0).all()); z=rem==0; rows+=list(set(zip(hu[z].tolist(),hv[z].tolist())))
    g=0
    for p in rows:
        for q in rows: g=gcd(g,p[0]*q[1]-p[1]*q[0])
    print(kind,'u,v',u,v,'amounts/252',a,b,'remainder in Q:',ok,'gcd of 2x2 minors',g,'tight rows',sorted(set(rows)))
go('nongammoid',3469,3477,2,89); go('gammoid',3467,3469,2,89)
go('nongammoid',3469,3477,3,88)   # control: wrong amounts must give gcd != 1 or an infeasible remainder
