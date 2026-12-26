from sing import *
from collections import Counter
part,parts=int(sys.argv[1]),int(sys.argv[2]); C=Counter()
for i,l in enumerate(open('hard144.txt')):
    if i%parts!=part: continue
    n,A,B=read(l.split(' p ')[0]); lo,hi=2,8   # bisection for sup k with singles blocked
    a=F(2);b=F(4)
    L=Sing(n,A,B,tmo=20000)
    def blocked(c,h=None):
        L.S.push(); L.S.add(L.k>=c); 
        r=L.run(maxit=400); L.S.pop(); return r
    r=blocked(b); 
    if r[0]!='PROVED': print(i,'k>=4 not excluded',r); continue
    while b-a>F(1,24):
        m=(a+b)/2; r=blocked(m)
        if r[0]=='PROVED': b=m
        else: a=m
    # minimal k
    c,d=F(2),a
    while d-c>F(1,24):
        m=(c+d)/2; L.S.push(); L.S.add(L.k<=m); r=L.run(maxit=400); L.S.pop()
        if r[0]=='PROVED': c=m
        else: d=m
    C[(n,pc(A[0]),str(float(round(d,2))),str(float(round(a,2))))]+=1
print(sorted(C.items()))
