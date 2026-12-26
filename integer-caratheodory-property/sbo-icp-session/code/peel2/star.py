"""adversarial: strictly SBO pairs (n=2r) containing the 'star' of 5 common bases A, v_y = B-y'+y (y=1..4) but not B; few common bases; T and kappa<=2 at p=(2^4,3^4)/5 tested exactly."""
from fan import *
from allf import AllF
def main(seed,T):
    random.seed(seed); lib.seed(seed); n,r=8,4; A0=15; Bb=240; V=[Bb^(1<<(4+y))|(1<<y) for y in range(4)]; need=[A0]+V
    U=[b for b in range(256) if pc(b)==4]; X=[U,U]; t0=time.time(); cur=len(U); best=99; seen=set(); nT=0; bad=0; c5=0
    while time.time()-t0<T:
        i=random.random()<.5; Y=mv(n,r,X[i])
        if not Y or any(v not in Y for v in need): continue
        Z=list(X); Z[i]=Y; q=set(Z[0])&set(Z[1]); o=len(q)+(15 if Bb in q else 0)
        if o>cur and random.random()>math.exp((cur-o)/1.5): continue
        if defect(n,r,Y): continue
        X=Z; cur=o
        if o<=max(best+3,20):
            key=(tuple(X[0]),tuple(X[1]))
            if key in seen: continue
            seen.add(key); nT+=1; res=Tee(n,*X,tmo=10000).runT(300)
            if o<best: best=o; print(round(time.time()-t0),'|Q|',o,res[0],len(X[0]),*X[0],len(X[1]),*X[1],flush=True)
            if res[0]!='PROVED': print('NOT',res,n,len(X[0]),*X[0],len(X[1]),*X[1],flush=True); bad+=1
        if random.random()<.0005: X=[U,U]; cur=70
    print('END best |Q|',best,'T tests',nT,'bad',bad)
main(int(sys.argv[1]),float(sys.argv[2]))
