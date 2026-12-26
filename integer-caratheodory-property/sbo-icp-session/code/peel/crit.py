"""checks of Theorem C1 (at most one critical non-tight flat => Rule 1) and Prop C2 (rank 3, f=x_e, one critical line per side => Rule 1 or 2) on arbitrary (also non-SBO) pairs, interior and boundary points; exact integers."""
import sys,random; from pt import *
from collections import Counter
rng=random.Random(5)
def randmat(n,r):
    while True:
        L=[]; 
        for _ in range(rng.randrange(0,7)):
            q=rng.randrange(1,r); S=sum(1<<i for i in rng.sample(range(n),rng.randrange(q+1,min(n-1,q+3)+1))); L.append((S,q))
        B=[b for b in range(1<<n) if pc(b)==r and all(pc(b&S)<=q for S,q in L)]
        s=set(B)
        if B and all(any((a&~(1<<x))|1<<y in s for y in range(n) if (b&~a)>>y&1) for a in B for b in B for x in range(n) if (a&~b)>>x&1): return B
def fl(B,n): return flats(B,n)
def test(n,A,B,w,k,cnt):
    S=[i for i in range(n) if w[i]]; r=pc(A[0]); wt=lambda X:sum(w[i] for i in range(n) if X>>i&1)
    fs=[fl(A,n),fl(B,n)]; Q=[a for a in A if a in set(B) and all(w[i] for i in range(n) if a>>i&1)]
    FL=[(X,q,j) for j in (0,1) for X,q in fs[j].items()]; tight=[(X,q) for X,q,j in FL if wt(X)==q*k and q]
    face=[v for v in Q if all(pc(v&X)==q for X,q in tight)]
    bits=[(w[i],'x',1<<i) for i in S]+[(k-wt(X),'c',X) for X,q,j in FL if q==1 and wt(X)<k]; m=min(bits)[0]
    crit={}
    for X,q,j in FL:
        if q>=2 and wt(X)<q*k and wt(X)-q*k+q*m>0: crit[(X&sum(1<<i for i in S),q,j)]=wt(X)-q*k+q*m
    if any(w[i]>=k for i in S): return
    for b,ty,X in bits:
        if b!=m: continue
        E=[v for v in face if (v&X if ty=='x' else not v&X)]; ok=any(all(m*pc(v&Y)>=d for (Y,q,j),d in crit.items()) for v in E)
        c=len(crit); cnt[(min(c,3),'Rule1' if ok else 'no')]+=1
        if c<=1: assert ok
        if c==2 and r==3 and ty=='x' and len({j for _,_,j in crit})==2 and not ok:
            (Y,_,_),(Z,_,_)=crit; dY,dZ=crit.values(); good=False
            for u in E:
                for v in E:
                    a,b2,c1,d1=pc(u&Y),pc(v&Y),pc(u&Z),pc(v&Z)
                    if a==b2+1:
                        l=dY-m*b2
                        if 0<=l<=m and l*c1+(m-l)*d1>=dZ: good=True
                    if c1==d1+1:
                        l=dZ-m*d1
                        if 0<=l<=m and l*a+(m-l)*b2>=dY: good=True
            cnt['C2 '+str(good)]+=1; assert good
import time
def rank3(n):
    """random simple-ish rank-3 matroid: random triples/4-sets as lines pairwise meeting in <=1 point, plus an optional parallel pair"""
    while True:
        L=[]
        for _ in range(30):
            X=sum(1<<i for i in rng.sample(range(n),rng.choice((3,3,4))))
            if all(pc(X&Y)<=1 for Y in L): L.append(X)
            if len(L)>=rng.randrange(1,6): break
        P=sum(1<<i for i in rng.sample(range(n),2)) if rng.random()<.5 else 0
        B=[b for b in range(1<<n) if pc(b)==3 and all(pc(b&X)<=2 for X in L) and (not P or b&P!=P)]; s=set(B)
        if B and all(any((a&~(1<<x))|1<<y in s for y in range(n) if (b&~a)>>y&1) for a in B for b in B for x in range(n) if (a&~b)>>x&1): return B
def main2(T):
    cnt=Counter(); t=time.time()
    while time.time()-t<T:
        n=rng.randrange(5,8); A,B=rank3(n),rank3(n); Q=[a for a in A if a in set(B)]
        if len(Q)<3: continue
        for _ in range(40):
            c=[rng.randrange(1,12) for _ in range(rng.randrange(2,6))]; vs=[rng.choice(Q) for _ in c]; k=sum(c); test(n,A,B,[sum(x for x,v in zip(c,vs) if v>>i&1) for i in range(n)],k,cnt)
    print('rank 3',dict(cnt))
cnt=Counter(); import time; t=time.time()
while time.time()-t<30:
    r=rng.choice((3,3,3,4)); n=rng.randrange(2*r-1,2*r+2); A,B=randmat(n,r),randmat(n,r); Q=[a for a in A if a in set(B)]
    if len(Q)<3: continue
    for _ in range(12):
        c=[rng.randrange(1,12) for _ in range(rng.randrange(2,7))]; vs=[rng.choice(Q) for _ in c]; k=sum(c); w=[sum(x for x,v in zip(c,vs) if v>>i&1) for i in range(n)]; test(n,A,B,w,k,cnt)
print(dict(cnt))
U=[b for b in range(64) if pc(b)==3]; K4=[b for b in U if b not in (7,49,42,28)]; op=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]; c2=Counter(); test(6,K4,op,[1]*6,2,c2); print('control K4 x pairs at 1/2',dict(c2))
main2(70)
