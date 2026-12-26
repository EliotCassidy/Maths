"""walk over strictly SBO pairs maximising the number of rule instances the exact T-prover needs (its iterations, one instance per iteration); every pair visited is a full exact test of T."""
from fan import *
def score(n,A,B):
    if len(set(A)&set(B))<4: return None
    L=Tee(n,A,B,tmo=8000); of=L.findT; L.findT=lambda sv,t,maxn=8,rng=random: of(sv,t,1,random.Random(7)); r=L.runT(400,rng=random.Random(3)); return r,L.it
if __name__=='__main__':
    seed,T=int(sys.argv[1]),float(sys.argv[2]); random.seed(seed); lib.seed(seed); src=[l for l in open(sys.argv[3]) if l.strip()]; t0=time.time(); G=0; nT=0; from collections import Counter; C=Counter()
    while time.time()-t0<T:
        n,A,B=read(random.choice(src)); r=pc(A[0]); s=score(n,A,B); nT+=1
        if not s: continue
        cur=s[1]; t1=time.time()
        while time.time()-t1<T/6 and time.time()-t0<T:
            i=random.random()<.5; Y=mv(n,r,[A,B][i])
            if not Y or defect(n,r,Y): continue
            Z=[A,B]; Z[i]=Y; s=score(n,*Z); 
            if not s: continue
            nT+=1; C[s[0][0]]+=1
            if s[0][0]!='PROVED': print('NOT',s[0],n,len(Z[0]),*Z[0],len(Z[1]),*Z[1],flush=True)
            if s[1]>=cur or random.random()<math.exp((s[1]-cur)/1.5): A,B=Z; cur=s[1]
            if cur>G: G=cur; print(round(time.time()-t0),'instances',G,n,r,len(A),*A,len(B),*B,flush=True)
    print('END',nT,dict(C),'max instances',G)
