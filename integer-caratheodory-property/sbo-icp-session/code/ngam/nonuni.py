"""WUC at points of NON-unimodular full simplices of common bases (where a failure would have to show up). nonuni.py pairs.in points-per-pair seed
p = small positive integer combination of the vertices of a random non-saturated simplex. Exact verification; LP proposes only."""
import sys
from sat import *
rg=random.Random(int(sys.argv[3])); tot=bad=0; big={}
for i,l in enumerate(open(sys.argv[1])):
    a=list(map(int,l.split())); n=a[0]
    if len(a)<3+a[1] or len(a)!=3+a[1]+a[2+a[1]]: continue
    A=a[2:2+a[1]]; B=a[3+a[1]:]; Q=sorted(set(A)&set(B)); d=affdim(Q,n); c=t=0; mx=0
    while c<int(sys.argv[2]) and t<4000:
        t+=1; vs=[]; rg.shuffle(Q)
        for b in Q:                            # greedy random affine basis
            if len(vs)==d+1: break
            if affdim(vs+[b],n)==len(vs): vs.append(b)
        ok,ix=saturated(vs,n)
        if ok: continue
        w=[rg.choice([1,1,1,2,3]) for _ in vs]; s=sum(w); p=[F(sum(x for x,v in zip(w,vs) if v>>e&1),s) for e in range(n)]
        r=find(Q,p,n,600,t); c+=1; mx=max(mx,ix); big[ix]=big.get(ix,0)+1
        if r is None: bad+=1; print('NOT FOUND pair',i,s,[str(x) for x in p],flush=True)
    tot+=c; print('pair',i,'n',n,'dim',d,'N',len(Q),'points',c,'of',t,'simplices tried, max index',mx,flush=True)
print('total points',tot,'not covered by the search',bad,'indices of the simplices',big)
