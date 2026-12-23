import pickle,time
from pycore import *
import kcube
for m in (3,4,5):
    data=pickle.load(open('codes%d.pkl'%m,'rb'))
    cnt={}
    for mask,idp,N in data:
        X=kcube.mask2set(mask,m)
        assert N==cond_N(X,m)
        r,w=py_query(X,m)
        if w: assert interior(w,X,m) and py_ok_at(w,X,m) is None
        cnt[(idp,N,r)]=cnt.get((idp,N,r),0)+1
    print(m,cnt)
