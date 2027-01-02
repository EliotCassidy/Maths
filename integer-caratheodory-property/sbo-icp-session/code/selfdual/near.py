"""Does the coordinate nearest to 0 or 1 always have a saturated split? Anneals failures of any coordinate towards small rank. args seed secs size"""
import sys,time,numpy as np
import split as dm; from split import *
rng=dm.rng; n=ns[0]; t0=time.time(); D4=[0,3,5,6,7,9,10,11,12,13,14]
def isdelta(F):
    G=set(F); return all(any(X^(1<<x)^(1<<y if y!=x else 0) in G for y in range(n) if (X^Y)>>y&1) for X in F for Y in F for x in range(n) if (X^Y)>>x&1)
def fam():
    while True:
        r=rng.random()
        if n==4 and r<.5: return D4
        if r<.35:   # by size
            ok={0,2,3}|{s for s in range(4,n+1) if rng.random()<.6}; F=[S for S in range(1<<n) if bin(S).count('1') in ok]
        elif r<.7 and n>4:  # principal minors of a matrix with no loops, odd characteristic
            p=rng.choice((3,5,7,101)); A=[[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(i):
                    if rng.random()<.85: A[i][j]=A[j][i]=rng.randint(1,p-1)
            F=[S for S in range(1<<n) if det([[A[i][j] for j in range(n) if S>>j&1] for i in range(n) if S>>i&1],p)]
        else: F=rand(n)[1]
        if len(F)>=n+2 and isdelta(F): return F
st=dict(fam=0,pts=0,anyfail=0,nearfail=0); rk={}
while time.time()-t0<secs:
    F=fam(); V,f=support(F,n)
    if np.linalg.matrix_rank(V-V[0])<n or not idp2(V,f,n): continue
    st['fam']+=1; cur=None
    for it in range(25):
        if cur is None or rng.random()<.3: w=np.array([rng.random()**4 for _ in F]); w/=w.sum()
        else: w=cur*np.array([rng.random()**rng.choice((0,.3)) for _ in F]); w/=w.sum()
        p=w@V; m=np.minimum(p,1-p)
        if m.min()<1e-3: continue
        st['pts']+=1
        for k,e in enumerate(np.argsort(m)):
            r,i=split(V,n,p,e,25)
            if r is None and split(V,n,p,e,250)[0] is None:
                st['anyfail']+=1; rk[k]=rk.get(k,0)+1; cur=w
                if k==0: st['nearfail']+=1; print('NEAREST FAILS',n,F,p.tolist(),flush=True)
print(n,st,'rank of failing coordinates by distance',rk)
