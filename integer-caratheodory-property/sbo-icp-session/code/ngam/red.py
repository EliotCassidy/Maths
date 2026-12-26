"""red.py pairs.in : number of pairs that have a common product separation (Theorem U applies), connected M1, components of M2. A partition matroid is tested through its blocks."""
import sys
from mlib import *
c={}
for l in open(sys.argv[1]):
    a=list(map(int,l.split())); n=a[0]
    if len(a)<3+a[1] or len(a)!=3+a[1]+a[2+a[1]]: continue
    A=a[2:2+a[1]]; B=a[3+a[1]:]; SB=set(B); red=0; small=B if len(B)<len(A) else A; big=A if small is B else B
    for E in range(1,1<<(n-1)):
        if 2<=pc(E)<=n-2 and product_sep(n,small,E) and product_sep(n,big,E): red=1; break
    k=('reducible' if red else 'irreducible','comp M1',components(n,A),'comp M2',components(n,B)); c[k]=c.get(k,0)+1
print(sys.argv[1].split('/')[-1],c)
