"""Theorem P' rule for paving subcube codes and exact checks."""
import random, sys
from fractions import Fraction as Fr
from pav import *
def rule_w(p,X,m):
    """returns (K0, w) per the rule: K0 min slack; w at distance 1 with antipode in V if possible, else distance 2."""
    Xs=Xset(X,m); full=(1<<m)-1
    K0=min(X,key=lambda K: sl(p,K,m)); F,c=K0
    S=[k for k in range(m) if not bit(F,k)]
    for j in range(m):
        if not bit(F,j): continue
        for sub in range(1<<len(S)):
            z=sum(bit(sub,t)<<S[t] for t in range(len(S)))
            w=c^(1<<j)|z
            if (w^full) not in Xs: return K0,w,1
    assert not S, "paving argument: K0 with free coords always has a distance-1 option"
    for i in range(m):
        for j in range(i+1,m):
            w=c^(1<<i)^(1<<j)
            if w not in Xs and (w^full) not in Xs: return K0,w,2
    raise Exception('no w: (N\') violated?')
def first_exit(v,p,X,m):
    """exact first exit of ray v->p over full H-description: returns list of lattice distances of facets hit first"""
    hits=[]
    for k in range(m):
        d=p[k]-bit(v,k)
        if d!=0 and ((bit(v,k)==0)==(d>0)): hits.append((1/abs(d),1))
    for F,c in X:
        D=(v^c)&F; sv=pc(D)
        slope=sum((1-2*bit(c,k))*(p[k]-bit(v,k)) for k in range(m) if bit(F,k))
        if slope<0 and sv>1: hits.append((Fr(sv-1)/(-slope),sv-1))
    smin=min(h[0] for h in hits); assert smin>1
    return [h[1] for h in hits if h[0]==smin]
def sample(m,X,rng,mode):
    while True:
        if mode=='near':
            K=rng.choice(X); x=K[1]|(rng.randrange(1<<m)&~K[0])
            p=[abs(Fr(bit(x,k))-Fr(rng.randint(1,99),100)*Fr(1,rng.randint(1,3))) for k in range(m)]
        elif mode=='centre': p=[Fr(1,2)+Fr(rng.randint(-20,20),rng.randint(100,400)) for _ in range(m)]
        else: p=[Fr(rng.randint(1,999),1000) for _ in range(m)]
        if interior(p,X,m): return p
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1])); ms=list(map(int,sys.argv[2].split(','))); ncode=int(sys.argv[3]); npt=int(sys.argv[4])
    tot=fails=0; n2=0
    for m in ms:
        for t in range(ncode):
            X=random_code(m,rng,tries=rng.randint(3,12*m))
            if not X: continue
            assert cond_N(X,m) if m<=8 else True
            for mode in ('near','centre','unif'):
                for _ in range(npt):
                    p=sample(m,X,rng,mode); K0,w,d=rule_w(p,X,m); n2+=(d==2)
                    ok=any(1 in first_exit(v,p,X,m) for v in (w,w^((1<<m)-1)))
                    tot+=1
                    if not ok: fails+=1; print('FAIL',m,X,p)
        print('m',m,'tot',tot,'fails',fails,'dist2 uses',n2,flush=True)
