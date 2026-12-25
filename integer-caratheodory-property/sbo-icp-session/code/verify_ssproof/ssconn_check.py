# Independent check of the SS-conn report (Lemma G, Cor G1 / Conjecture V, Prop B index formula).
# Pair (M1, M2), Q = B(M1) ∩ B(M2), random p in relint Q. For each fractional e, sample vertices of D^Q_e(p) by LPs
# with generic objectives linear in q1. For each vertex:
#   ind  = split index for the pair (tight rows of M1 and M2)              [splitlat]
#   V2   = it is a vertex of D^{B(M2)}_e(p)  (T0^P ∩ T1^P = 0 with M2-tight rows only); V1 likewise for M1
#   Lemma G / Cor G1 claim: V1 or V2  ⇒  ind == 1
#   Prop B claim (M1 sparse paving, single-tight case): ind == |det(c_j(H_i))|, Z = T0^{P2} ∩ T1^{P2}
# Per p we record whether Conjecture V was witnessed (some e, some sampled vertex with V1 or V2) and whether Lemma SS
# was witnessed (some e, some vertex with ind 1). Sampling: a miss is not a refutation.
import sys, random, itertools, numpy as np
from collections import Counter
from scipy.optimize import linprog
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w'); sys.path.insert(1,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
import splitlat as S
from sbo_strict import is_matroid, is_sbo
rng=random.Random(int(sys.argv[1])); NI=int(sys.argv[2]); NP=int(sys.argv[3]); KIND=sys.argv[4]
def mask(s): return sum(1<<i for i in s)
def bits(m,n): return [i for i in range(n) if m>>i&1]
def vamos():
    P=[(0,1),(2,3),(4,5),(6,7)]; CH={mask(P[i]+P[j]) for i,j in itertools.combinations(range(4),2) if (i,j)!=(2,3)}
    return [mask(c) for c in itertools.combinations(range(8),4) if mask(c) not in CH]
def perm(B,n):
    s=list(range(n)); rng.shuffle(s); return [sum(1<<s[i] for i in range(n) if b>>i&1) for b in B]
def sparse_sbo(n,r):
    while True:
        X=[]
        for c in rng.sample(list(itertools.combinations(range(n),r)),40):
            if all(len(set(c)^set(x))>=4 for x in X) and rng.random()<0.7: X.append(c)
        Xm={mask(x) for x in X}; B=[mask(c) for c in itertools.combinations(range(n),r) if mask(c) not in Xm]
        if len(X)>=3 and is_sbo(B,n): return B
def k4():  # edges 0..5 of K4 on vertices a,b,c,d: 0=ab 1=cd 2=ac 3=bd 4=ad 5=bc (opposite pairs (0,1),(2,3),(4,5))
    E=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
    def forest(c):
        par=list(range(4))
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for i in c:
            a,b=f(E[i][0]),f(E[i][1])
            if a==b: return False
            par[a]=b
        return True
    return [mask(c) for c in itertools.combinations(range(6),3) if forest(c)]
if KIND=='ctrl':
    n,r=6,3; M1=k4(); M2=[mask(c) for c in itertools.product((0,1),(2,3),(4,5))]
for it in range(NI):
    if KIND=='vv': n,r=8,4; M1=vamos(); M2=perm(vamos(),8)
    elif KIND=='vs': n,r=8,4; M1=vamos(); M2=perm(sparse_sbo(8,4),8)
    elif KIND=='sv': n,r=8,4; M1=sparse_sbo(8,4); M2=perm(vamos(),8)
    assert is_matroid(M1,n) and is_matroid(M2,n)
    sbo=(is_sbo(M1,n),is_sbo(M2,n))
    BQ=sorted(set(M1)&set(M2))
    if len(BQ)<3: continue
    V=np.array([[b>>i&1 for i in range(n)] for b in BQ],dtype=float); dimQ=np.linalg.matrix_rank(V-V[0])
    r1,r2=S.ranks(M1,n),S.ranks(M2,n)
    CH=[c for c in map(mask,itertools.combinations(range(n),r)) if c not in set(M1)]  # circuit-hyperplanes (M1 sparse paving)
    tot=Counter()
    for _ in range(NP):
        if KIND=='ctrl': p=V.mean(0)
        else: w=np.array([rng.random()+0.05 for _ in BQ]); w/=w.sum(); p=w@V
        gotV=gotSS=False
        for e in range(n):
            t=p[e]
            if not (1e-6<t<1-1e-6): continue
            i1=[j for j in range(len(V)) if V[j,e]==1]; i0=[j for j in range(len(V)) if V[j,e]==0]
            A=np.zeros((n+2,len(i1)+len(i0))); A[:n,:len(i1)]=t*V[i1].T; A[:n,len(i1):]=(1-t)*V[i0].T; A[n,:len(i1)]=1; A[n+1,len(i1):]=1
            b=np.concatenate([p,[1,1]])
            for _k in range(10):
                c=np.array([rng.gauss(0,1) for _ in range(n)])
                res=linprog(np.concatenate([V[i1]@c,np.zeros(len(i0))]),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
                if res.status: tot['lpfail']+=1; continue
                q1=V[i1].T@res.x[:len(i1)]; q0=V[i0].T@res.x[len(i1):]
                K0=S.int_kernel(S.tight_rows(q0,e,n,r1,r2,False),n); K1=S.int_kernel(S.tight_rows(q1,e,n,r1,r2,True),n)
                ind=S.index_of(K0+K1)
                if ind is None: tot['notvertex']+=1; continue
                v=[]
                for rr in (r1,r2):
                    P0=S.tight_rows(q0,e,n,rr,rr,False); P1=S.tight_rows(q1,e,n,rr,rr,True)
                    v.append(S.index_of(S.int_kernel(P0,n)+S.int_kernel(P1,n)) is not None)
                    if rr is r2: Zb=S.int_kernel(P0+P1,n)
                tot['vert']+=1; tot['ind=%d'%ind]+=1
                if v[0] or v[1]:
                    tot['DPvert']+=1; gotV=True
                    if ind!=1: tot['LEMMA_G_FAIL']+=1
                if ind==1: gotSS=True
                # Prop B: tight caps per side (cap tight and H a base of the M2 face, i.e. x(H) not constant -> test via Z)
                if KIND!='ctrl':
                    tc=[]
                    for H in CH:
                        Hs=bits(H,n)
                        if e not in Hs and abs(sum(q0[i] for i in Hs)-(r-1))<1e-7: tc.append((0,H))
                        if e in Hs and abs(sum(q1[i] for i in Hs)-(r-1))<1e-7: tc.append((1,H))
                    if sum(1 for s,_ in tc if s==0)<=1 and sum(1 for s,_ in tc if s==1)<=1:
                        beta=len(Zb)
                        # caps with x(H) constant on the face contribute a zero row; keep rows that are nonzero on Z
                        Mrows=[[sum(z[i] for i in bits(H,n) if i!=e) for z in Zb] for s,H in tc]
                        Mrows=[row for row in Mrows if any(row)]
                        if len(Mrows)==beta:
                            d=round(abs(np.linalg.det(np.array(Mrows,float)))) if beta else 1
                            tot['propB_ok' if d==ind else 'PROPB_FAIL']+=1; tot['beta=%d'%beta]+=1
                        else: tot['propB_rowsmismatch_b%d_r%d'%(beta,len(Mrows))]+=1
                    else: tot['multitight']+=1
        tot['pts']+=1; tot['V_witnessed']+=gotV; tot['SS_witnessed']+=gotSS
    print(KIND,'it',it,'sbo',sbo,'|Q|',len(BQ),'dim',dimQ,dict(sorted(tot.items())),flush=True)
    if KIND=='ctrl': break
