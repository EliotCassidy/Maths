from lib import *
import random
P=cube_pts(4); rng=random.Random(5)
cube3=frozenset(cube_pts(3))
def is_cma(S):
    if len(S)!=6: return False
    M=cube3-S; a,b=list(M); return all(x+y==1 for x,y in zip(a,b))
def lvl(V,e,b): return frozenset(tuple(x for i,x in enumerate(v) if i!=e) for v in V if v[e]==b)
FAC={}
def inrel(Ppts,p):
    k=tuple(Ppts)
    if k not in FAC: FAC[k]=facets(Ppts)
    dim,eqs,fs=FAC[k]
    return all(sum(c[i]*p[i] for i in range(4))==b for c,b in eqs) and all(sum(a[i]*p[i] for i in range(4))<b for a,b,_ in fs)
for m in [1725,5821,6631,7911,27581]:
    V=[P[i] for i in range(16) if m>>i&1]
    JS={e:joins_at(V,e) for e in range(4)}
    side={e:[b for b in (0,1) if is_cma(lvl(V,e,b))] for e in range(4)}
    print(m, 'CMA sides', side)
    stats=[]
    for trial in range(400):
        w=[Fr(rng.randint(1,40))**3 for _ in V]; s=sum(w)
        p=[sum(w[j]*V[j][i] for j in range(len(V)))/s for i in range(4)]
        st=[]
        for e in range(4):
            ixs=[ix for G0,G1,ix in JS[e] if inrel(G0+G1,p)]
            st.append(min(ixs)==1)
        if not all(st):
            # CMA-side weight
            cw=[ (1-p[e] if side[e]==[0] else p[e]) if side[e] else None for e in range(4)]
            stats.append((st,[float(x) for x in p],cw))
    print(' bad samples',len(stats))
    for st,p,cw in stats[:8]: print('  ',st,[round(x,3) for x in p],[round(float(c),3) if c is not None else None for c in cw])
