from lev import *
import time
class Sing(Lev):
    def find(s,sv,maxn=8,rng=random):
        return [t for t in Lev.find(s,sv,maxn,rng) if t[0]=='1']
if __name__=='__main__':
    part,parts=int(sys.argv[2]),int(sys.argv[3])
    for i,l in enumerate(open(sys.argv[1])):
        if i%parts!=part: continue
        n,A,B=read(l); L=Sing(n,A,B,tmo=20000); r=L.run(maxit=400); print(i,n,pc(A[0]),len(L.Q),r[0],L.it,r[1] or '',flush=True)
