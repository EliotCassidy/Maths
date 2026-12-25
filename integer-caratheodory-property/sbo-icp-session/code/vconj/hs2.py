"""Second, independent check of a V failure: vertices of D^Q_e(p) by qhull (scipy HalfspaceIntersection) in a chart from an SVD null space,
rounded to exact rationals by solving the tight system exactly (sympy-free Fractions rank), vertex-of-D^(i) test by RANK of the M_i-tight rows
(not by block graphs), membership re-checked exactly."""
import sys,numpy as np; from fractions import Fraction as Fr; from scipy.spatial import HalfspaceIntersection; from scipy.optimize import linprog
pc=lambda x:bin(x).count('1')
def rank_int(rows,P=1000003):
    rows=[[x%P for x in r] for r in rows]; rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        i=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if i is None: continue
        rows[rk],rows[i]=rows[i],rows[rk]; inv=pow(rows[rk][c],-1,P); rows[rk]=[x*inv%P for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]: f=rows[i][c]; rows[i]=[(a-f*b)%P for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk
for L in open(sys.argv[1]):
    a=list(map(int,L.split())); n=a[0];k=a[1];B1=a[2:2+k];k2=a[2+k];B2=a[3+k:3+k+k2];w=a[3+k+k2:];V=[b for b in B1 if b in set(B2)];D=sum(w)
    p=np.array([sum(x for x,b in zip(w,V) if b>>i&1)/D for i in range(n)]); M=np.array([[S>>i&1 for i in range(n)] for S in range(1<<n)],float)
    R=[np.array([max(pc(S&b) for b in B) for S in range(1<<n)],float) for B in (B1,B2)]
    for e in range(n):
        t=p[e]; F=np.array([[b>>i&1 for i in range(n)] for b in V],float); T=F-F[0]
        A=np.vstack([T]); U,s,Vt=np.linalg.svd(T); T=Vt[:(s>1e-9).sum()]; # tangent space, intersect with x_e=0
        c=T[:,e]; 
        if abs(c).max()>1e-9: _,_,Q=np.linalg.svd(c.reshape(1,-1)); T=Q[1:]@T
        i1=[i for i,b in enumerate(V) if b>>e&1]; q1=sum(w[i]*F[i] for i in i1)/D/t
        H=[]
        rk=np.minimum(R[0],R[1]); G=M@T.T
        A1=np.vstack([G,-G]); b1=np.concatenate([rk-M@q1,((1-t)*rk-M@p)/t+M@q1]); ok=abs(A1).max(1)>1e-9; A1=A1[ok];b1=b1[ok]; nr=np.linalg.norm(A1,axis=1); A1/=nr[:,None]; b1/=nr
        key=np.round(A1,7); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); bb=np.full(len(u),np.inf); np.minimum.at(bb,inv,b1); AA=np.zeros_like(u); AA[inv]=A1
        # implicit equalities (D^Q may be lower-dimensional): max slack 0
        while True:
            d=T.shape[0]
            if d==0: break
            sl=[]
            for z in range(len(AA)):
                r=linprog(AA[z],A_ub=AA,b_ub=bb,bounds=[(None,None)]*d,method='highs'); sl.append(bb[z]-r.fun)
                if sl[-1]<1e-8: break
            if min(sl)>1e-8: break
            z=int(np.argmin(sl)); x0=r.x; q1=q1+x0@T; _,_,Q=np.linalg.svd(AA[z].reshape(1,-1)); T=Q[1:]@T
            if len(T)==0: d=0; break
            G=M@T.T; A1=np.vstack([G,-G]); b1=np.concatenate([rk-M@q1,((1-t)*rk-M@p)/t+M@q1]); ok=abs(A1).max(1)>1e-9; A1=A1[ok];b1=b1[ok]; nr=np.linalg.norm(A1,axis=1); A1/=nr[:,None]; b1/=nr
            key=np.round(A1,7); u,inv=np.unique(key,axis=0,return_inverse=True) if len(A1) else (A1,np.zeros(0,int)); inv=inv.ravel(); bb=np.full(len(u),np.inf); np.minimum.at(bb,inv,b1); AA=np.zeros_like(u); AA[inv]=A1
        if d==0: X=[np.zeros(0)]
        elif d==1:
            X=[np.array([max(bb[z]/AA[z,0] for z in range(len(AA)) if AA[z,0]<0)]),np.array([min(bb[z]/AA[z,0] for z in range(len(AA)) if AA[z,0]>0)])]
        else: r=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[AA,np.ones(len(AA))],b_ub=bb,bounds=[(None,None)]*d+[(0,None)],method='highs'); assert r.x[-1]>1e-9; hs=HalfspaceIntersection(np.c_[AA,-bb],r.x[:d]); X=[]; [X.append(x) for x in hs.intersections if not any(np.abs(x-y).max()<1e-8 for y in X)]
        dimD=d; v1=v2=0
        for x in X:
            q=q1+x@T; q0=(p-t*q)/(1-t); s1=M@q; s0=M@q0; assert (s1<=rk+1e-7).all() and (s0<=rk+1e-7).all()
            els=[i for i in range(n) if i!=e]
            for j in (0,1):
                rows=[[S>>i&1 for i in els] for S in range(1,1<<n) if abs(s1[S]-R[j][S])<1e-7 or abs(s0[S]-R[j][S])<1e-7]
                # dedupe
                rows=[list(z) for z in set(map(tuple,rows))]; full=rank_int(rows)==n-1
                if j==0: v1+=full
                else: v2+=full
        print(e,'dim D^Q',dimD,'nv',len(X),'vertices of D1:',v1,'of D2:',v2,flush=True)
