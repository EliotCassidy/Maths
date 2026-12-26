"""Thin pairs: M1 = non-gammoid of rank r on 2r elements built from AG(2,3), P7 or V8 by principal extensions / coextensions on random (small) flats,
M2 = partition into r pairs. dim Q = r is required (r = 7, 8: beyond Theorem D6; corank > 6: beyond alln Cor. 1). mk3.py count seed r out maxN
The base matroid is a minor by construction; the contract/delete sets are printed and re-verified."""
import sys,random
from mlib import *
cnt,seed,r,out,maxN=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); rg=random.Random(seed)
BASE={'AG':(9,ag23()),'P7':(7,lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)])),'V8':(8,vamos())}
def build(nm):
    n,B=BASE[nm]; n0,B0=n,B; con=dele=0
    ops=['c']*(r-pc(B[0]))+['e']*(r-(n-pc(B[0]))); rg.shuffle(ops)
    for o in ops:
        k=rg.choice([2,2,3,3,4]); F=sum(1<<i for i in rg.sample(range(n),k))
        if o=='e': B=principal(n,B,F)[1]; dele|=1<<n
        else: B=dual(n+1,principal(n,dual(n,B),F)[1]); con|=1<<n
        n+=1
    assert minor(n,B,con,dele)[1]==sorted(B0); return n,B,con,dele,''.join(ops)
if __name__=='__main__':
    fo=open(out+'.in','w'); ft=open(out+'.txt','w'); k=0; tr=0
    while k<cnt:
        nm=rg.choice(list(BASE)); n,A,con,dele,ops=build(nm); S=set(A)
        if components(n,A)>1: continue
        best=None
        for _ in range(60):
            p=list(range(n)); rg.shuffle(p); M=[tuple(sorted(p[2*i:2*i+2])) for i in range(r)]; B=partition(M); Q=[b for b in B if b in S]; tr+=1
            if len(Q)<=r or affdim(Q,n)<r or len(Q)>maxN: continue
            if best is None or len(Q)<best[0]: best=(len(Q),M,B)
        if not best: continue
        N,M,B=best; print(n,len(A),*A,len(B),*B,file=fo); print(k,nm,ops,'contract',con,'delete',dele,'|M1|',len(A),'pairs',str(M).replace(' ',''),'common',N,'dim',r,file=ft); k+=1
    print('tried',tr,file=ft)
