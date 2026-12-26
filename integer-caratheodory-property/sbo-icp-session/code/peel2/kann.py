"""raise the scale k=1/m at which NO single base is feasible, over strictly SBO pairs (exact z3 per step); T is tested on every new record"""
from fan import *
from sing import Sing
def blockedk(n,A,B,c,tmo=4000):
    if len(set(A)&set(B))<4: return None
    try: L=Sing(n,A,B,tmo=tmo)
    except ValueError: return None
    L.S.add(L.k>=c); r=L.run(maxit=300); return (F(r[1][1]),r[1][0]) if r[0]=='FAIL' else None
if __name__=='__main__':
    seed,T=int(sys.argv[1]),float(sys.argv[2]); random.seed(seed); lib.seed(seed); src=[l.split(' p ')[0] for l in open(sys.argv[3])]
    t0=time.time(); G=F(0); st=0; nT=0
    while time.time()-t0<T:
        n,A,B=read(random.choice(src)); r=pc(A[0]); 
        if len(sys.argv)>4 and random.random()<.6:   # enlarge by a free or parallel-type component then connect by moves
            m,q=random.choice([(2,1),(3,1),(3,2)]); U=[b for b in range(1<<m) if pc(b)==q]; A=dsum(n,A,m,U); B=dsum(n,B,m,U); n+=m; r+=q
        c=F(9,4); w=blockedk(n,A,B,c)
        if not w: continue
        c=w[0]; last=time.time(); 
        while time.time()-last<60 and time.time()-t0<T:
            i=random.random()<.5; Y=mv(n,r,[A,B][i]); 
            if not Y or defect(n,r,Y): continue
            Z=[A,B]; Z[i]=Y; st+=1; w=blockedk(n,*Z,c-F(1,20) if random.random()<.3 else c+random.choice([F(1,500),F(1,40),F(1,40),F(1,12)]))
            if not w: continue
            A,B=Z
            if w[0]>c: last=time.time()
            c=w[0]
            if c>G:
                G=c; res=Tee(n,A,B,tmo=10000).runT(300)[0]; nT+=1; print(round(time.time()-t0),'k',float(c),'T',res,n,len(A),*A,len(B),*B,'p',*w[1],flush=True)
    print('END',st,'max k',float(G),nT)
