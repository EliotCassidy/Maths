# Independent check of Theorem SC (core report): Q = conv(B(M) \ {H}) = B(L_H) ∩ B(M).
# At random interior points p of Q: for each fractional e, LP-minimise q0(H) (e∉H) or q1(H) (e∈H) over D^Q (+tiny
# perturbation for a vertex). Claim: some e has min < r-1, and that vertex has split index 1 (my splitlat tight-row
# kernel index, pair = (L_H, M)).  M: Vamos V8 (certified non-gammoid), its random SBO-agnostic relaxations, random sparse paving.
import sys, random, itertools, numpy as np
from scipy.optimize import linprog
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w'); sys.path.insert(1,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
import splitlat as S
from sbo_strict import is_matroid
from collections import Counter
rng=random.Random(int(sys.argv[1])); NI=int(sys.argv[2]); NP=int(sys.argv[3])
def mask(s): return sum(1<<i for i in s)
def vamos():
    P=[(0,1),(2,3),(4,5),(6,7)]; CH={mask(P[i]+P[j]) for i,j in itertools.combinations(range(4),2) if (i,j)!=(2,3)}
    return 8,4,[mask(c) for c in itertools.combinations(range(8),4) if mask(c) not in CH]
def sparse(n,r):
    X=[]
    for c in rng.sample(list(itertools.combinations(range(n),r)),min(60,len(list(itertools.combinations(range(n),r))))):
        if all(len(set(c)^set(x))>=4 for x in X) and rng.random()<0.6: X.append(c)
    Xm={mask(x) for x in X}; return n,r,[mask(c) for c in itertools.combinations(range(n),r) if mask(c) not in Xm]
def trunc_partition(n,r):  # partition-like with a loop/coloop sometimes -> non-paving
    k=rng.randint(2,3); perm=list(range(n)); rng.shuffle(perm); cuts=sorted(rng.sample(range(1,n),k-1))
    bl=[perm[a:b] for a,b in zip([0]+cuts,cuts+[n])]
    return n,r,[mask(c) for c in itertools.combinations(range(n),r) if all(sum(1 for i in c if i in b)<=max(1,len(b)-1) for b in bl)]
tot=Counter()
for it in range(NI):
    kind=it%3
    n,r,BM=(4,2,[mask(c) for c in itertools.combinations(range(4),2)]) if len(sys.argv)>4 else vamos() if kind==0 else sparse(rng.randint(7,8),rng.randint(3,4)) if kind==1 else trunc_partition(rng.randint(6,8),rng.randint(3,4))
    if not BM or not is_matroid(BM,n): continue
    H=rng.choice(BM); Hs=[i for i in range(n) if H>>i&1]
    BQ=[b for b in BM if b!=H]
    if not BQ: continue
    V=np.array([[b>>i&1 for i in range(n)] for b in BQ],dtype=float)
    if np.linalg.matrix_rank(V-V[0]) < np.linalg.matrix_rank(np.array([[b>>i&1 for i in range(n)] for b in BM],float)-V[0]): continue  # need Q full-dim in B(M)
    if np.linalg.matrix_rank(V-V[0])<2: continue
    LH=[mask(c) for c in itertools.combinations(range(n),r) if mask(c)!=H]
    r1,r2=S.ranks(LH,n),S.ranks(BM,n); tot['inst']+=1; hv=np.array([1.0 if i in Hs else 0 for i in range(n)])
    for _ in range(NP):
        w=np.array([rng.random()+0.05 for _ in BQ]); w/=w.sum(); p=w@V
        works=[]; 
        for e in range(n):
            t=p[e]
            if not (1e-6<t<1-1e-6): continue
            i1=[j for j in range(len(V)) if V[j,e]==1]; i0=[j for j in range(len(V)) if V[j,e]==0]
            A=np.zeros((n+2,len(i1)+len(i0))); A[:n,:len(i1)]=t*V[i1].T; A[:n,len(i1):]=(1-t)*V[i0].T; A[n,:len(i1)]=1; A[n+1,len(i1):]=1
            b=np.concatenate([p,[1,1]])
            side1 = e in Hs
            # q0 is determined by q1, so use a functional linear in q1 only: min q0(H) <=> max q1(H) (e not in H);
            # min q1(H) (e in H); plus a small generic linear term in q1 so the optimum is a vertex of D.
            cvec=np.array([rng.gauss(0,1) for _ in range(n)])
            obj=np.concatenate([V[i1]@((hv if side1 else -hv)+1e-3*cvec),np.zeros(len(i0))])
            res=linprog(obj,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
            if res.status: tot['lp']+=1; continue
            q1=V[i1].T@res.x[:len(i1)]; q0=V[i0].T@res.x[len(i1):]
            val=(q1 if side1 else q0)@hv
            if val < r-1-1e-7:
                K1=S.int_kernel(S.tight_rows(q1,e,n,r1,r2,True),n); K0=S.int_kernel(S.tight_rows(q0,e,n,r1,r2,False),n)
                ix=S.index_of(K0+K1); works.append(ix)
        tot['pts']+=1
        if not works: tot['degenerate(no e off cap)']+=1; tot['degen_dimQ=%d'%np.linalg.matrix_rank(V-V[0])]+=1
        elif 1 in works: tot['good']+=1
        else: tot['FAIL']+=1
        tot['idx_'+','.join(sorted(set(map(str,works))))]+=1
print(dict((k,v) for k,v in tot.items() if v))
