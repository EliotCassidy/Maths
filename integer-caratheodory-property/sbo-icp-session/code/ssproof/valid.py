# validate: (1) H-description == conv (via dim4 lib facets) for m=4; (2) index formula vs detdiv
import sys, pickle, random
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib
from kcube import *
random.seed(0)
for m in (4,5):
    data=pickle.load(open('codes%d.pkl'%m,'rb'))
    bad=0; tot=0; nonvert=0
    for mask,idp,N in data:
        X=mask2set(mask,m)
        if m==4:
            V=[bits(v,m) for v in range(1<<m) if v not in X]
            k,eqs,fs=lib.facets(V)
            # every facet of conv must be a cube facet or corner cut, and every corner cut must be valid & tight on N(x)
            for a,b,F in fs:
                isc = sum(1 for c in a if c!=0)==1
                if not isc:
                    # corner cut: a = -s(x) (since s.(y-x)>=1 <=> -s.y <= -1 - s.x ...)
                    ok=False
                    for x in X:
                        s=[sgn(x,i) for i in range(m)]
                        if [ -c for c in s]==list(a): ok=True
                    if not ok: print('unexpected facet',mask,a,b); bad+=1
        for e in range(m):
            J=joins(X,m,e)
            sample=J if len(J)<60 else random.sample(J,60)
            for f0,f1,ix,B0,B1 in sample:
                tot+=1
                if ix==0: nonvert+=1
                d=detdiv(B0+B1,m)//(detdiv(B0,m)*detdiv(B1,m))
                if d!=ix: bad+=1; print('index mismatch',mask,e,f0,f1,ix,d)
    print('m',m,'checked joins',tot,'mismatches',bad,'formula-0 among rank-ok',nonvert)
