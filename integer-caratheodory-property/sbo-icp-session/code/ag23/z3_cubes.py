"""Exhaustive over all loopless rank-3 N on S and all p with support S (p_x<1): cubes = position of two critical N-lines
(or: at most one critical N-line H), up to the stabiliser of S in AGL(2,3).  usage: z3_cubes.py n part parts [start]"""
import sys, itertools, time, z3, random, json
import z3_mix as mix
from z3_base import *
from z3_mix import find_mix
from wuc import wuc
def agl():
    G=[]
    for a,b,c,d in itertools.product(range(3),repeat=4):
        if (a*d-b*c)%3==0: continue
        for s,t in itertools.product(range(3),repeat=2): G.append([3*((a*x+b*y+s)%3)+(c*x+d*y+t)%3 for x,y in P])
    return G
GRP=agl(); assert len(GRP)==432 and all(tuple(sorted(g[i] for i in L)) in set(LINES) for g in GRP for L in LINES)
def orbits(S,twolines):
    st=[g for g in GRP if set(g[x] for x in S)==set(S)]; seen=set(); out=[]
    if not twolines:
        for k in range(2,len(S)):
            for H in itertools.combinations(S,k):
                if H in seen: continue
                seen|={tuple(sorted(g[x] for x in H)) for g in st}; out.append(('one',H))
        return [('none',())]+out
    # word over q,A,B,O ; A,B parts nonempty
    for w in itertools.product('qABO',repeat=len(S)):
        A=frozenset(x for x,c in zip(S,w) if c in 'qA'); B=frozenset(x for x,c in zip(S,w) if c in 'qB')
        if 'A' not in w or 'B' not in w or (('q' not in w) and (w.count('A')<2 or w.count('B')<2)): continue
        key=frozenset((A,B))
        if key in seen: continue
        seen|={frozenset((frozenset(g[x] for x in A),frozenset(g[x] for x in B))) for g in st}
        out.append(('two',(tuple(sorted(A)),tuple(sorted(B)))))
    return out
def feasible(S,cube):
    """LP relaxation: p>=m, sum 3, element/pairwise class bounds, AG lines, critical lines, q class"""
    o=z3.Solver(); p={x:z3.Real('p%d'%x) for x in S}; m=z3.Real('m'); T=lambda X:z3.Sum([p[x] for x in X]+[z3.RealVal(0)])
    o.add(m>0,T(S)==3,*[z3.And(p[x]>=m,p[x]<1) for x in S]); o.add(*[T(L)<=2 for L in LINES if set(L)<=set(S)])
    k,X=cube
    if k=='one': o.add(T(X)>2-2*m,T(X)<=2)
    if k=='two':
        q=set(X[0])&set(X[1]); o.add(T(q)<=1,*[z3.And(T(Y)>2-2*m,T(Y)<=2) for Y in X])
    for x in S: o.add(z3.Or(p[x]<=1-m,p[x]==1))
    return o.check()==z3.sat
def setcube(Q,cube):
    S=Q.S; k,X=cube; A=Q.sol.add; m=Q.m
    def flat(F):
        F=set(F); prs=list(itertools.combinations(sorted(F),2)); A(z3.Or([z3.Not(Q.PA(a,b)) for a,b in prs]))
        for t in itertools.combinations(sorted(F),3): A(Q.col[t])
        for a,b in prs:
            for x in S:
                if x not in F: A(z3.Implies(z3.Not(Q.PA(a,b)),z3.Not(Q.CO(a,b,x))))
        for a in F:
            for x in S:
                if x not in F: A(z3.Not(Q.PA(a,x)))
        A(z3.Sum([Q.p[x] for x in F])>2-2*m)
    if k=='one': flat(X)
    if k in('none','one'):
        for a,b in Q.par:
            if a in X and b in X: continue
            A(z3.Or(Q.PA(a,b),Q.pL[a,b]<=2-2*m))
    if k=='two':
        flat(X[0]); flat(X[1])
        for a,b in itertools.combinations(sorted(set(X[0])&set(X[1])),2): A(Q.PA(a,b))
def run(S,cube,mode,e,minrep=True,tl=900,seed=0,log=None,maxadd=3):
    Q=Prob(S,mode,e,False,seed); t0=time.time(); it=0; rng=random.Random(seed); nex=0; exc=[]
    for x in S: Q.sol.add(Q.p[x]<1)
    if mode=='om':
        for x in S: Q.sol.add(Q.p[x]>Q.m)
        for x in S:
            if x<e and minrep: Q.sol.add(z3.Not(Q.PA(x,e)))
    setcube(Q,cube)
    while True:
        rem=tl-(time.time()-t0)
        if rem<1: return 'time',it,exc
        Q.sol.set('timeout',int(rem*1000)); r=Q.sol.check()
        if r==z3.unknown: return 'unknown',it,exc
        if r==z3.unsat: return 'unsat',it,exc
        d,p,mm,cls,ln=show(Q,Q.sol.model()); mx,nE=find_mix(Q,p,mm,cls,ln); K={x:i for i,c in enumerate(cls) for x in c}; it+=1
        if not mx:
            Bn=[v for v in itertools.combinations(S,3) if not any(set(v)<=set(l) for l in ln) and not colAG(*v)]
            res=wuc([[int(x in v) for x in S] for v in Bn]); exc.append(dict(S=S,classes=cls,lines=[l for l in ln if len(l)>2],p=d['p'],nQ=len(Bn),res=[res[0],str(res[1])]))
            if res[0]!='WUC': return 'EXC-'+res[0],it,exc
            Cl=lambda t:any(set(t)<=set(l) for l in ln)
            Q.sol.add(z3.Or([v if K[a]!=K[b] else z3.Not(v) for (a,b),v in Q.par.items()]+[v if not Cl(t) else z3.Not(v) for t,v in Q.col.items()])); continue
        rng.shuffle(mx); mx.sort(key=lambda z:z[2][0]!='A')
        for u,v,G in mx[:maxadd]:
            pr=rng.choice([(a,b) for a,b in itertools.combinations(sorted(G[1]),2) if K[a]!=K[b]]) if G[0]=='N' else None
            mix.learn(Q,u,v,(G[0],G[1],pr))
if __name__=='__main__':
    n,part,parts=map(int,sys.argv[1:4]); start=int(sys.argv[4]) if len(sys.argv)>4 else 0; Ss={9:[range(9)],8:[range(1,9)],7:[[2,3,4,5,6,7,8]],6:[[3,4,5,6,7,8],[2,4,5,6,7,8]],5:[[4,5,6,7,8],[2,5,6,7,8]],4:[[5,6,7,8],[0,1,3,4]]}[n]
    jobs=[]
    for S in Ss:
        S=list(S); cs=[c for tw in (0,1) for c in orbits(S,tw)]; ct=len(cs); cs=[c for c in cs if feasible(S,c)]; print('#',S,'orbits',ct,'feasible',len(cs),flush=True)
        full=[g for g in GRP if set(g[x] for x in S)==set(S)]
        for c in cs:
            F={frozenset(X) for X in (c[1] if c[0]=='two' else [c[1]])}
            sg=[g for g in full if {frozenset(g[x] for x in X) for X in F}==F]; reps=[x for x in S if x==min(g[x] for g in sg)]
            # e up to Stab(S,cube). In mode om the choice "e = least element of its class" is only made if all e are listed.
            jobs+=[(S,c,mode,e,len(reps)==len(S)) for mode in('inc','om') for e in reps]
    jobs.sort(key=lambda j:j[1][0]!='two')
    print('# jobs',len(jobs),flush=True); t0=time.time(); st={}
    for i,(S,c,mode,e,mr) in enumerate(jobs):
        if i%parts!=part or i<start: continue
        t=time.time(); r,it,exc=run(S,c,mode,e,mr); st[r]=st.get(r,0)+1
        print(json.dumps(dict(i=i,S=S,cube=c,mode=mode,e=e,minrep=mr,r=r,it=it,t=round(time.time()-t,2),exc=exc)),flush=True)
    print('# DONE',st,round(time.time()-t0,1),flush=True)
