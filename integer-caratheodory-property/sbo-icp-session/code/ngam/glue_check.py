"""Test of Theorem U (product separations): builds the glued simplex exactly as in the proof and verifies it.
glue_check.py points seed"""
import sys, random
from sat import *
def pieces(B,E1,i,n):
    """bases of N^1, N^2 (level i, i+1) with the extra element coded as bit n"""
    a=[b for b in B if pc(b&E1) in (i,i+1)]; e=1<<n
    return sorted({b&E1|(0 if pc(b&E1)==i+1 else e) for b in a}), sorted({b&~E1|(e if pc(b&E1)==i+1 else 0) for b in a})
def glue(n,A,B,E1,p,seed):
    Qs=set(A)&set(B); a=sum(p[i] for i in range(n) if E1>>i&1); i=a.numerator//a.denominator
    if not any(pc(b&E1)==i+1 for b in Qs) : i-=1
    lam=a-i; e=1<<n
    out=[]
    for side,t in ((0,1-lam),(1,lam)):
        P1,P2=pieces(A,E1,i,n)[side],pieces(B,E1,i,n)[side]; Q=[b for b in P1 if b in set(P2)]; m=E1 if side==0 else ((1<<n)-1)&~E1
        q=[p[x] if m>>x&1 else F(0) for x in range(n)]+[t]
        f=find([b for b in Q if t<1 or b&e],q,n+1,400,seed) if t>0 else find([b for b in Q if not b&e],q,n+1,400,seed)
        if f is None: return 'piece not covered',side
        out.append(f)
    res=[]                                     # staircase inside each group
    for g in (0,1):
        U=[[v&~e,l] for v,l in zip(*out[0]) if (v>>n&1)==g]; V=[[v&~e,l] for v,l in zip(*out[1]) if (v>>n&1)==1-g]
        assert sum(l for _,l in U)==sum(l for _,l in V); x=y=0
        while x<len(U) and y<len(V):
            z=min(U[x][1],V[y][1]); res.append((U[x][0]|V[y][0],z)); U[x][1]-=z; V[y][1]-=z
            if U[x][1]==0: x+=1
            if y<len(V) and V[y][1]==0: y+=1
    vs=[v for v,_ in res]; assert all(v in Qs for v in vs),'glued set is not a common base'
    assert [sum(l for v,l in res if v>>x&1) for x in range(n)]==list(p) and sum(l for _,l in res)==1 and min(l for _,l in res)>0
    assert solve(vs,p,n) is not None; ok,ix=saturated(vs,n); assert ok,ix
    return 'ok',len(vs)
if __name__=='__main__':
    pts,seed=int(sys.argv[1]),int(sys.argv[2]); rg=random.Random(seed); AG=ag23(); V=vamos()
    P7a=lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)]); P7b=lines(7,[(0,1,3),(2,4,5),(2,3,6),(1,4,6),(0,5,6)])
    def rl(n,B): p=list(range(n)); rg.shuffle(p); return relabel(B,p)
    ex=[]
    n,A=dsum(9,AG,3,uniform(2,3)); ex.append(('T4(AG+U23) x T4(piAG+U23)',12,trunc(A,4),trunc(dsum(9,rl(9,AG),3,uniform(2,3))[1],4),0x1ff))
    ex.append(('T4(AG+U24) x T4(piAG+transv)',13,trunc(dsum(9,AG,4,uniform(2,4))[1],4),trunc(dsum(9,rl(9,AG),4,transversal([(0,1,2),(2,3)]))[1],4),0x1ff))
    ex.append(('AG+2AG x piAG+2pi\'AG',16,twosum(9,AG,8,9,AG,8)[1],twosum(9,rl(9,AG),8,9,rl(9,AG),8)[1],0xff))
    ex.append(('T5(P7a+P7a) x T5(P7b+P7b)',14,trunc(dsum(7,P7a,7,P7a)[1],5),trunc(dsum(7,P7b,7,rl(7,P7b))[1],5),0x7f))
    ex.append(('V8+2V8 x pairs+2pairs',14,twosum(8,V,7,8,V,7)[1],twosum(8,partition([(0,4),(1,5),(2,6),(3,7)]),7,8,partition([(0,2),(1,5),(4,6),(3,7)]),7)[1],0x7f))
    for nm,n,A,B,E1 in ex:
        Q=sorted(set(A)&set(B)); assert product_sep(n,A,E1) and product_sep(n,B,E1)
        c={}; sizes=[]
        for t in range(pts):
            k=rg.choice([4,8,n,2*n,4*n]); vs=[rg.choice(Q) for _ in range(k)]; w=[rg.choice([1,1,2,3,5]) for _ in vs]; s=sum(w)
            p=[F(sum(a for a,v in zip(w,vs) if v>>x&1),s) for x in range(n)]; r=glue(n,A,B,E1,p,t); c[r[0]]=c.get(r[0],0)+1; sizes.append(r[1])
        print(nm,'n',n,'r',pc(A[0]),'|M1|,|M2|',len(A),len(B),'common',len(Q),'dim Q',affdim(Q,n),'components',components(n,A),components(n,B),'result',c,'max simplex',max(sizes),flush=True)
    # controls
    K4=[b for b in uniform(3,6) if b not in (7,49,42,28)]; O=partition([(0,3),(1,4),(2,5)])
    for nm,n,A,B,E1,p in (('M(K4)+2U24 x pairs+2U24',8,twosum(6,K4,5,4,uniform(2,4),3)[1],twosum(6,O,5,4,uniform(2,4),3)[1],0x1f,[F(1,2)]*8),):
        Q=sorted(set(A)&set(B)); assert product_sep(n,A,E1) and product_sep(n,B,E1); f=minface(Q,p,n,A,B)
        print('CONTROL',nm,'glue:',glue(n,A,B,E1,p,1),'exhaustive over all simplices {index:count}:',exhaust(f,p,n))
    A=trunc(dsum(9,AG,3,uniform(2,3))[1],4); print('CONTROL non-product E1={0,1,2}+...: product_sep =',product_sep(12,A,0b111),product_sep(12,A,0b1111))
