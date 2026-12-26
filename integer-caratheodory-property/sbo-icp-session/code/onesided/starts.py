"""starts.py : SBO non-gammoids from which split.cpp descends to split-rigid ones (rank <= corank): the list of code/ngam/mk.py and some further extensions/coextensions"""
import sys
sys.argv=sys.argv[:1]+['0','1','/dev/null']
from olib import *
import mk, random
rg=random.Random(7); out={}
def add(n,B):
    r=pc(B[0])
    if 2*r>n: B=dual(n,B); r=n-r
    if n<=13 and r>=4 and n-r>=5 and components(n,B)==1: out[(n,tuple(B))]=1
for nm,n,B in mk.D: add(n,B)
AG=ag23()
for it in range(60):      # principal extensions, free coextensions, principal coextensions of AG(2,3) and MacLane
    n,B=(9,AG) if rg.random()<.5 else (8,minor(9,AG,0,1<<8)[1])
    while n<rg.choice([11,12,12,13]):
        k=rg.random(); F_=sum(1<<i for i in rg.sample(range(n),rg.choice([2,3,4])))
        if k<.45: n,B=principal(n,B,F_)
        else: m,D=principal(n,dual(n,B),F_); n,B=m,dual(m,D)
    add(n,B)
for (n,B) in out: print(n,len(B),*B)
