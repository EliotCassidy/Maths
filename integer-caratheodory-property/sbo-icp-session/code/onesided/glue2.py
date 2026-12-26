"""Theorem 5 (one-sided separations): the construction of the proof, and an exact check of its result.
glue2.py points seed"""
import sys, random
from olib import *
from sat import find, minface, exhaust
def pieces(n,A,B,E1,comps,low,j,flip):
    """A: bases of M1 (E1 a product separation), B: bases of M2 = sum over comps (masks) + summands inside a side.
    comps = crossing summands with fractional level, low[c] = floor of the level of c. New elements: bit n+c.
    flip=False: levels j=sum low (state 0) and j+1 (one c is up). flip=True: j+1 = all up, j = all but one up. Returns the two pairs (N1,N2),(N1',N2')."""
    E2=((1<<n)-1)&~E1; t=len(comps); F=((1<<t)-1)<<n; lv=lambda b:pc(b&E1)
    fs=[1<<(n+c) for c in range(t)]
    # side 1: f_c present iff c is at its LOW level; side 2: f_c present iff c is at its HIGH level
    N1=set(); N1b=set()
    for b in A:
        if lv(b) not in (j,j+1): continue
        up=(1 if lv(b)==j+1 else 0) if not flip else (t if lv(b)==j+1 else t-1)      # number of summands at the high level
        for c in itertools.combinations(range(t),up):
            U=sum(fs[x] for x in c); N1.add(b&E1|F&~U); N1b.add(b&E2|U)
    N2=set(); N2b=set()
    for b in B:
        U=0
        for c in range(t):
            d=pc(b&E1&comps[c])-low[c]
            if d not in (0,1): break
            U|=fs[c]*d
        else: N2.add(b&E1|F&~U); N2b.add(b&E2|U)
    return (sorted(N1),sorted(N2)),(sorted(N1b),sorted(N2b))
import itertools
def glue(n,A,B,E1,summands,p,seed):
    """returns status, number of vertices, t, s"""
    val=lambda m: sum(p[i] for i in range(n) if m>>i&1)
    cr=[c for c in summands if c&E1 and c&~E1]; fl=[c for c in cr if val(c&E1).denominator>1]; low=[int(val(c&E1)) for c in fl]
    t=len(fl); s=sum((val(c&E1)-l for c,l in zip(fl,low)),F(0)); base=val(E1)-s; assert base.denominator==1; base=int(base)
    if s<=1: flip,j=False,base
    elif s>=t-1: flip,j=True,base+t-1
    else: return 'middle slab',0,t,s
    B0=[b for b in B if all(pc(b&E1&c)==val(c&E1) for c in cr if c not in fl)]      # summands of integral level: that level only
    P=pieces(n,A,B0,E1,fl,low,j,flip); out=[]; m=n+t
    for side in (0,1):
        X,Y=P[side]; q=[p[x] if (E1 if side==0 else ~E1)>>x&1 else F(0) for x in range(n)]+[(1-(val(c&E1)-l) if side==0 else val(c&E1)-l) for c,l in zip(fl,low)]
        SY=set(Y); Q=[b for b in X if b in SY and all(q[i]>0 or not b>>i&1 for i in range(m)) and all(q[i]<1 or b>>i&1 for i in range(m))]
        f=find(Q,q,m,400,seed)
        if f is None: return 'piece not covered',side,t,s
        out.append(f)
    res=[]; E=(1<<n)-1; T=((1<<t)-1)<<n; G={}
    for v,l in zip(*out[0]): G.setdefault((v&T)^T,([],[]))[0].append([v&E,l])
    for v,l in zip(*out[1]): G.setdefault(v&T,([],[]))[1].append([v&E,l])
    for U,V in G.values():
        assert sum(l for _,l in U)==sum(l for _,l in V),'state weights differ'
        x=y=0
        while x<len(U) and y<len(V):
            z=min(U[x][1],V[y][1]); res.append((U[x][0]|V[y][0],z)); U[x][1]-=z; V[y][1]-=z
            if U[x][1]==0: x+=1
            if V[y][1]==0: y+=1
    vs=[v for v,_ in res]; SA,SB=set(A),set(B); assert all(v in SA and v in SB for v in vs),'not a common base'
    assert min(l for _,l in res)>0 and sum(l for _,l in res)==1 and all(sum(l for v,l in res if v>>x&1)==p[x] for x in range(n))
    ok,ix=saturated(vs,n); assert ok,ix
    return 'ok',len(vs),t,s
def rpoint(rg,Q,n):
    k=rg.choice([3,5,8,n,2*n]); vs=[rg.choice(Q) for _ in range(k)]; w=[rg.choice([1,1,2,3,5,8]) for _ in vs]; s=sum(w)
    return [F(sum(a for a,v in zip(w,vs) if v>>x&1),s) for x in range(n)]
AG=ag23(); ML=minor(9,AG,0,1<<8)[1]; P7=lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)]); msk=lambda l:sum(1<<x for x in l)
def examples():
    ex=[]
    n,A=twosum(9,AG,8,9,AG,8); bl=[(0,4),(1,5,6),(2,8,9),(3,7,10,11),(12,13,14,15)]; ex.append(('X1 = AG 2sum AG x partition',n,A,partition(bl),0xff,[msk(b) for b in bl]))
    n,A=twosum(8,ML,7,8,ML,7); bl=[(0,4),(1,5),(2,7,8),(3,6,9),(10,11,12,13)]; ex.append(('X2 = ML 2sum ML x partition',n,A,partition(bl),0x7f,[msk(b) for b in bl]))
    n,A=dsum(9,AG,9,AG); A=trunc(A,5); bl=[(0,4,8),(1,5),(2,6,9,10),(3,7,11,12),(13,14,15,16,17)]; ex.append(('X3 = T5(AG+AG) x partition',n,A,partition(bl),0x1ff,[msk(b) for b in bl]))
    n,A=dsum(9,AG,9,AG); A=trunc(A,5)      # M2 = L1 + L2, L1 = T3(P7+U22) a non-gammoid, L2 = T2(U27+U22): L1 on 0..6 | 9,10 ; L2 on 7,8 | 11..17
    L1=trunc(dsum(7,P7,2,uniform(2,2))[1],3); L1=relabel(L1,[0,1,2,3,4,5,6,9,10]); L2=trunc(dsum(7,trunc(P7,2),2,uniform(2,2))[1],2); L2=relabel(L2,[11,12,13,14,15,16,17,7,8])
    c1=msk(range(7))|msk((9,10)); c2=((1<<18)-1)&~c1; ex.append(('X4 = T5(AG+AG) x (L1+L2)',18,A,sorted(a|b for a in L1 for b in L2),0x1ff,[c1,c2]))
    return ex
if __name__=='__main__':
    pts,seed=int(sys.argv[1]),int(sys.argv[2]); rg=random.Random(seed)
    for nm,n,A,B,E1,sm in examples():
        SB=set(B); Q=[b for b in A if b in SB]; assert product_sep(n,A,E1) and not product_sep(n,B,E1); c={}; mx=0
        for i in range(pts):
            r=glue(n,A,B,E1,sm,rpoint(rg,Q,n),i); c[r[0],'t=%d'%r[2]]=c.get((r[0],'t=%d'%r[2]),0)+1; mx=max(mx,r[1])
        print(nm,'n',n,'r',pc(A[0]),'bases',len(A),len(B),'common',len(Q),'dim Q',affdim(Q,n),'result',c,'max simplex',mx,flush=True)
    # control: M(K4) glued on one side only; the piece is M(K4) with one point replaced by a series or parallel pair
    K4=[b for b in uniform(3,6) if b not in (7,49,42,28)]; n,A=twosum(6,K4,5,5,uniform(2,5),4)      # elements 0..4 = K4 minus point 5, 5..8 = U_{2,5} minus a point
    for bl in ([(0,3),(1,4,5),(2,6),(7,8)],[(0,3),(1,4),(2,5,6),(7,8)],[(0,3),(1,5),(4,6),(2,7,8)]):
        B=partition(bl); S=set(B); Q=[b for b in A if b in S]; c={}
        for i in range(60):
            p=rpoint(rg,Q,n) if i else [F(sum(b>>x&1 for b in Q),len(Q)) for x in range(n)]
            r=glue(n,A,B,0x1f,[msk(b) for b in bl],p,i); c[r[0],r[2]]=c.get((r[0],r[2]),0)+1
        for q in ([F(1,2)]*5+[F(1,4)]*4,[F(1,2)]*5+[F(1,2),0,F(1,2),F(1,2)][:4]):
            try:
                f=minface(Q,q,n,A,B); r=glue(n,A,B,0x1f,[msk(b) for b in bl],q,1); print('   point',[str(x) for x in q],'glue',r,'exhaustive {index:count}',exhaust(f,q,n,3*10**5) if f else None)
            except AssertionError: pass
        print('CONTROL K4 2sum U25, blocks',bl,'dim',affdim(Q,n),c)
