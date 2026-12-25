from lib import *
import pickle, time, sys
D=pickle.load(open('enum4.pkl','rb')); P=cube_pts(4)
res={}
t=time.time()
for tag in ['idp','nonidp']:
    for m,o,w in D[tag]:
        V=[P[i] for i in range(16) if m>>i&1]
        per=[]
        for e in range(4):
            u,_=uncovered_point(V,[e]); per.append(u)
        uall,nj=uncovered_point(V,range(4))
        res[m]=dict(tag=tag,per=per,union=uall,nv=len(V))
        if uall is not None: print(tag, m, len(V), 'UNCOVERED', uall, flush=True)
print(time.time()-t)
pickle.dump(res,open('run4.pkl','wb'))
for tag in ['idp','nonidp']:
    R=[r for r in res.values() if r['tag']==tag]
    print(tag, len(R), 'union fails', sum(r['union'] is not None for r in R),
          'some e fails', sum(any(u is not None for u in r['per']) for r in R),
          'distribution #bad e', {k:sum(sum(u is not None for u in r['per'])==k for r in R) for k in range(5)})
