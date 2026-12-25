import pickle, glob, ast
from kcube import *
m=5
data=[d for d in pickle.load(open('codes5.pkl','rb')) if d[1]]
R={}
for f in glob.glob('ssp5_*.pkl'): R.update(pickle.load(open(f,'rb')))
for line in open('ss5_idp.out'):
    w=line.split(); mask=int(w[0])
    fe=ast.literal_eval(line.split('failing e:')[1].split('SS:')[0].strip())
    ok=line.split('SS:')[1].split()[0]=='OK'
    R[mask]=dict(idp=True,per=['fail' if e in fe else None for e in range(m)],all=None if ok else 'fail')
missing=[d[0] for d in data if d[0] not in R]
print('IDP codes',len(data),'covered',len(R),'missing',missing)
print('SS failures',[k for k,v in R.items() if v['all'] is not None])
fc={k:[e for e in range(m) if v['per'][e] is not None] for k,v in R.items()}
print('codes with some failing coordinate',sum(1 for k in fc if fc[k]),'failing (code,e) pairs',sum(len(v) for v in fc.values()))
from collections import Counter
print('number of failing coords per code',Counter(len(v) for v in fc.values()))
pickle.dump(R,open('ss5_all.pkl','wb'))
