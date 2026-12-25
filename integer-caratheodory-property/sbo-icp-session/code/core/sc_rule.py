"""Theorem SC sanity check (EXACT vertices): Q = conv(B(N) minus {H}) for faces B(N) of B(M), M arbitrary (incl. non-SBO).
At rational p in relint Q: some fractional e has its extremal split vertex (max q1(H) if e notin H, min q1(H) if e in H)
strictly off the cap facet -- unless Q is in the 'tiny case' (after removing loops/coloops: rank 2 on 4 elements).
usage: sc_rule.py nmat nfaces npts seed"""
import sys, random, json, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core, dp_exact, mats
def popc(x): return bin(x).count('1')
def tiny(FB, n):
    free=[j for j in range(n) if len(set((b>>j)&1 for b in FB))==2]
    r=popc(FB[0]); col=[j for j in range(n) if all(b>>j&1 for b in FB)]
    return len(free)==4 and r-len(col)==2
def extremal_ok(RN, n, r, H, p, e):
    S=dp_exact.Split(RN,n,r,e,p); c=np.zeros(S.m)
    for i,f in enumerate(S.Ep):
        if H>>f&1: c[i]=-1.0 if not H>>e&1 else 1.0
    x=S.float_vertex(c)
    if x is None: return None
    ex=S.exact_vertex(x)
    if ex is None: return None
    q0,q1=ex; Hs=[j for j in range(n) if H>>j&1]
    return (sum(q1[j] for j in Hs) < r-1) if H>>e&1 else (sum(q0[j] for j in Hs) < r-1)
nmat,nfaces,npts,seed=map(int,sys.argv[1:5]); rng=random.Random(seed)
n8,V8,_=cert.vamos(); pool=[E for L,E in seeds16.random_extensions(V8,8,200,rng,maxgen=4)]
tot=dict(points=0,ok=0,tiny=0,fail=0,exact_err=0,nonSBO_M=0); fails=[]
for _ in range(nmat):
    kind=rng.choice(['vext','gam','lam','part','sp','sp'])
    if kind=='vext': M=rng.choice(pool)
    elif kind=='sp':
        import itertools
        Q4=[sum(1<<i for i in c) for c in itertools.combinations(range(9),4)]; rng.shuffle(Q4); CHs=[]
        for q in Q4:
            if all(popc(q&h)<=2 for h in CHs): CHs.append(q)
            if len(CHs)>=rng.randint(3,14): break
        M=cert.sparse_paving(9,4,CHs)
    else:
        M,_=t_core.rand_M2(rng,9,4,kind,pool)
        if not M: continue
    sb=mops.sbo(M,9); tot['nonSBO_M']+= (not sb)
    for _ in range(nfaces):
        w=[rng.randint(0,2) for _ in range(9)]; best=max(sum(w[j] for j in range(9) if b>>j&1) for b in M)
        FB=[b for b in M if sum(w[j] for j in range(9) if b>>j&1)==best]
        if len(FB)<4: continue
        H=rng.choice(FB); V=[b for b in FB if b!=H]
        if t_core.dimV(V,9)!=t_core.dimV(FB,9): continue
        RN=cert.rank_table(FB,9); r=popc(FB[0])
        for _ in range(npts):
            wt=[Fr(rng.randint(1,9)) for _ in V]; nb=[i for i,x in enumerate(V) if popc(x&H)==r-1]
            if nb and rng.random()<0.7:
                for i in nb: wt[i]*=rng.randint(5,60)
            s=sum(wt); p=[sum((wt[i] for i,x in enumerate(V) if x>>j&1),Fr(0))/s for j in range(9)]
            if sum(p[j] for j in range(9) if H>>j&1)>=r-1: continue
            frac=[e for e in range(9) if 0<p[e]<1]; tot['points']+=1
            res=[extremal_ok(RN,9,r,H,p,e) for e in frac]
            if None in res: tot['exact_err']+=1
            if any(res): tot['ok']+=1
            elif tiny(FB,9): tot['tiny']+=1
            else: tot['fail']+=1; fails.append(dict(FB=FB,H=H,p=[str(x) for x in p]))
print(json.dumps(tot)); json.dump(fails[:20],open('logs16/sc_fail_%d.json'%seed,'w'))
