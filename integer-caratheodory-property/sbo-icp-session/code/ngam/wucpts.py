"""Exact WUC test at points: wucpts.py pairs.in log ; log lines of spat ('best|smp line i ... | K w0..'). Membership in Q, minimal face, saturated simplex: all exact.
For the final point of each pair also ICP: the simplex weights are printed as the largest denominator."""
import sys
from sat import *
P=[list(map(int,l.split())) for l in open(sys.argv[1])]; pts={}
for l in open(sys.argv[2]):
    if l.startswith(('best','smp')): i=int(l.split()[2]); pts.setdefault(i,[]).append(list(map(int,l.split('|')[1].split())))
tot=bad=0; ix={}
for i,L in sorted(pts.items()):
    a=P[i]; n=a[0]; A=a[2:2+a[1]]; B=a[3+a[1]:]; Q=sorted(set(A)&set(B))
    for z in L[-3:]:
        p=[F(x,z[0]) for x in z[1:]]; f=minface(Q,p,n,A,B); st={}; r=find(f,p,n,400,i,st); tot+=1; d=affdim(f,n)
        for k,v in st.items(): ix[k]=ix.get(k,0)+v
        if r is None: bad+=1; print('NOT FOUND pair',i,z)
        dm=pts.setdefault('d',{}) if False else None; ix.setdefault('dim%d'%d,0); ix['dim%d'%d]+=1
print('points',tot,'no saturated simplex found',bad,'| face dims and simplex indices met',ix)
