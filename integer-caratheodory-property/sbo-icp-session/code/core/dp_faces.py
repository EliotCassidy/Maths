"""Conjecture AV on type-I FACES of caps-class polytopes (EXACT certificates as in dp_exact).
Faces of B(M2): argmax of random integer weights (greedy ties); face polytope = conv(face bases minus X).
usage: dp_faces.py npairs nfaces npts seed kind mode"""
import sys, random, json, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core, dp_exact
def popc(x): return bin(x).count('1')
npairs,nfaces,npts,seed,kind,mode=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]
rng=random.Random(seed); nrng=np.random.default_rng(seed)
n8,V8,_=cert.vamos(); pool=[]
for L,E in seeds16.random_extensions(V8,8,300,rng,maxgen=4):
    if not (seeds16.is_paving(E,9) and seeds16.is_paving(mops.dual(E,9),9)): continue
    s=mops.sbo(E,9)
    if (mode=='sbo' and s) or (mode=='ctrl' and not s): pool.append((E,mops.circuit_hyperplanes(E,9)))
tot=dict(faces=0,points=0,certified=0); miss=[]; done=0
while done<npairs:
    M1,CH=rng.choice(pool); M2,lab=t_core.rand_M2(rng,9,4,kind,[q[0] for q in pool])
    if not M2 or not mops.sbo(M2,9): continue
    X=[H for H in CH if H in set(M2)]
    if not X: continue
    done+=1
    for _ in range(nfaces):
        w=[rng.randint(0,2) for _ in range(9)]
        best=max(sum(w[j] for j in range(9) if b>>j&1) for b in M2)
        FB=[b for b in M2 if sum(w[j] for j in range(9) if b>>j&1)==best]
        XN=[H for H in X if H in set(FB)]
        V=[b for b in FB if b not in set(XN)]
        if not XN or len(V)<3: continue
        dF=t_core.dimV(FB,9); dQ=t_core.dimV(V,9)
        if dQ!=dF or dQ<2: continue       # type I face (full-dim in its matroid face)
        RN=cert.rank_table(FB,9); tot['faces']+=1
        for _ in range(npts):
            wt=[Fr(rng.randint(1,9)) for _ in V]
            H=rng.choice(XN); nb=[i for i,x in enumerate(V) if popc(x&H)==3]
            if nb and rng.random()<0.7:
                for i in nb: wt[i]*=rng.randint(5,60)
            s=sum(wt); p=[sum((wt[i] for i,x in enumerate(V) if x>>j&1),Fr(0))/s for j in range(9)]
            if any(sum(p[j] for j in range(9) if Hh>>j&1)>=3 for Hh in XN): continue
            e=dp_exact.certify(RN,9,4,XN,p,nrng)
            tot['points']+=1; tot['certified']+=e is not None
            if e is None: miss.append(dict(M1=M1,M2=M2,FB=FB,p=[str(x) for x in p]))
tot.update(kind=kind,mode=mode); print(json.dumps(tot),flush=True)
json.dump(miss[:30],open('logs16/dpf_miss_%s_%s_%d.json'%(mode,kind,seed),'w'))
