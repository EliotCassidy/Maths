import sys
from lemB_types import *
def comps(m,k):
    if k==1: yield (m,); return
    for a in range(m+1):
        for r in comps(m-a,k-1): yield (a,)+r
M0,M=int(sys.argv[1]),int(sys.argv[2]); mode=sys.argv[3]   # mode t1 : t=1 any;  t2pt : t=2 and S0 empty
cnt={}
for m in range(M0,M+1):
    for n in comps(m,9):
        t=n[1]+n[3]+n[5]
        if mode=='t1' and t!=1: continue
        if mode=='t2pt' and (t!=2 or n[6]+n[7]+n[8]>0): continue
        if mode=='t2' and t!=2: continue
        if n[2]+n[3] < 2+n[8]: continue
        if sum(n[:6])<2 or sum(n[:4])+n[6]+n[7]<2: continue
        r=query(n)
        if r=='trivial': continue
        cnt[r[0]]=cnt.get(r[0],0)+1
        if r[0]=='sat': print('SAT',m,t,n,r[1],flush=True)
    print('m',m,mode,cnt,flush=True)
