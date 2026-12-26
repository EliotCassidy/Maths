from sing import *
import random
from collections import Counter
src=[l.split(' p ')[0] for l in open('hard144.txt')]+open('pairs1267.txt').read().split('\n')[:300]
C=Counter(); seen=set()
K4=[b for b in range(64) if pc(b)==3 and b not in (7,49,42,28)]
FA=[b for b in range(128) if pc(b)==3 and b not in [sum(1<<((i+d)%7) for d in (0,1,3)) for i in range(7)]]
L=[(6,K4),(7,FA)]
for l in src:
    if l.strip():
        n,A,B=read(l); L+=[(n,A),(n,B)]
for n,A in L:
    t=tuple(A)
    if t in seen: continue
    seen.add(t); r=pc(A[0]); U=[b for b in range(1<<n) if pc(b)==r]; q=Sing(n,A,U,tmo=5000).run(maxit=200); C[(n,r,q[0])]+=1
    if q[0]=='FAIL': print(n,r,q,A)
print(C)
