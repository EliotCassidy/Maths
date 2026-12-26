"""Hill climb over (non-gammoid M1 of rank r on 2r elements) x (perfect matching M2) against Rule 1' and then S' (energy of spat). drv3.py seconds seed r spat out"""
import sys,random,subprocess,time,math
sys.argv,av=[sys.argv[0],'0',sys.argv[2],sys.argv[3],'x','0'],sys.argv
from mk3 import build,BASE
from mlib import *
TT,seed,r,spat,out=float(av[1]),int(av[2]),int(av[3]),av[4],av[5]; rg=random.Random(seed); t0=time.time(); fo=open(out,'a')
def ev(n,A,M,sec,sd):
    S=set(A); B=partition(M); Q=[b for b in B if b in S]
    if len(Q)<=r or affdim(Q,n)<r or len(Q)>90: return None
    line=f"{n} {len(A)} "+' '.join(map(str,A))+f" {len(B)} "+' '.join(map(str,B))
    o=subprocess.run([spat,str(sec),str(sd),'420','.15'],input=line,capture_output=True,text=True).stdout
    b=[l for l in o.splitlines() if l.startswith('best')]
    if 'FAILS' in o: print('*** FAIL',line,o,file=fo,flush=True)
    return float(o.split()[-1]),len(Q),line,(b[-1] if b else '')
it=0
while time.time()-t0<TT:
    nm=rg.choice(list(BASE)); n,A,con,dele,ops=build(nm)
    if components(n,A)>1: continue
    cur=None
    for _ in range(200):
        p=list(range(n)); rg.shuffle(p); M=[tuple(p[2*i:2*i+2]) for i in range(r)]; cur=ev(n,A,M,1,1)
        if cur: break
    if not cur: continue
    stall=0
    while stall<25 and time.time()-t0<TT:
        i,j=rg.sample(range(r),2); a,b=M[i],M[j]; M2=list(M); M2[i],M2[j]=((a[0],b[0]),(a[1],b[1])) if rg.random()<.5 else ((a[0],b[1]),(a[1],b[0]))
        c=ev(n,A,M2,1,rg.randrange(10**6)); it+=1
        if c and c[0]<=cur[0]+(.1 if rg.random()<.1 else 0):
            if c[0]<cur[0]-1e-3: stall=0
            cur,M=c,M2
        stall+=1
        if cur[0]<12 and c is cur: print('BLOCKED',nm,ops,con,dele,'N',cur[1],'E',cur[0],'|',cur[2],'|',cur[3],file=fo,flush=True)
    print('end',nm,ops,'E',round(cur[0],3),'N',cur[1],'evals',it,file=fo,flush=True)
