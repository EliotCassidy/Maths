"""Targeted test of the distance-2 branch of the Theorem P' rule: X contains the point 0 and all weight-(m-1) points,
plus random compatible subcubes; points p sampled near 0 so that K0={0} tends to have minimal slack."""
import random, sys
from fractions import Fraction as Fr
from pav import *
from ruleP import rule_w, first_exit
rng=random.Random(int(sys.argv[1])); ms=list(map(int,sys.argv[2].split(','))); ncode=int(sys.argv[3]); npt=int(sys.argv[4])
for m in ms:
    full=(1<<m)-1; tot=fails=n2=0
    for t in range(ncode):
        X=[(full,0)]+[(full,full^(1<<j)) for j in range(m)]
        for _ in range(rng.randint(0,15*m)):
            s=rng.randint(0,m-3); S=rng.sample(range(m),s); F=full&~sum(1<<k for k in S); c=rng.randrange(1<<m)&F
            K=(F,c)
            if all(compat(K,L,m) for L in X):
                X.append(K)
                if m<=9 and not cond_N(X,m): X.pop()
        if m<=9: assert cond_N(X,m)
        for _ in range(npt):
            while True:
                p=[Fr(rng.randint(1,60),100)*Fr(1,rng.randint(1,4)) for k in range(m)]
                if interior(p,X,m): break
            K0,w,d=rule_w(p,X,m); n2+=(d==2)
            ok=any(1 in first_exit(v,p,X,m) for v in (w,w^full)); tot+=1
            if not ok: fails+=1; print('FAIL',m,X,p,flush=True)
    print('m',m,'codes',ncode,'points',tot,'fails',fails,'dist2 uses',n2,flush=True)
