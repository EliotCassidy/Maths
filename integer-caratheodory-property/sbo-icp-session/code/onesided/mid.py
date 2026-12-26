"""mid.py seed count nodes(P7,ML,AG subset, comma separated) out : pairs of Task B, family MS: M1 = L1 2-sum L2 (split-rigid non-gammoids), M2 a partition into r blocks of size >= 2 that lies in the MIDDLE slab of Theorem 5 (1 <= r1-1-a <= t-2)."""
import sys, random
from olib import *
rg=random.Random(int(sys.argv[1])); cnt=int(sys.argv[2]); AG=ag23(); N={'P7':(7,lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)])),'ML':(8,minor(9,AG,0,1<<8)[1]),'AG':(9,AG)}
f=open(sys.argv[4]+'.in','w'); g=open(sys.argv[4]+'.txt','w'); k=0; seen=set()
while k<cnt:
    x,y=[rg.choice(sys.argv[3].split(',')) for _ in 'ab']; (n1,A1),(n2,A2)=N[x],N[y]; e1,e2=rg.randrange(n1),rg.randrange(n2); n,A=twosum(n1,A1,e1,n2,A2,e2); r=pc(A[0]); E1=(1<<(n1-1))-1
    c=[rg.randrange(r) for _ in range(n)]; bl=[[i for i in range(n) if c[i]==b] for b in range(r)]
    if min(map(len,bl))<2: continue
    a=sum(1 for b in bl if max(b)<n1-1); t=sum(1 for b in bl if min(b)<n1-1<=max(b))
    if not 1<=2-a<=t-2: continue
    B=partition(bl); SB=set(B); Q=[b for b in A if b in SB]
    key=(x,y,e1,e2,tuple(map(tuple,sorted(bl))))
    if len(Q)<8 or key in seen: continue
    d=affdim(Q,n)
    if d<7: continue
    seen.add(key); print(line(n,A,B),file=f); print(k,x,y,e1,e2,'n',n,'r',r,'blocks',bl,'t',t,'a',a,'common',len(Q),'dim',d,file=g); k+=1
