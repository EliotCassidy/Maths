# full (PY) z3 query on structured dense (N)-codes (independent of the proof)
import sys,time
from pycore import *
m=int(sys.argv[1]); which=sys.argv[2]
if which=='exthamming':
    H=[[(j+1)>>r&1 for j in range(7)] for r in range(3)]
    C=[v for v in range(128) if all(sum(H[r][j]*bit(v,j) for j in range(7))%2==0 for r in range(3))]
    X=[v|((pc(v)%2)<<7) for v in C]
else:
    r=int(which); X=[v for v in range(1<<m) if pc(v)%4==r]
print(m,which,'|X|',len(X),'code',is_code(X),'(N)',cond_N(X,m),flush=True)
t=time.time(); res,w=py_query(X,m,timeout=3000000); print('PY query:',res,w,round(time.time()-t,1),flush=True)
