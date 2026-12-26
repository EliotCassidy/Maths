"""Classify pairs of a file (format 'n k1 B.. k2 B.. [p ..]'): dim Q, common product separations (Theorem U), non-gammoid certificate (../peel2/nong.py). Writes the pairs that are irreducible, dim>=7, with a certified non-gammoid."""
import sys; sys.path.insert(0,'../peel2')
from mlib import *; import nong
f=open(sys.argv[2],'w'); c={}
for i,l in enumerate(open(sys.argv[1])):
    a=list(map(int,l.split(' p ')[0].split())); n,k=a[:2]; A=a[2:2+k]; B=a[3+k:3+k+a[2+k]]; Q=sorted(set(A)&set(B)); d=affdim(Q,n); s=len(common_product_seps(n,A,B)); ng=[t for t,M in ((1,A),(2,B)) if nong.test(n,M)]
    key=('dim>=7' if d>=7 else 'dim<7','reducible' if s else 'irreducible','nongammoid' if ng else '-'); c[key]=c.get(key,0)+1
    if d>=7 and not s and ng: print(n,len(A),*A,len(B),*B,file=f); print(i,'n',n,'r',pc(A[0]),'dim',d,'components',components(n,A),components(n,B),'nongammoid side',ng)
print(c)
