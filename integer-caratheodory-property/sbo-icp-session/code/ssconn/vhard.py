"""find points where several elements have only bad split joins (z3, exact), then test Conjecture V there"""
import sys, json, random
sys.path.insert(0,'.')
import numpy as np, z3
from fractions import Fraction as Fr
from famlib import Inst, candidate_ineqs
import zfast, vtest, cert
fn=sys.argv[1]; li=int(sys.argv[2])
f=json.loads(open(fn).readlines()[li]); B1,B2=f['B1'],f['B2']
n=f.get('n') or (f.get('r') or {}).get('n') or max(max(B1),max(B2)).bit_length()
C=sorted(set(B1)&set(B2)); V=[tuple((c>>j)&1 for j in range(n)) for c in C]
Q,fac,E,PYJ,stats=zfast.zdump(V,candidate_ineqs(B1,B2,n))
R1=cert.rank_table(B1,n); R2=cert.rank_table(B2,n); nrng=np.random.default_rng(1)
I=Inst(V,args=(),ineqs=candidate_ineqs(B1,B2,n),doJ=False)
fails=[e for e in E if stats[e][1]>0]
wits=[]
for e in fails:
    r,y=zfast.query(Q,fac,[H for H,ph in E[e]],tmo=300)
    if y: wits.append((e,y))
# greedy joint failure
best=None
for e0,y0 in wits:
    S=[e0]
    for e,_ in wits:
        if e in S: continue
        r,y=zfast.query(Q,fac,[H for g in S+[e] for H,ph in E[g]],tmo=300)
        if y: S.append(e); y0=y
    if best is None or len(S)>len(best[0]): best=(S,y0)
pts=[(('single',e),y) for e,y in wits]+([(('joint',tuple(best[0])),best[1])] if best else [])
print('d',Q.d,'nV',len(V),'failing elements (some region)',[e for e,_ in wits],'max joint',best[0] if best else None)
for tag,y in pts:
    x=Q.ch.from_chart(y); st=I.test_x([x])[0]['st']
    res=vtest.check_V(n,B1,B2,R1,R2,x,nrng,nobj=150)
    print(tag,'fam status',st,'V:',res, flush=True)
I.close()
