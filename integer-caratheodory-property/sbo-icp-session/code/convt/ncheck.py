"""Independent checker of a certificate (no import from nwin/ncert; everything is recomputed from the vectors).  usage: ncheck.py N cert.json [nodec]
A state = weights m, pattern set P. Claim: if w=sum m_i v_i (v_i common bases of an SBO pair) and all fractional rows of (v_1..v_k) are in P, then w/N lies in a saturated simplex."""
import json,sys
from itertools import product,permutations
from math import gcd
N=int(sys.argv[1]); C=json.load(open(sys.argv[2])); nodec=len(sys.argv)>3
def hnf_unimodular(rows,k):          # do rows + (1..1) generate Z^k ?
    A=[list(r) for r in rows]+[[1]*k]; r=0
    for c in range(k):
        while True:
            nz=[i for i in range(r,len(A)) if A[i][c]]
            if not nz: return False
            p=min(nz,key=lambda i:abs(A[i][c])); A[r],A[p]=A[p],A[r]; f=False
            for i in range(r+1,len(A)):
                if A[i][c]: q=A[i][c]//A[r][c]; A[i]=[a-q*b for a,b in zip(A[i],A[r])]; f|=A[i][c]!=0
            if not f: break
        if abs(A[r][c])!=1: return False
        r+=1
    return True
def covered(P,k,Ss):
    """every subset R of P whose rows do not generate Z^k is inside a listed S.  Exhaustive over subsets if |P|<=14, else over all characters of prime order <= k! bound"""
    Ss=[set(map(tuple,S)) for S in Ss]
    if len(P)<=14:
        for b in range(1<<len(P)):
            R=[P[i] for i in range(len(P)) if b>>i&1]
            if not any(set(R)<=S for S in Ss) and not hnf_unimodular(R,k): return False
        return True
    H=int((k+1)**((k+1)/2)/2**k)+1      # Hadamard bound for 0/1 determinants of order k
    for l in [q for q in range(2,H+1) if all(q%d for d in range(2,q))]:
        for c in product(range(l),repeat=k-1):
            c=c+((-sum(c))%l,)
            if any(c) and next(x for x in c if x)==1:
                R={x for x in P if sum(a*b for a,b in zip(c,x))%l==0}
                if not any(R<=S for S in Ss): return False
    return True
def target(m,S,mv):
    """new weights, new pattern set; checks sum m_i v_i is preserved row by row"""
    k=len(m); out=set()
    if mv[0]=='merge':
        i,j=mv[1:]; assert all(x[i]==x[j] for x in S) and i!=j; m2=[m[a]+(m[i] if a==j else 0) for a in range(k) if a!=i]; new=[(x,tuple(x[a] for a in range(k) if a!=i)) for x in S]
    elif mv[0]=='shift':
        c=mv[1]; assert sum(c)==0 and any(c) and all(sum(a*b for a,b in zip(c,x))==0 for x in S); t=min(m[i] for i in range(k) if c[i]<0); q=[a+t*b for a,b in zip(m,c)]; assert min(q)==0
        keep=[a for a in range(k) if q[a]]; m2=[q[a] for a in keep]; new=[(x,tuple(x[a] for a in keep)) for x in S]
    else:
        assert not nodec,'decomposition step needed (SBO)'
        _,l,f,t=mv; assert sum(f)%l==0 and all(0<=t*f[i]<=l*m[i] for i in range(k)); d=sum(f)//l; g=[l*m[i]-t*f[i] for i in range(k)]; h=[a%l for a in g]; q=[a//l for a in g]; assert sum(h)%l==0; e=sum(h)//l
        keep=[i for i in range(k) if q[i]]; m2=[t]*d+[1]*e+[q[i] for i in keep]; new=[]
        for x in S:
            z=sum(a*b for a,b in zip(f,x)); y=sum(a*b for a,b in zip(h,x)); assert z%l==0 and y%l==0      # integral points of dQ and eQ
            for a in product((0,1),repeat=d):
                if sum(a)*l==z:
                    for b in product((0,1),repeat=e):
                        if sum(b)*l==y: new.append((x,a+b+tuple(x[i] for i in keep)))
    assert sum(m2)==sum(m)==N
    for x,y in new: assert sum(a*b for a,b in zip(m,x))==sum(a*b for a,b in zip(m2,y)); out.add(y)
    return m2,out
def iso(m,P,m2,P2):
    P2=set(map(tuple,P2)); k=len(m)
    return k==len(m2) and any(all(m[p[i]]==m2[i] for i in range(k)) and all(tuple(x[p[i]] for i in range(k)) in P2 for x in P) for p in permutations(range(k)))
nd=0
for n,st in enumerate(C):
    m=st['m']; P=[tuple(x) for x in st['P']]; k=len(m); assert sum(m)==N and min(m)>=1
    if k==1: assert not st['moves']; continue
    assert covered(P,k,[q['S'] for q in st['moves']]),('uncovered',n)
    for q in st['moves']:
        assert q['to']<n; a,b=target(m,[tuple(x) for x in q['S']],q['mv']); nd+=q['mv'][0]=='dec'; T=C[q['to']]; assert iso(a,b,T['m'],T['P']),('target',n)
top=C[-1]; assert top['m']==[1]*N and set(map(tuple,top['P']))=={x for x in product((0,1),repeat=N) if 2<=sum(x)<=N-2}
print('certificate OK: N =',N,' states',len(C),' decomposition moves',nd)
