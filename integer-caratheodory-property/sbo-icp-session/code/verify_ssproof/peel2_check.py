# Own exact test of Rule 2* (Peel 2*): common bases u,v in the minimal face, integers a,b>0 with a+b<k, (kp-au-bv) in (k-a-b)Q and the
# inequalities vanishing there have 2x2 minors (h(u),h(v)) with gcd 1. (gcd 1 forces a,b integral.) usage: peel2_check.py case maxpairs(0=all)
import sys,random
from math import gcd
from peel_check import *
def data(n,M1,M2,w,k):
    N=1<<n; S=np.arange(N); Q=sorted(set(M1)&set(M2)); R=[rank(M1,n),rank(M2,n)]; x=sum(((S>>i&1)*w[i] for i in range(n)),np.zeros(N,int))
    sl=np.concatenate([np.array(w)]+[(r*k-x)[1:] for r in R]); assert sl.min()>=0
    HH=np.concatenate([np.array([[b>>i&1 for i in range(n)] for b in Q])]+[np.array([(r-pc[S&b])[1:] for b in Q]) for r in R],axis=1).astype(np.int8)
    mf=~((HH[:,sl==0]>0).any(1)); HH=HH[mf]; Q=[b for b,o in zip(Q,mf) if o]
    C,ix=np.unique(HH,axis=1,return_inverse=True); s=np.full(C.shape[1],1<<40); np.minimum.at(s,ix.ravel(),sl); return Q,C.astype(np.int64),s
def pair(cu,cv,s,k):
    key=cu*16+cv; c=np.full(256,1<<40); np.minimum.at(c,key,s); L=[(i>>4,i&15,int(c[i])) for i in range(1,256) if c[i]<1<<40]
    for i,(p,q,t) in enumerate(L):
        for (p2,q2,t2) in L[:i]:
            d=p*q2-q*p2
            if d==0: continue
            a,b=t*q2-q*t2,p*t2-t*p2
            if a%d or b%d: continue
            a//=d; b//=d
            if a<=0 or b<=0 or a+b>=k or any(x*a+y*b>z for x,y,z in L): continue
            T=[(x,y) for x,y,z in L if x*a+y*b==z]; g=0
            for x in T:
                for y in T: g=gcd(g,x[0]*y[1]-x[1]*y[0])
            if g==1: return a,b,T
def go(name,n,M1,M2,w,k,mx):
    Q,C,s=data(n,M1,M2,w,k); P=[(i,j) for i in range(len(Q)) for j in range(i)]; random.Random(0).shuffle(P); P=P[:mx or None]; good=0; first=None
    for i,j in P:
        z=pair(C[i],C[j],s,k)
        if z: good+=1; first=first or (Q[i],Q[j])+z
    print(f"{name}: pairs tested {len(P)}, Rule 2* applies for {good}; first (u,v,a,b,tight (h(u),h(v))) {first}",flush=True)
c=sys.argv[1]; mx=int(sys.argv[2]); w,k=[108]*7+[7*x for x in W8],252
if c=='nongam': go('non-gammoid sum',15,ds(A7,TA),ds(B7,TB),w,k,mx)
if c=='gam': go('gammoid sum',15,ds(G1,TA),ds(G2,TB),w,k,mx)
if c=='free': go('connected free products',15,free(A7,TA,7,8),free(B7,TB,7,8),w,k,mx)
if c=='single9': go('n=9 r=4',9,lst('single9.py','A'),lst('single9.py','B'),[4]+[3]*8,7,mx)
if c=='ctrl':
    K4=[b for b in U(6,3) if b not in (7,49,42,28)]; O=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
    for m in (1,3,6): go(f'M(K4) x pairs centroid, k={2*m}',6,K4,O,[m]*6,2*m,0)
    go('P7 alone',7,A7,B7,[3]*7,7,0)
