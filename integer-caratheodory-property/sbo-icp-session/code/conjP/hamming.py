import sys,time
from pycore import *
m=7
# Hamming [7,4]: parity check columns = 1..7 in binary
H=[[(j+1)>>r&1 for j in range(7)] for r in range(3)]
X=[v for v in range(128) if all(sum(H[r][j]*bit(v,j) for j in range(7))%2==0 for r in range(3))]
print(len(X), is_code(X), cond_N(X,m))
t=time.time(); r,w=py_query(X,m); print(r,w,time.time()-t)
if w: print('interior',interior(w,X,m),'pyok',py_ok_at(w,X,m))
