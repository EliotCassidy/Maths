"""Verification of the Pair Theorem (proof of Conjecture P).
Rule: x0 = a corner of minimal slack at p; w = x0^e_j with wbar=~w not in X if possible, else w = x0^e_i^e_j not in X
(exists by (N)); then w or wbar is a (PY) apex.
(1) z3: for every code X tested, every x0 in X, every candidate w (d(w,x0) in {1,2}, w,wbar in V):
    no p in int Q with s_x0 <= s_x (all x) and both w,wbar captured.   [unsat expected]
(2) every x0 in X has a candidate w  (uses (N)).
(3) Fractions: at random points, the rule's apex v is checked independently: ray v->p, exit parameter over the full
    H-description, exit facet(s) contain a facet at lattice distance 1 from v."""
import sys,random,pickle
from pycore import *
import kcube
def candidates(X,m,x0):
    Xs=set(X); F=(1<<m)-1; out=[]
    for j in range(m):
        w=x0^(1<<j)
        if w not in Xs and (w^F) not in Xs: out.append(w)
    for i in range(m):
        for j in range(i+1,m):
            w=x0^(1<<i)^(1<<j)
            if w not in Xs and (w^F) not in Xs: out.append(w)
    return out
def z3check(X,m,x0,w):
    P=[z3.Real('p%d'%i) for i in range(m)]
    s=z3.Solver(); F=(1<<m)-1
    for i in range(m): s.add(P[i]>0,P[i]<1)
    S={x:z3.Sum([zq(P,x,k) for k in range(m)])-1 for x in X}
    for x in X: s.add(S[x]>0, S[x0]<=S[x])
    for v in (w,w^F):
        s.add(z3.Or([z3.And([(pc(v^x)-1)*zq(P,x,k)>S[x] for k in range(m) if bit(v^x,k)]) for x in X if pc(v^x)>=3] or [z3.BoolVal(False)]))
    return str(s.check())
def facets(X,m):
    Fs=[]
    for k in range(m):
        a=[0]*m;a[k]=1;Fs.append((a,0)); a=[0]*m;a[k]=-1;Fs.append((a,-1))   # a.y >= b
    for x in X:
        a=[sgn_(x,k) for k in range(m)]; Fs.append((a,1+sum(a[k]*bit(x,k) for k in range(m))))
    return Fs
def sgn_(x,k): return 1-2*bit(x,k)
def exit_ok(p,v,X,m):
    vv=[bit(v,k) for k in range(m)]; d=[p[k]-vv[k] for k in range(m)]
    best=None; tight=[]
    for a,b in facets(X,m):
        av=sum(ai*vi for ai,vi in zip(a,vv)); ad=sum(ai*di for ai,di in zip(a,d))
        if ad<0:
            s=Fr(b-av)/ad
            if best is None or s<best: best=s; tight=[(a,b,av)]
            elif s==best: tight.append((a,b,av))
    assert best is not None and best>1
    return any(abs(av-b)==1 for a,b,av in tight)   # primitive normals -> lattice distance |a.v-b|
def rule(p,X,m):
    smin=min(slack(p,x,m) for x in X)
    x0=min([x for x in X if slack(p,x,m)==smin])
    c=candidates(X,m,x0); assert c, 'no candidate'
    w=c[0]; F=(1<<m)-1
    for v in (w,w^F):
        if not captured_by(p,v,X,m): return v
    return None
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='orbits':
        for m in (3,4,5):
            data=pickle.load(open('codes%d.pkl'%m,'rb')); nq=0
            for mask,idp,N in data:
                if not N: continue
                X=kcube.mask2set(mask,m)
                for x0 in X:
                    c=candidates(X,m,x0); assert c
                    for w in c:
                        r=z3check(X,m,x0,w); nq+=1
                        assert r=='unsat',(X,x0,w,r)
            print('m',m,'all (N)-orbits: z3 queries',nq,'all unsat',flush=True)
    else:
        m=int(sys.argv[2]); NC=int(sys.argv[3]); NP=int(sys.argv[4]); random.seed(int(sys.argv[5]))
        nq=0; npt=0
        for c in range(NC):
            pts=list(range(1<<m)); random.shuffle(pts); X=[]
            for v in pts:
                if all(pc(v^x)>=2 for x in X) and cond_N(X+[v],m): X.append(v)
            X=[x for x in X if random.random()<random.choice([1,0.8,0.5])] or X[:1]
            if mode=='z3':
                for x0 in X:
                    cs=candidates(X,m,x0); assert cs
                    for w in random.sample(cs,min(3,len(cs))):
                        r=z3check(X,m,x0,w); nq+=1; assert r=='unsat',(X,x0,w,r)
            for _ in range(NP):
                den=random.choice([5,9,64,1001]);
                while True:
                    p=[Fr(random.randint(1,den-1),den) for _ in range(m)] if random.random()<.5 else [Fr(den//2+random.randint(-den//5,den//5),den) for _ in range(m)]
                    if interior(p,X,m): break
                v=rule(p,X,m); assert v is not None,(X,p)
                assert exit_ok(p,v,X,m),(X,p,v); npt+=1
        print('m',m,'codes',NC,'z3 queries',nq,'all unsat; points',npt,'rule apex verified',flush=True)
