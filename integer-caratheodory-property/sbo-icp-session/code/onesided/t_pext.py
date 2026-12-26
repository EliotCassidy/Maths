"""t_pext.py sbo seed count : Theorem 4 (free extensions, truncations) and Lemma 4a (principal extension keeps SBO) on random matroids and on SBO ones.
For a hyperplane H of M: free extension M+g splits at S=H+g, k=r-1 into M+_H g and T_r(M|H + g + U_{1,E-H}); the truncation T(M) splits at S=H, k=r-2 into T_H(M)=(M+_H g)/g and T_{r-1}(M|H + U_{1,E-H}).
Also counts how often the analogous split of M+_F g for a smaller flat F (S = F'+g, F' a hyperplane of M|F) has a product level: it need not."""
import sys, random, collections
from olib import *
from rigid import sbo
rg=random.Random(int(sys.argv[2])); c=collections.Counter(); tests=[]
SB=[(9,ag23()),(8,vamos()),(7,lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)])),(8,minor(9,ag23(),0,1<<8)[1])]
def sub(m,keep): return sum(1<<j for j,i in enumerate(keep) if m>>i&1)
for it in range(int(sys.argv[3])):
    if it%4==0: n,M=rg.choice(SB)
    else: n=rg.choice([6,7,8]); M=rnd_linear(rg,n,rg.choice([3,3,4]),rg.choice([2,3,5,7]))
    r=pc(M[0]); full=(1<<n)-1; R=rank_table(n,M); cl=lambda S:sum(1<<x for x in range(n) if R[S|1<<x]==R[S])
    H=cl(rg.choice(M)&~(1<<n)); b=rg.choice(M); H=cl(b&(b-1)); assert R[H]==r-1
    m,E=freeext(n,M); S=H|1<<n; a,b,q=levels(E,S)[r-1]; assert len(a)*len(b)==q
    lo,up=halves(E,S,r-1); assert sorted(lo)==sorted(principal(n,M,H)[1])
    kp=[x for x in range(n) if H>>x&1]; ot=[x for x in range(n) if not H>>x&1]
    n1,N=dsum(len(kp),sorted({sub(b&H,kp) for b in M if pc(b&H)==r-1}),1,uniform(1,1)); n1,N=dsum(n1,N,len(ot),uniform(1,len(ot))); N=trunc(N,r); assert relabel(N,kp+[n]+ot)==sorted(up)
    c['free extension: both formulas']+=1; c['free extension: both halves proper',len(lo)<len(E) and len(up)<len(E)]+=1
    T=trunc(M,r-1); lv=levels(T,H); assert len(lv[r-2][0])*len(lv[r-2][1])==lv[r-2][2]; lo,up=halves(T,H,r-2)
    assert set(lo)=={b&~(1<<x) for b in M for x in kp if b>>x&1}
    n1,N=dsum(len(kp),sorted({sub(b&H,kp) for b in M if pc(b&H)==r-1}),len(ot),uniform(1,len(ot))); assert relabel(trunc(N,r-1),kp+ot)==sorted(up); c['truncation: both formulas']+=1
    F_=cl(rg.randrange(1,full+1))
    if 2<=R[F_]<r:
        Fp=0; els=[x for x in range(n) if F_>>x&1]; rg.shuffle(els)
        for x in els:
            if R[cl(Fp|1<<x)]<R[F_]: Fp=cl(Fp|1<<x)&F_
        m,E=principal(n,M,F_); lv=levels(E,Fp|1<<n); a,b,q=lv[R[Fp]]; c['smaller flat F: level is a product',len(a)*len(b)==q]+=1
        if it%4==0 and len(tests)<60: tests.append((m,E))
res=sum((sbo(sys.argv[1],a,[b]) for a,b in tests),[]); c['M SBO, principal extension SBO',all(res)]+=len(res)
for k,v in sorted(c.items(),key=str): print(k,v)
