"""Exact check of the Theorem P' rule on random paving subcube codes satisfying (N'):
rule apex -> first exit over full H-description must be at lattice distance 1."""
import random, sys
from pav import *
from ruleP import rule_w, first_exit, sample
rng=random.Random(int(sys.argv[1])); ms=list(map(int,sys.argv[2].split(','))); ncode=int(sys.argv[3]); npt=int(sys.argv[4])
for m in ms:
    tot=fails=n2=nbig=0
    for t in range(ncode):
        mf=rng.choice([None,1,2,3,m-2])
        X=random_code(m,rng,tries=rng.randint(3,12*m),maxfree=mf,fullN=(m<=9))
        if not X: continue
        if m<=9: assert cond_N(X,m)
        nbig+=any(pc(F)<m for F,c in X)
        for mode in ('near','centre','unif'):
            for _ in range(npt):
                p=sample(m,X,rng,mode); K0,w,d=rule_w(p,X,m); n2+=(d==2)
                ok=any(1 in first_exit(v,p,X,m) for v in (w,w^((1<<m)-1)))
                tot+=1
                if not ok: fails+=1; print('FAIL',m,X,p,flush=True)
    print('m',m,'codes',ncode,'with big cubes',nbig,'points',tot,'fails',fails,'dist2 uses',n2,flush=True)
