"""(AV-all) test: for p in int Q (caps class), does EVERY fractional e admit a vertex of D^P_e(p) avoiding the caps?
Also reports (AV-some).  M1 pool: sparse paving extensions of V8, SBO (default) or NOT SBO (control: 'ctrl').
SAMPLING (LP vertices with nobj random objectives; a 'miss' may be a sampling artefact and is re-tested with 6x objectives)."""
import sys, random, json, numpy as np
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core, dp_avoid
def popc(x): return bin(x).count('1')
def avoid_count(R,X,e,p,nobj,nrng):
    vs=dp_avoid.split_vertices(R,9,4,e,p,nobj,nrng); k=0
    for q0,q1 in vs:
        if all((q1[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) if H>>e&1 else (q0[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) for H in X): k+=1
    return k
npairs,npts,seed,kind,mode=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
rng=random.Random(seed); nrng=np.random.default_rng(seed)
n8,V8,_=cert.vamos(); pool=[]
for L,E in seeds16.random_extensions(V8,8,300,rng,maxgen=4):
    if not (seeds16.is_paving(E,9) and seeds16.is_paving(mops.dual(E,9),9)): continue
    s=mops.sbo(E,9)
    if (mode=='sbo' and s) or (mode=='ctrl' and not s): pool.append((E,mops.circuit_hyperplanes(E,9)))
print('pool',len(pool),flush=True)
tot=dict(points=0,some=0,all=0); done=0; bad=[]
while done<npairs:
    M1,CH=rng.choice(pool); M2,lab=t_core.rand_M2(rng,9,4,kind,[q[0] for q in pool])
    if not M2: continue
    C=sorted(set(M1)&set(M2)); X=[H for H in CH if H in set(M2)]
    if len(C)<12 or not X or not mops.sbo(M2,9) or t_core.dimV(C,9)<6: continue
    R=cert.rank_table(M2,9); done+=1
    V=np.array([[(x>>j)&1 for j in range(9)] for x in C],dtype=float)
    for _ in range(npts):
        H=rng.choice(X); nb=[i for i,x in enumerate(C) if popc(x&H)==3]
        lam=nrng.dirichlet(np.ones(len(C))*0.3)
        if nb and rng.random()<0.8:
            w=rng.uniform(0.6,0.99); lam=(1-w)*lam; lam[nb]+=w*nrng.dirichlet(np.ones(len(nb))*0.5)
        p=lam@V; frac=[e for e in range(9) if 1e-6<p[e]<1-1e-6]
        cnt={e:avoid_count(R,X,e,p,40,nrng) for e in frac}
        for e in frac:
            if cnt[e]==0: cnt[e]=avoid_count(R,X,e,p,240,nrng)
        some=any(cnt[e]>0 for e in frac); al=all(cnt[e]>0 for e in frac)
        tot['points']+=1; tot['some']+=some; tot['all']+=al
        if not some: bad.append(dict(M1=M1,M2=M2,p=list(p)))
tot['kind']=kind; tot['mode']=mode; print(json.dumps(tot),flush=True)
json.dump(bad[:20],open('logs16/dp_all_bad_%s_%s_%d.json'%(mode,kind,seed),'w'))
