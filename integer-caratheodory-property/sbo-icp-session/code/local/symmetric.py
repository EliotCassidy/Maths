"""Exact test of the covering theorem for symmetric exchange digraphs. Standard library only."""
import itertools, random
from fractions import Fraction as F

def kernel(cols, n):
    """A rational dependency of the columns, or None."""
    k=len(cols); A=[[F(c[i]) for c in cols] for i in range(n)]; piv=[]; r=0
    for j in range(k):
        q=next((i for i in range(r,n) if A[i][j]),None)
        if q is None:
            v=[F(0)]*k; v[j]=F(1)
            for i,p in enumerate(piv): v[p]=-A[i][j]
            return v
        A[r],A[q]=A[q],A[r]; d=A[r][j]; A[r]=[x/d for x in A[r]]
        for i in range(n):
            if i!=r and A[i][j]: f=A[i][j]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        piv.append(j); r+=1

def construct(n, edges, loops, z_weights):
    """Follow the proof: basic solution, then one chordless odd circuit in each component that needs one."""
    y={e:w for e,w in z_weights.items() if w}
    vec=lambda S:[int(i in S) for i in range(n)]
    while True:
        es=list(y); v=kernel([vec(e) for e in es],n)
        if v is None: break
        if max(v)<=0: v=[-a for a in v]
        t=min(y[e]/a for e,a in zip(es,v) if a>0)
        y={e:y[e]-t*a for e,a in zip(es,v) if y[e]-t*a}
    G=set(edges); out=dict(y)
    deg={u:{e for e in y if u in e and len(e)==2} for u in range(n)}; left={e for e in y if len(e)==2}
    while True:                                                    # leaves removed: only circuits remain
        u=next((u for u in deg if len(deg[u]&left)==1),None)
        if u is None: break
        left-=deg[u]
    while left:
        e=min(left,key=sorted); a,b=sorted(e); C=[a]; prev=e; cur=b
        while cur!=a:
            C.append(cur); prev=next(f for f in deg[cur]&left if f!=prev); cur=next(iter(prev-{cur}))
        L=len(C); assert L%2==1 and L>=3
        ce={frozenset((C[i],C[(i+1)%L])) for i in range(L)}; left-=ce; S=list(range(L))      # positions on C, even gaps
        while True:
            one=next((i for i in S if C[i] in loops),None)
            if one is not None: S=[one]; break
            s=len(S); ch=next(((i,j) for i in range(s) for j in range(i+2,s) if (i,j)!=(0,s-1) and frozenset((C[S[i]],C[S[j]])) in G),None)
            if ch is None: break
            i,j=ch; A=S[i:j+1]; B=S[j:]+S[:i+1]; S=A if len(A)%2 else B
        M=set(); S.sort()
        for p,q in zip(S,S[1:]+[S[0]+L]):
            assert (q-p)%2
            for h in range(p+1,q,2): M.add(frozenset((C[h%L],C[(h+1)%L])))
        m=min(out[e] for e in ce-M)
        for e in ce: out[e]+= m if e in M else -m
        out={e:w for e,w in out.items() if w}; out[frozenset(C[i] for i in S)]=2*m
        global circuits,shorter; circuits+=1; shorter+=len(S)<L
    return out

# ---- checker, independent of the construction ----
def factor(S, arc):
    """Is there a permutation of S along arcs?"""
    mt={}
    def aug(a,seen):
        for b in S:
            if arc(a,b) and b not in seen:
                seen.add(b)
                if b not in mt or aug(mt[b],seen): mt[b]=a; return True
        return False
    return all(aug(a,set()) for a in S)
def irreducible(S, arc):
    S=sorted(S)
    if not factor(S,arc): return False
    return not any(factor((S[0],)+T,arc) and factor([s for s in S if s!=S[0] and s not in T],arc)
                   for k in range(len(S)-1) for T in itertools.combinations(S[1:],k))
def saturated(rows):
    """Integer elimination: independent, with all elementary divisors one."""
    A=[list(r) for r in rows]; n=len(A[0]); r=0
    for i in range(len(A)):
        while True:                                                # column operations on row i, columns i..n-1
            nz=[j for j in range(i,n) if A[i][j]]
            if not nz: return False
            p=min(nz,key=lambda j:abs(A[i][j]))
            for R in A: R[i],R[p]=R[p],R[i]
            if all(A[i][j]==0 for j in range(i+1,n)): break
            for j in range(i+1,n):
                q=A[i][j]//A[i][i]
                for R in A: R[j]-=q*R[i]
        if abs(A[i][i])!=1: return False
    return True
def det(A,p):
    A=[r[:] for r in A]; n=len(A); d=1
    for i in range(n):
        q=next((k for k in range(i,n) if A[k][i]%p),None)
        if q is None: return 0
        if q!=i: A[i],A[q]=A[q],A[i]; d=-d
        d=d*A[i][i]%p; inv=pow(A[i][i],-1,p)
        for k in range(i+1,n):
            f=A[k][i]*inv%p; A[k]=[(x-f*y)%p for x,y in zip(A[k],A[i])]
    return d%p

circuits=shorter=0
if __name__=="__main__":
    rng=random.Random(5); pts=sets=bad2=0; sizes={}
    for _ in range(3000):
        n=rng.randint(3,10); q=rng.uniform(.2,.8); loops={u for u in range(n) if rng.random()<rng.choice((0,0,.2))}
        allE=[frozenset(e) for e in itertools.combinations(range(n),2) if rng.random()<q]
        edges=[e for e in allE if not e<=loops]                    # an edge between two loops is their sum
        gens=edges+[frozenset((u,)) for u in loops]
        if not gens: continue
        w={e:F(rng.randint(1,30),rng.randint(1,9)) for e in gens if rng.random()<.8}
        if not w: continue
        out=construct(n,edges,loops,w); pts+=1
        arc=lambda a,b:(a in loops) if a==b else frozenset((a,b)) in allE_
        allE_=set(allE)
        assert all(c>0 for c in out.values())
        assert all(sum(c for S,c in out.items() if u in S)==sum(c for e,c in w.items() if u in e) for u in range(n))
        assert saturated([[int(u in S) for u in range(n)] for S in out])
        p=101; A=[[0]*n for _ in range(n)]
        for e in allE: a,b=e; A[a][b]=A[b][a]=rng.randint(1,p-1)
        for u in loops: A[u][u]=rng.randint(1,p-1)
        for S in out:
            assert irreducible(S,arc); sets+=1; sizes[len(S)]=sizes.get(len(S),0)+1
            assert det([[A[a][b] for b in S] for a in S],p)
            bad2+=det([[int(bool(A[a][b])) for b in S] for a in S],2)==0
    print("points",pts,"sets",sets,"by size",dict(sorted(sizes.items()))); print("circuits",circuits,"shortened",shorter)
    print("control over GF(2): sets that are not common bases",bad2)
    assert not saturated([[1,1,0],[0,1,1],[1,0,1]]); print("control: the three edges of a triangle are not saturated")
