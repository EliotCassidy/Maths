import sys,time,json
sys.path.insert(0,'.')
import ex, zfast
from famlib import candidate_ineqs
for k in sys.argv[1:]:
    n,B1,B2=ex.ALL[k]()
    C=sorted(set(B1)&set(B2)); V=[tuple((x>>j)&1 for j in range(n)) for x in C]
    t=time.time(); r=zfast.analyse(V,candidate_ineqs(B1,B2,n),label=k,tmo=600,r2s=False,py=False)
    print(k, json.dumps({a:r[a] for a in ('d','nV','per_e','nfail_e','cert','time','witnesses')}),flush=True)
