# Independent exact check of Theorem AP (pavpart report): paving box families (P) with capacity-1 blocks, some block >=3.
# For interior p: every min-slack box K0, every w at distance 1 from K0, every antipode u of w that is a vertex:
# w or u must be a good apex (full first-exit test over box facets and all cuts, ties allowed).  Also: a pair exists.
import sys, random, itertools, numpy as np
from fractions import Fraction as F
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
st=dict(inst=0,pts=0,pairs=0,fail=0,nopair=0)
for it in range(N):
    m=rng.randint(3,5); sz=[rng.choice([2,2,3,3,4]) for _ in range(m)]
    if max(sz)<3: sz[0]=3
    boxes=[]
    for _ in range(rng.randint(3,14)):
        T=[]
        for j in range(m):
            if rng.random()<0.75: T.append(frozenset([rng.randrange(sz[j])]))
            else: T.append(frozenset(rng.sample(range(sz[j]),rng.randint(1,sz[j]-1))))
        if sum(len(t)<sz[j] for j,t in enumerate(T))<2: continue
        if all(sum(len(a&b) for a,b in zip(T,U))<=m-2 for U in boxes): boxes.append(T)
    inbox=lambda v,T: all(v[j] in T[j] for j in range(m))
    allv=list(itertools.product(*[range(s) for s in sz])); V=[v for v in allv if not any(inbox(v,T) for T in boxes)]
    dim=sum(s-1 for s in sz)
    M=np.array([[1.0*(v[j]==i) for j in range(m) for i in range(1,sz[j])] for v in V])
    if len(V)<=dim or np.linalg.matrix_rank(M-M[0])<dim: continue
    st['inst']+=1
    D=lambda v,T: sum(v[j] not in T[j] for j in range(m))
    for t in range(20):
        wts=[F(rng.randint(1,20)) for _ in V]
        if rng.random()<0.7:
            T=rng.choice(boxes)
            for i,v in enumerate(V):
                if D(v,T)==1: wts[i]+=rng.randint(0,300)
        S=sum(wts); p=[[sum(w for w,v in zip(wts,V) if v[j]==i)/S for i in range(sz[j])] for j in range(m)]
        sl=[sum(sum(p[j][i] for i in range(sz[j]) if i not in T[j]) for j in range(m))-1 for T in boxes]
        assert min(sl)>0
        st['pts']+=1
        def good(v):
            cand=[(p[j][v[j]],1) for j in range(m)]+[(s/(D(v,T)-1),D(v,T)-1) for T,s in zip(boxes,sl) if D(v,T)>=2]
            mn=min(c for c,_ in cand); return any(c==mn and L==1 for c,L in cand)
        mins=min(sl)
        for T0,s in zip(boxes,sl):
            if s!=mins: continue
            Ws=[v for v in V if D(v,T0)==1]; found=False
            for w in Ws:
                gw=None
                for u in itertools.product(*[[i for i in range(sz[j]) if i!=w[j]] for j in range(m)]):
                    if any(inbox(u,T) for T in boxes): continue
                    found=True; st['pairs']+=1
                    if gw is None: gw=good(w)
                    if not gw and not good(u): st['fail']+=1; print('FAIL',sz,boxes,p,w,u)
            if not found: st['nopair']+=1; print('NOPAIR',sz,boxes)
print(st)
