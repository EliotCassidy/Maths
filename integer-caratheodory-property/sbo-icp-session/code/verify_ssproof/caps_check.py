# Independent exact check of caps Theorem 5.2 (apex rule) on random sparse codes, NO use of the agent's capture formula:
# for each pair (w,u) from Lemma 5.1 at a min-slack codeword x0, shoot the ray from the vertex through p and compute
# the first exit exactly over ALL inequalities (box 0<=x_e<=1 and cuts y(E\x)>=1). Good apex <=> some inequality at
# lattice distance 1 from the vertex (box, or cut with |v\x| = 2) is attained at the exit time.
# Usage: caps_check.py spec seed ninst npts   spec like 4:2,2:1,2:1
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
spec=[tuple(map(int,b.split(':'))) for b in sys.argv[1].split(',')]; rng=random.Random(int(sys.argv[2]))
NI,NP=int(sys.argv[3]),int(sys.argv[4])
blocks=[]; o=0
for s,c in spec: blocks.append(list(range(o,o+s))); o+=s
n=o; r=sum(c for _,c in spec)
M2=[frozenset(itertools.chain(*ch)) for ch in itertools.product(*[itertools.combinations(B,c) for B,(s,c) in zip(blocks,spec)])]
def first_exit_good(v,p,X):
    # v vertex (frozenset), p Fractions list. ray x(t)=v+t(p-v), t>=0; p at t=1.
    best=None; good=False
    def upd(t,dist1):
        nonlocal best,good
        if best is None or t<best: best=t; good=dist1
        elif t==best: good=good or dist1
    for e in range(n):
        ve=1 if e in v else 0; dlt=p[e]-ve
        if dlt<0: upd(Fr(ve)/(-dlt),True)        # hits x_e=0
        elif dlt>0: upd(Fr(1-ve)/dlt,True)       # hits x_e=1
    for x in X:
        d=len(v-x); sp=sum(p[e] for e in range(n) if e not in x)   # y(E\x)(p) = s_x+1
        if sp<d: upd(Fr(d-1)/(d-sp), d==2)
    return good
stats={'inst':0,'pts':0,'pairs':0,'bothbad':0,'nopair':0,'rulefail':0}
for it in range(NI):
    # random maximal-ish code of M2-bases with pairwise distance >=4
    order=M2[:]; rng.shuffle(order); X=[]
    lim=rng.randint(1,len(M2))
    for b in order:
        if len(X)>=lim: break
        if all(len(b^x)>=4 for x in X): X.append(b)
    Xs=set(X); V=[b for b in M2 if b not in Xs]
    A=np.array([[1 if e in b else 0 for e in range(n)] for b in V])
    if np.linalg.matrix_rank(A-A[0])<n-len(spec): continue
    stats['inst']+=1
    for _ in range(NP):
        w8=[Fr(rng.randint(1,30)) for _ in V]; tot=sum(w8)
        p=[sum(w8[i]*(1 if e in V[i] else 0) for i in range(len(V)))/tot for e in range(n)]
        sl={x:sum(1-p[e] for e in x)-1 for x in X}
        assert all(s>0 for s in sl.values()) and all(0<t<1 for t in p)
        stats['pts']+=1
        if not X: continue
        m=min(sl.values())
        for x0 in [x for x in X if sl[x]==m]:
            N0=[x0-{f}|{g} for B in blocks for f in x0 if f in B for g in B if g not in x0]
            ok_any=False; anypair=False
            for w in N0:
                for u in V:
                    if u&w: continue
                    anypair=True; stats['pairs']+=1
                    gw=first_exit_good(w,p,X); gu=first_exit_good(u,p,X)
                    if gw or gu: ok_any=True
                    else: stats['bothbad']+=1
            if not anypair: stats['nopair']+=1
            if anypair and not ok_any: stats['rulefail']+=1
print(sys.argv[1],stats)
