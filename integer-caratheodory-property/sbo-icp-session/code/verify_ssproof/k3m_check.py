# Independent exact check of Theorem K3m (K3m report): K' polytopes with mixed block sizes (>=1 block of size>=3).
# Rule: x0 = min-slack cut; mu = min p_{j,i} over big blocks j, i != x0_j; w = x0[k->g]; if w captured then
# (claim) B={k}, s_k=3, and w' = x0[k->h] is good.  "Good" is tested with the FULL first-exit computation over the
# H-description (box facets y>=0 only; cuts), requiring some minimum-ratio facet at lattice distance 1.
import sys, random, itertools
from fractions import Fraction as F
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
ham=lambda a,b:sum(x!=y for x,y in zip(a,b))
def good(v,p,Xc,sl):
    m=len(p); best=None; d1=False
    cand=[(p[j][v[j]],1) for j in range(m)]+[(sl[x]/(ham(v,x)-1),ham(v,x)-1) for x in Xc if ham(v,x)>=2]
    mn=min(c for c,_ in cand); return any(c==mn and L==1 for c,L in cand)
pts=fails=exc=wprime=0
for it in range(N):
    m=rng.randint(3,6)
    while True:
        sz=[rng.choice([2,2,2,3,3,4]) for _ in range(m)]
        if max(sz)>=3: break
    allv=list(itertools.product(*[range(s) for s in sz])); rng.shuffle(allv); Xc=[]
    for v in allv[:rng.randint(3,40)]:
        if all(ham(v,x)>=2 for x in Xc): Xc.append(v)
    for t in range(25):
        c=rng.choice(Xc); p=[]
        for j in range(m):
            wts=[rng.randint(1,40) for _ in range(sz[j])]
            r=rng.random()
            if r<0.6: wts[c[j]]+=rng.randint(0,600)
            elif r<0.8: wts[rng.randrange(sz[j])]+=rng.randint(0,600)
            S=sum(wts); p.append([F(a,S) for a in wts])
        sl={x:sum(1-p[j][x[j]] for j in range(m))-1 for x in Xc}
        if min(sl.values())<=0: continue
        pts+=1
        x0=min(Xc,key=lambda x:sl[x])
        mu,k,g=min((p[j][i],j,i) for j in range(m) if sz[j]>=3 for i in range(sz[j]) if i!=x0[j])
        w=list(x0); w[k]=g; w=tuple(w)
        if good(w,p,Xc,sl): continue
        exc+=1
        big=[j for j in range(m) if sz[j]>=3]
        if not (big==[k] and sz[k]==3): fails+=1; print('NOT EXCEPTIONAL',sz,Xc,p); continue
        h=[i for i in range(3) if i not in (x0[k],g)][0]; w2=list(x0); w2[k]=h; w2=tuple(w2)
        if good(w2,p,Xc,sl): wprime+=1
        else: fails+=1; print('FAIL',sz,Xc,p)
print('points',pts,'w bad',exc,"w' rescued",wprime,'fails',fails)
