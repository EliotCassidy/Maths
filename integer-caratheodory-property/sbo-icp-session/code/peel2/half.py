"""local LC/T at the half point: n=2r, strictly SBO pairs, k in [2,2+eps]; anneal to few partitions of E into two common bases, then test T exactly there (and globally)."""
from fan import *
def parts(n,A,B):
    q=set(A)&set(B); N=(1<<n)-1; return sum(1 for b in q if N^b in q)//2
def halfT(n,A,B,eps=F(1,50),tmo=5000):
    L=Tee(n,A,B,tmo=tmo); L.S.add(L.k<=2+eps); r=L.runT(200); return r,L.it,len(L.Q)
PC=np.array([pc(i) for i in range(1<<12)])
def start(n,r):
    U=[b for b in range(1<<n) if pc(b)==r]; return U,U
if __name__=='__main__':
    seed,T,n=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); random.seed(seed); lib.seed(seed); r=n//2; X=list(start(n,r)); t0=time.time(); best=99; st=0
    def obj(X):
        p=parts(n,*X)
        if p==0: return None     # 1 not in 2Q
        S=np.arange(1<<n); Q=np.array(sorted(set(X[0])&set(X[1]))); QS=PC[Q[:,None]&S[None,:]]
        for M in X:
            R=np.zeros(1<<n,int)
            for b in M: R=np.maximum(R,PC[S&b])
            ti=(PC[:1<<n]==2*R)
            if (QS[:,ti]<R[ti]).any(): return None
        # x=1 must be relatively interior enough: every nontight flat has slack>=1 automatically (integers)
        return p
    cur=obj(X); tested=0; hist={}
    while time.time()-t0<T:
        i=random.random()<.5; Y=mv(n,r,X[i]); 
        if not Y: continue
        Z=list(X); Z[i]=Y; o=obj(Z)
        if o is None: continue
        if o>cur and random.random()>math.exp((cur-o)/1.): continue
        if defect(n,r,Y): continue
        X=Z; cur=o; st+=1
        if o<=(6 if n==8 else 14):
            res,it,nq=halfT(n,*X); tested+=1; hist[(o,it)]=hist.get((o,it),0)+1
            if res[0]!='PROVED': print('NOT',res,n,len(X[0]),*X[0],len(X[1]),*X[1],flush=True)
        if st%150==0: X=list(start(n,r)); cur=obj(X)
    print('END acc',st,'tested',tested,sorted(hist.items()))
