"""Exact checks for the gap wall report. Integers and fractions only.
Finds gap walls of random gluings and checks the exchange lemma at them."""
import sys,random,itertools
from fractions import Fraction as F
from common import ND,common
from wall import index,solve
def inverse(R):
    k=len(R); A=[[F(x) for x in r]+[F(i==j) for j in range(k)] for i,r in enumerate(R)]
    for c in range(k):
        q=next((i for i in range(c,k) if A[i][c]),None)
        if q is None: return None
        A[c],A[q]=A[q],A[c]; z=A[c][c]; A[c]=[a/z for a in A[c]]
        for i in range(k):
            if i!=c and A[i][c]: z=A[i][c]; A[i]=[a-z*b for a,b in zip(A[i],A[c])]
    return [r[k:] for r in A]
def bijections(S,u,v):
    """all strong bijections from u-v to v-u"""
    x=sorted(u-v); y=sorted(v-u)
    for q in itertools.permutations(y):
        if all(frozenset(u-{x[i] for i in X}|{q[i] for i in X}) in S for k in range(len(x)+1) for X in itertools.combinations(range(len(x)),k)): yield dict(zip(x,q))
def pair(names,rng):
    t=sum(ND[s][0] for s in names); m=t//2; o=list(range(t)); rng.shuffle(o); var=[None]*t
    for i in range(m): var[o[2*i]]=(i,0); var[o[2*i+1]]=(i,1)
    return var,m
def run(a):
    names,seed,lim=a; rng=random.Random(seed); out={k:0 for k in ('walls','gap','pairs','one positive','closest','two cycles')}
    while out['gap']<lim:
        var,m=pair(names,rng); V=[v+(1,) for v in common(names,var,m)]
        if len(V)<m: continue
        J=[]; E=[]                       # rank; only pairs whose affine hull is cut out by one coordinate relation or none
        b=rng.sample(V,min(len(V),60)); base=[]
        for v in b:
            if solve(base,v) is None and index(base+[v]): base.append(v)
        D=len(base)
        if index(base)!=1: continue
        co=[solve(base,v) for v in V]
        if any(x.denominator!=1 for c in co for x in c): continue
        for _ in range(60):
            s=rng.sample(range(len(V)),D); I=inverse([co[i] for i in s])
            if I is None or any(x.denominator!=1 for r in I for x in r): continue
            # heights: coordinates of every base in the simplex s
            H=[[sum(c[j]*I[j][i] for j in range(D)) for i in range(D)] for c in co]
            for w in range(D):
                out['walls']+=1; neg=[h[w] for h in H if h[w]<0]
                if not neg or max(neg)>-2: continue
                out['gap']+=1; mn=-max(neg)
                if len(names)==2 and names[0]!='K4':   # exchange lemma: u of least height beyond the wall, v at height one before it
                    N=[(ND[x][0],set(frozenset(e for e in range(ND[x][0]) if B>>e&1) for B in ND[x][2])) for x in names]; n1=N[0][0]
                    part=lambda v:[frozenset(e-o for e in range(o,o+n) if v[var[e][0]]^var[e][1]) for o,n in ((0,n1),(n1,N[1][0]))]
                    def cycles(a,c):
                        """height changes of all cycles, for every choice of bijections"""
                        A,C=part(V[a]),part(V[c]); ph=[list(bijections(N[i][1],A[i],C[i])) for i in (0,1)]; assert ph[0] and ph[1]
                        for f1,f2 in itertools.product(*ph):
                            comp={j:j for j in range(m) if V[a][j]!=V[c][j]}       # cycles as components on the changed coordinates
                            def find(x):
                                while comp[x]!=x: x=comp[x]
                                return x
                            for f,o in ((f1,0),(f2,n1)):
                                for e,g in f.items(): comp[find(var[e+o][0])]=find(var[g+o][0])
                            cyc={}
                            for j in comp: cyc.setdefault(find(j),[]).append(j)
                            yield [H[V.index(tuple(V[c][j] if j in g else V[a][j] for j in range(m))+(1,))][w]-H[a][w] for g in cyc.values()]
                    for a in range(len(V)):
                        for c in range(len(V)):
                            if H[a][w]==-mn and H[c][w]==1:
                                for hs in cycles(a,c):
                                    sums={sum(X) for k in range(1,len(hs)+1) for X in itertools.combinations(hs,k)}
                                    assert not any(1<=x<=mn for x in sums); out['pairs']+=1; out['one positive']+=sum(h>0 for h in hs)==1
                    ds=lambda a,c:sum(x!=y for x,y in zip(V[a],V[c])); cross=[(ds(a,c),a,c) for a in range(len(V)) if H[a][w]<0 for c in range(len(V)) if H[c][w]>0]; d0=min(cross)[0]
                    for d,a,c in cross:
                        if d==d0:
                            for hs in cycles(a,c): assert len(hs)==1 or (len(hs)==2 and hs[0]==hs[1]==-H[a][w]==H[c][w]); out['closest']+=1; out['two cycles']+=len(hs)==2
    return names,out
if __name__=='__main__':
    from multiprocessing import Pool
    T=[(['P7','P7d'],3,35),(['P7','P7d'],4,35),(['X8','X8d'],5,14),(['AG','AGd'],6,8)]
    with Pool(4) as P:
        for n,o in P.imap(run,T): print(*n,o,flush=True)
