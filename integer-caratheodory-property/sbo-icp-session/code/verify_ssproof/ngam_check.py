# independent test of Lemma U1 / U2 / Theorem U; own code, no LP, no agent modules
import itertools as I, random
from fractions import Fraction as F
R=random.Random(7)
def bases_from_ind(ind,r): return {s for s in ind if len(s)==r}
def lin(n,r,p):   # random linear matroid over GF(p): bases of size = rank
    while 1:
        M=[[R.randrange(p) for _ in range(r)] for _ in range(n)]
        def rk(S):
            A=[M[i][:] for i in S]; k=0
            for c in range(r):
                q=next((i for i in range(k,len(A)) if A[i][c]%p),None)
                if q is None: continue
                A[k],A[q]=A[q],A[k]; inv=pow(A[k][c],-1,p); A[k]=[a*inv%p for a in A[k]]
                for i in range(len(A)):
                    if i!=k: f=A[i][c]; A[i]=[(a-f*b)%p for a,b in zip(A[i],A[k])]
                k+=1
            return k
        if rk(range(n))==r: return {frozenset(c) for c in I.combinations(range(n),r) if rk(c)==r}
def ind(B): return {frozenset(c) for b in B for k in range(len(b)+1) for c in I.combinations(b,k)}
def tsum(B1,B2,n1,r): 
    A=ind(B1); C=[frozenset(x+n1 for x in s) for s in ind(B2)]
    return {a|c for a in A for c in C if len(a)+len(c)==r}
def ismat(B): return all(any((a-{x})|{y} in B for y in b-a) for a in B for b in B for x in a-b)
def det(M):
    M=[[F(x) for x in r] for r in M]; d=F(1); n=len(M)
    for c in range(n):
        q=next((i for i in range(c,n) if M[i][c]),None)
        if q is None: return 0
        if q!=c: M[c],M[q]=M[q],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return int(d)
from math import gcd
def index(vs,E): # gcd of maximal minors
    A=[[1]+[int(e in v) for e in E] for v in vs]; g=0
    for c in I.combinations(range(len(E)+1),len(vs)):
        g=gcd(g,det([[r[j] for j in c] for r in A]))
        if g==1: return 1
    return g
def bary(vs,p,E):
    k=len(vs); M=[[F(1)]*k+[F(1)]]+[[F(int(e in v)) for v in vs]+[p[e]] for e in E]; r=0
    for c in range(k):
        q=next((i for i in range(r,len(M)) if M[i][c]),None)
        if q is None: return None
        M[r],M[q]=M[q],M[r]; t=M[r][c]; M[r]=[a/t for a in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return None if any(M[i][k] for i in range(r,len(M))) else [M[i][k] for i in range(k)]
def allsat(Q,p,E): # exhaustive: some index-1 simplex with p in relative interior?  also returns all indices
    Q=[b for b in Q if all(p[e]>0 for e in b) and all(e in b for e in E if p[e]==1)]; best=None; idx=set()
    for k in range(1,len(E)+1):
        for vs in I.combinations(Q,k):
            l=bary(vs,p,E)
            if l and min(l)>0:
                i=index(vs,E); idx.add(i)
                if i==1: return (vs,l),idx
    return None,idx
st=dict(U1=0,glued=0,piecebad=0,pairs=0)
for t in range(150):
    n1,n2=R.choice([(3,3),(4,3),(3,4),(4,2)]); q=R.choice([2,3,5]); a1,a2=R.randint(1,min(3,n1)),R.randint(1,min(2,n2))
    r=R.randint(2,a1+a2); E=list(range(n1+n2)); E1=set(range(n1)); E2=set(E)-E1
    M=[tsum(lin(n1,a1,q),lin(n2,a2,q),n1,r) for _ in (0,1)]
    assert all(map(ismat,M)); Q=[b for b in M[0] if b in M[1]]
    if len(Q)<3: continue
    st['pairs']+=1
    for _ in range(3):
        vs=R.sample(Q,min(len(Q),R.randint(2,6))); w=[R.randint(1,4) for _ in vs]; s=sum(w)
        p={e:F(sum(x for x,v in zip(w,vs) if e in v),s) for e in E}; a=sum(p[e] for e in E1); i=a.numerator//a.denominator; lam=a-i
        if lam==0: continue
        N1=[{(b&E1)|(frozenset() if len(b&E1)==i+1 else {'e'}) for b in m if len(b&E1) in(i,i+1)} for m in M]
        N2=[{(b&E2)|({'e'} if len(b&E1)==i+1 else frozenset()) for b in m if len(b&E1) in(i,i+1)} for m in M]
        assert all(ismat(set(map(frozenset,x))) for x in N1+N2); st['U1']+=4   # pieces are matroids, two levels both present (U2)
        assert all(len({len(b&E1) for b in m}&{i,i+1})==2 for m in M)
        o=[]
        for (X,Y),side,t0 in ((N1,E1,1-lam),(N2,E2,lam)):
            pp={e:p[e] for e in side}; pp['e']=t0; o.append(allsat([frozenset(b) for b in X if b in Y],pp,sorted(side)+['e'])[0])
        if None in o: st['piecebad']+=1; continue
        res=[]
        for g in (0,1):
            U=[[v-{'e'},l] for v,l in zip(*o[0]) if ('e' in v)==(g==0)]; V=[[v-{'e'},l] for v,l in zip(*o[1]) if ('e' in v)==(g==1)]
            assert sum(l for _,l in U)==sum(l for _,l in V)
            while U and V:
                z=min(U[0][1],V[0][1]); res.append((U[0][0]|V[0][0],z)); U[0][1]-=z; V[0][1]-=z
                if not U[0][1]: U.pop(0)
                if not V[0][1]: V.pop(0)
        zs=[z for z,_ in res]; assert all(z in M[0] and z in M[1] for z in zs)
        assert all(sum(l for z,l in res if e in z)==p[e] for e in E); assert bary(zs,p,E) is not None and index(zs,E)==1; st['glued']+=1
print(st,'all assertions passed')
