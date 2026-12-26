"""Extend the 40 hard, irreducible, certified non-gammoid pairs (an144.py output) by 1-3 elements. mk2.py base.in count seed sbo-binary out
Operations on both matroids at once: principal extension on a random flat span (possibly different flats), the dual operation, or T(M+U) with a random relabelling swap.
Non-gammoid: the certified base matroid stays a minor (each step adds one element by extension or coextension; checked by deleting/contracting it).
Kept only if irreducible, dim Q = n-1, both SBO (exact, sbo.cpp)."""
import sys,random,subprocess
from mlib import *
base,cnt,seed,sb,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]; rg=random.Random(seed)
P=[list(map(int,l.split())) for l in open(base)]; P=[(a[0],a[2:2+a[1]],a[3+a[1]:]) for a in P]
def sbo(n,B): return subprocess.run([sb],input=f"{n} {len(B)} "+' '.join(map(str,B)),capture_output=True,text=True).stdout.split()[7]=='1'
def ext(n,B):
    while True:
        F=sum(1<<i for i in rg.sample(range(n),rg.randint(2,min(n,6)))); X=principal(n,B,F)[1]
        assert minor(n+1,X,0,1<<n)[1]==sorted(B); return X
def step(n,A,B):
    if rg.random()<.5: return n+1,ext(n,A),ext(n,B),'pe'
    return n+1,dual(n+1,ext(n,dual(n,A))),dual(n+1,ext(n,dual(n,B))),'copе'.replace('е','e')
fo=open(out+'.in','w'); ft=open(out+'.txt','w'); k=0; rej={}
while k<cnt:
    b=rg.randrange(len(P)); n,A,B=P[b]; ops=[]
    for _ in range(rg.choice([1,2,2,3])):
        n,A,B,o=step(n,A,B); ops.append(o)
    if rg.random()<.4:                         # swap a new element with an old one in M2 (keeps M2 up to isomorphism)
        p=list(range(n)); x=rg.randrange(9); p[x],p[n-1]=p[n-1],p[x]; B=relabel(B,p); ops.append(f'swap{x}')
    Q=sorted(set(A)&set(B)); why=None
    if len(Q)<n or affdim(Q,n)<n-1: why='dim'
    elif common_product_seps(n,A,B): why='reducible'
    elif not(sbo(n,A) and sbo(n,B)): why='not SBO'
    if why: rej[why]=rej.get(why,0)+1; continue
    if 2*pc(A[0])>n: A,B=dual(n,A),dual(n,B); ops.append('dual')
    print(n,len(A),*A,len(B),*B,file=fo); print(k,'base',b,*ops,'| n',n,'r',pc(A[0]),'|M1|',len(A),'|M2|',len(B),'common',len(Q),file=ft); k+=1
print('rejected',rej,file=ft)
