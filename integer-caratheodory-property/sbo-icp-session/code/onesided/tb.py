"""tb.py split sbo rig.out seed count out : Task B pairs. Pool = split-rigid ends (split.cpp desc) with certified non-gammoid (Mason count of code/peel2/nong.py).
RR rigid x rigid (random labels), RP rigid x capacity-1 partition; no product separation in M1 at all, or (S3) M1 a 2-sum crossed by >= 3 blocks in the middle slab. dim Q >= 7."""
import sys, random, subprocess, os, collections
from olib import *
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','peel2')); import nong
spl,sb,f,seed,cnt,out=sys.argv[1:7]; rg=random.Random(int(seed)); cnt=int(cnt); pool=[]
rows=[list(map(int,l.split())) for l in open(f)]
def seps(n,B):
    o=subprocess.run([spl,'seps'],input=line(n,B,B)+'\n',capture_output=True,text=True).stdout; return int(o.split('M1 ')[1].split()[0]),int(o.split('level splits M1 ')[1].split()[0])
for a in rows:
    n,B=a[0],a[2:]
    if components(n,B)>1: continue
    s,ls=seps(n,B)
    if s>0: continue
    c=nong.test(n,B)
    if c is None: continue
    pool.append((n,pc(B[0]),B,ls,c[:3]))
sbk=subprocess.run([sb],input=''.join(' '.join(map(str,[n,len(B),*B]))+'\n' for n,r,B,_,_ in pool),capture_output=True,text=True).stdout.strip().split('\n')
assert len(sbk)==len(pool) and all(' SBO 1 ' in l for l in sbk)
print('pool',len(pool),'all SBO; by (n,r)',dict(collections.Counter((n,r) for n,r,*_ in pool)),'with no level split at all',sum(p[3]==0 for p in pool),flush=True)
cls=collections.defaultdict(list)
for p in pool: cls[p[:2]].append(p)
def part(n,r):
    while True:
        c=[rg.randrange(r) for _ in range(n)]; b=[[x for x in range(n) if c[x]==i] for i in range(r)]
        if min(map(len,b))>=2: return partition(b)
for kind in ('RR','RP'):
    k=0; tr=0
    with open(out+'.'+kind,'w') as g, open(out+'.'+kind+'.txt','w') as h:
        while k<cnt and tr<20*cnt:
            tr+=1; key=rg.choice(list(cls)); n,r=key; p=rg.choice(cls[key]); A=p[2]
            if kind=='RR': q=rg.choice(cls[key]); s=list(range(n)); rg.shuffle(s); B=relabel(q[2],s)
            else:
                if n-r<7: continue
                B=part(n,r)
            SB=set(B); Q=[b for b in A if b in SB]
            if len(Q)<8: continue
            d=affdim(Q,n)
            if d<7: continue
            print(line(n,A,B),file=g); print(k,'n',n,'r',r,'bases',len(A),len(B),'common',len(Q),'dim',d,'cert',p[4],file=h); k+=1
    print(kind,'pairs',k,flush=True)
