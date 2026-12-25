"""Exact z3 search for a failure of rule r2 in class K' (no SBO / (N) imposed):
 x0 = min-slack codeword, (k*,g) = argmin of the non-x0 entries p[k][i] (i != x0_k), w = x0 with coord k* -> g.
 Bad(w) iff exists x in X, d(w,x)>=3, with s_x/(d-1) < m_w and s_x/(d-1) < s_y for all y in X with d(w,y)=2.
Usage: kp_z3.py sizes seed ncodes"""
import sys, random, itertools
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
tot=0; fails=[]; import os; R5=os.environ.get('R5')=='1'
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,80))
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    base=[]
    for k in range(m):
        base.append(Sum(P[k])==1); base+= [P[k][i]>0 for i in range(sizes[k])]
    base+=[sl(y)>0 for y in X]
    for x0 in X:
        for ks in [k for k in range(m) if (sizes[k]>=3 or not R5)]:
            for g in range(sizes[ks]):
                if g==x0[ks]: continue
                w=list(x0); w[ks]=g; w=tuple(w)
                S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X])
                S.add([P[ks][g]<=P[k][i] for k in range(m) for i in range(sizes[k]) if i!=x0[k] and (sizes[k]>=3 or not R5)])
                mw=[P[k][w[k]] for k in range(m)]
                Y2=[y for y in X if dist(w,y)==2]
                dis=[]
                for x in X:
                    d=dist(w,x)
                    if d<3: continue
                    dis.append(And([sl(x)<(d-1)*t for t in mw]+[sl(x)<(d-1)*sl(y) for y in Y2]))
                if not dis: continue
                S.add(Or(dis)); tot+=1
                if S.check()==sat:
                    M=S.model(); fails.append((X,x0,ks,g,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)]))
                    break
            else: continue
            break
print(sizes,'codes',ncodes,'queries',tot,'FAILS',len(fails))
for f in fails[:3]: print(f)
