"""CEGAR (z3 over Q) proof, for interior p, that Rules 1'+2 and Rules 1'+2* suffice on the nine 7-element pairs without a base meeting every line.
All pairs of simple rank-3 matroids on 7 points whose nontrivial lines are triples, no M(K4) (4 lines on 6 points), with no common base meeting every line. up to iso."""
from pt import *; from cegar import Cegar; import time
import pickle
T=[sum(1<<i for i in c) for c in itertools.combinations(range(7),3)]
def ok(L): return all(pc(a&b)<=1 for a,b in itertools.combinations(L,2)) and not any(pc(a|b|c|d)==6 for a,b,c,d in itertools.combinations(L,4))
fams=[()]; allf=[()]
seen={()}
while fams:
    new=[]
    for L in fams:
        for t in T:
            if L and t<=L[-1]: continue
            M=L+(t,)
            if ok(M): new.append(M)
    allf+=new; fams=new
print('labelled families',len(allf))
perms=list(itertools.permutations(range(7)))
tab=[[0]*128 for _ in perms]
import numpy as np
PT=np.array([[sum(1<<p[i] for i in range(7) if t>>i&1) for t in range(128)] for p in perms])
def canon1(L): return tuple(np.sort(PT[:,list(L)],axis=1).tolist() and min(map(tuple,np.sort(PT[:,list(L)],axis=1).tolist())))
types={}
for L in allf:
    if len(L)<2: continue
    if L in types: continue
    a={tuple(x) for x in np.sort(PT[:,list(L)],axis=1).tolist()}
    c=min(a)
    for x in a: types[x]=c
reps=sorted(set(types.values()),key=len); print('types',len(reps),[len(r) for r in reps])
out=[]
for i,A in enumerate(reps):
    st=[p for p in range(len(perms)) if tuple(np.sort(PT[p][list(A)]))==A]
    done=set()
    for B in allf:
        if len(B)<2 or reps.index(types[B])<i or B in done: continue
        orb={tuple(np.sort(PT[p][list(B)]).tolist()) for p in st}; done|=orb
        L=set(A)|set(B)
        if any(t not in L and all(t&l for l in L) for t in T): continue
        out.append((A,B))
print('pairs',len(out))
for j,(a,b) in enumerate(out):
    P=Pair(7,[t for t in T if t not in a],[t for t in T if t not in b])
    for ru in (('1p',),('1p','2'),('1p','2g')):
        t=time.time(); C=Cegar(P,ru); r=C.run(); print(j,len(a),len(b),ru,r,C.it,C.used,round(time.time()-t,1),flush=True)
