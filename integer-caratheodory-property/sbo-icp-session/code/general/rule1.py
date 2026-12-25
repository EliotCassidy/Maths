# For paving codes: Lemma A check, Lemma B check (per K0, w, K1), and rule existence check.
import random, sys
from pav import *
def lemmaA(X,m,P):
    Xs=Xset(X,m); full=(1<<m)-1; bad=0
    for v in range(1<<m):
        if v in Xs or (v^full) in Xs: continue
        for K in X:
            for L in X:
                if K==L: continue
                a=zcapt(P,v,K,m); b=zcapt(P,v^full,L,m)
                if a is None or b is None: continue
                s=z3.Solver(); s.add(zinterior(P,X,m)); s.add(a,b)
                if s.check()==z3.sat: bad+=1; print('LemmaA FAIL',X,v,K,L,getp(s.model(),P))
    return bad
def cands(K0,Xs,m):
    F,c=K0; full=(1<<m)-1; out=[]
    for w in range(1<<m):
        d=pc((w^c)&F)
        if d in (1,2) and w not in Xs and (w^full) not in Xs: out.append((d,w))
    return out
def lemmaB(X,m,P):
    Xs=Xset(X,m); full=(1<<m)-1; bad=[]
    for K0 in X:
        for d,w in cands(K0,Xs,m):
            for K1 in X:
                if K1==K0: continue
                a=zcapt(P,w,K1,m); b=zcapt(P,w^full,K1,m)
                if a is None or b is None: continue
                s=z3.Solver(); s.add(zinterior(P,X,m)); s.add(zslack(P,K1,m)>=zslack(P,K0,m)); s.add(a,b)
                if s.check()==z3.sat: bad.append((K0,d,w,K1))
    return bad
def rule(X,m,P):
    """for each K0: list of candidate w that are never both-captured when K0 has min slack"""
    Xs=Xset(X,m); full=(1<<m)-1; res={}
    for K0 in X:
        good=[];allc=cands(K0,Xs,m)
        for d,w in allc:
            s=z3.Solver(); s.add(zinterior(P,X,m))
            for K in X: s.add(zslack(P,K,m)>=zslack(P,K0,m))
            s.add(zallcapt(P,w,X,m)); s.add(zallcapt(P,w^full,X,m))
            if s.check()==z3.unsat: good.append((d,w))
        res[K0]=(len(good),len(allc))
    return res
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3])
    P=[z3.Real('p%d'%i) for i in range(m)]
    for t in range(N):
        X=random_code(m,rng,tries=rng.randint(3,40))
        if not X: continue
        A=lemmaA(X,m,P); B=lemmaB(X,m,P); R=rule(X,m,P)
        noc=[K for K,(g,a) in R.items() if g==0]
        print(t,len(X),'LA',A,'LB',len(B),'K0 without good w:',noc, 'B examples',B[:3],flush=True)
