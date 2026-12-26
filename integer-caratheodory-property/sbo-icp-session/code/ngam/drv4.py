"""Adversarial search over pairs AND points against S': hill climb on spat's final energy (log of the number of odd pairs over all f; 0 odd pairs = S' fails).
Start: the certified non-gammoid hard pairs and their extensions. Moves: transposition of two labels in M2 (M2 stays SBO), or exchange of M2 by another pool matroid of the same n, r.
M1 (or the pool matroid) keeps its certificate. drv4.py seconds seed spat out pool.in [pool2.in ..]"""
import sys,random,subprocess,time
from mlib import *
TT,seed,spat,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]; rg=random.Random(seed); t0=time.time(); fo=open(out,'a')
P=[]
for f in sys.argv[5:]:
    for l in open(f):
        a=list(map(int,l.split())); P.append((a[0],a[2:2+a[1]],a[3+a[1]:]))
P=[q for q in P if q[0]<=11]; pool={}
for n,A,B in P:
    for M in (A,B): pool.setdefault((n,pc(M[0])),[]).append(M)
def ev(n,A,B,sec):
    Q=set(A)&set(B)
    if len(Q)<n+3: return None
    line=f"{n} {len(A)} "+' '.join(map(str,A))+f" {len(B)} "+' '.join(map(str,B))
    o=subprocess.run([spat,str(sec),str(rg.randrange(10**6)),'420','.12'],input=line,capture_output=True,text=True).stdout
    b=[l for l in o.splitlines() if l.startswith(('best','smp'))]
    if 'FAILS' in o: print('*** S-PRIME FAIL',line,'|',o,file=fo,flush=True)
    return float(o.split()[-1]),(b[-1] if b else ''),line
while time.time()-t0<TT:
    n,A,B=rg.choice(P); 
    if rg.random()<.5: A,B=B,A
    cur=ev(n,A,B,3); 
    if not cur: continue
    e0=cur[0]; stall=0; k=0
    while stall<30 and time.time()-t0<TT:
        if rg.random()<.12: C=rg.choice(pool[n,pc(A[0])])
        else:
            i,j=rg.sample(range(n),2); p=list(range(n)); p[i],p[j]=j,i; C=relabel(B,p)
        c=ev(n,A,C,3); k+=1; stall+=1
        if c and c[0]<cur[0]: cur,B,stall=c,C,0
    print('climb n',n,'r',pc(A[0]),'E',e0,'->',cur[0],'evals',k,'dim',affdim(sorted(set(A)&set(B)),n),'|',cur[1],'|',cur[2],file=fo,flush=True)
