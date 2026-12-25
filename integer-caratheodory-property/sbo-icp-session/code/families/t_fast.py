import json, time, random
from famlib import *
from gpoly import Poly
rng=random.Random(1); cnt=0; ok=0
for fn in ['out/TP_1.jsonl','out/GP_1.jsonl']:
    for L in open(fn):
        r=json.loads(L)
        if r.get('status')!='ok' or not r.get('B1') or r['nV']>60: continue
        n=r['n']; C=sorted(set(r['B1'])&set(r['B2'])); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
        ine=candidate_ineqs(r['B1'],r['B2'],n)
        t=time.time(); Q1=Poly(V); t1=time.time()-t; t=time.time(); Q2=FastPoly(V,ine); t2=time.time()-t
        same = set(Q1.fac.keys())==set(Q2.fac.keys()) and all(tuple(Q1.fac[k][0])==tuple(Q2.fac[k][0]) and Q1.fac[k][1]==Q2.fac[k][1] for k in Q1.fac)
        # a random face: vertices of a random facet intersection
        F=rng.choice(list(Q1.fac)); W=[V[i] for i in sorted(F)]
        G1=Poly(W); G2=FastPoly(W,ine); same2=set(G1.fac.keys())==set(G2.fac.keys())
        cnt+=1; ok+= same and same2
        if not (same and same2): print('MISMATCH',fn,r['d'],len(V))
        if cnt%10==0: print(cnt,ok,'times %.2f %.2f'%(t1,t2),flush=True)
        if cnt>=60: break
print('checked',cnt,'agree',ok)
