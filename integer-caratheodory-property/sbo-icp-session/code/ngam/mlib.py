"""Matroids as sorted lists of base bit masks on {0..n-1}. Exact integers / Fractions only."""
import itertools, random
from fractions import Fraction as F
from math import gcd, comb
pc=lambda x: bin(x).count('1')
def uniform(r,n): return sorted([sum(1<<i for i in c) for c in itertools.combinations(range(n),r)])
def ag23():                                   # points 0..8 = (x,y) in F3^2, 72 bases
    out=[]
    for c in itertools.combinations(range(9),3):
        if any(sum(i%3 for i in c)%3!=0 or sum(i//3 for i in c)%3!=0 for _ in (0,)): out.append(sum(1<<i for i in c))
    return sorted(out)
def vamos():                                  # 65 bases; circuit-hyperplanes ab ac ad bc bd (pairs a=01,b=23,c=45,d=67; cd missing)
    ch={0b1111,0b110011,0b11000011,0b111100,0b11001100}
    return [b for b in uniform(4,8) if b not in ch]
def lines(n,L):                               # simple rank-3 matroid with given lines (tuples)
    return [b for b in uniform(3,n) if not any(pc(b&sum(1<<i for i in l))==3 for l in L)]
def dual(n,B): f=(1<<n)-1; return sorted(f^b for b in B)
def relabel(B,p): return sorted(sum(1<<p[i] for i in range(len(p)) if b>>i&1) for b in B)
def dsum(n1,B1,n2,B2): return n1+n2,sorted(a|b<<n1 for a in B1 for b in B2)
def trunc(B,k):
    S=set(B); r=pc(B[0])
    for _ in range(r-k): S={b&~(1<<i) for b in S for i in range(b.bit_length()) if b>>i&1}
    return sorted(S)
def twosum(n1,B1,e1,n2,B2,e2):
    """2-sum at e1,e2; elements: E1-e1 (order kept), then E2-e2"""
    d=lambda b,e:(b&((1<<e)-1))|(b>>(e+1)<<e)
    a0=[d(b,e1) for b in B1 if not b>>e1&1]; a1=[d(b,e1) for b in B1 if b>>e1&1]
    b0=[d(b,e2) for b in B2 if not b>>e2&1]; b1=[d(b,e2) for b in B2 if b>>e2&1]; s=n1-1
    return n1+n2-2,sorted([a|b<<s for a in a0 for b in b1]+[a|b<<s for a in a1 for b in b0])
def partition(blocks,caps=None):
    caps=caps or [1]*len(blocks)
    return sorted(sum(1<<x for c in q for x in c) for q in itertools.product(*[list(itertools.combinations(b,k)) for b,k in zip(blocks,caps)]))
def transversal(sets):
    c={0}
    for A in sets: c={S|1<<x for S in c for x in A if not S>>x&1}
    return sorted(c)
def rank_table(n,B):                          # via independence closure, exact
    N=1<<n; ind=bytearray(N)
    st=list(B)
    for b in B: ind[b]=1
    while st:
        b=st.pop(); x=b
        while x:
            l=x&-x; x^=l
            if not ind[b^l]: ind[b^l]=1; st.append(b^l)
    r=[0]*N
    for S in range(1,N):
        if ind[S]: r[S]=pc(S)
        else:
            x=S;m=0
            while x:
                l=x&-x;x^=l;m=max(m,r[S^l])
            r[S]=m
    return r
def freecoext(n,B): m,D=n+1,dual(n,B); r=pc(D[0]); return m,dual(m,trunc(sorted(b|1<<n for b in D),r))
def freeext(n,B): r=pc(B[0]); return n+1,trunc(sorted(b|1<<n for b in B),r)
def principal(n,B,Fl):
    """principal extension: new element n placed freely on the flat spanned by mask Fl"""
    S=set(B); return n+1,sorted(S.union(_pe(n,S,Fl)))
def _pe(n,S,Fl):
    out=set()                                 # I+new is a base iff some x in Fl has I+x a base
    for b in S:
        for i in range(n):
            if b>>i&1 and Fl>>i&1: out.add(b&~(1<<i)|1<<n)
    return sorted(out)
def minor(n,B,contract,delete):
    """returns (labels, bases) ; masks contract, delete"""
    keep=[i for i in range(n) if not (contract|delete)>>i&1]; m=max(pc(b&contract) for b in B); T=[b for b in B if pc(b&contract)==m]
    q=min(pc(b&delete) for b in T); T=[b for b in T if pc(b&delete)==q]
    return keep,sorted({sum(1<<j for j,i in enumerate(keep) if b>>i&1) for b in T})
def components(n,B):
    p=list(range(n)); S=set(B); b=B[0]
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for i in range(n):
        if b>>i&1:
            for j in range(n):
                if not b>>j&1 and (b^1<<i|1<<j) in S: p[f(i)]=f(j)
    return len({f(i) for i in range(n)})
def affdim(vs,n):
    from itertools import islice
    rows=[]; o=vs[0]; piv={}
    for v in vs[1:]:
        r=[F((v>>i&1)-(o>>i&1)) for i in range(n)]
        for c,q in piv.items():
            if r[c]: f=r[c]; r=[a-f*b for a,b in zip(r,q)]
        c=next((i for i in range(n) if r[i]),None)
        if c is None: continue
        r=[a/r[c] for a in r]
        for d in piv:
            if piv[d][c]: f=piv[d][c]; piv[d]=[a-f*b for a,b in zip(piv[d],r)]
        piv[c]=r
    return len(piv)
def product_sep(n,B,E1):
    """is {bases with |B cap E1| = j} a product for every j?"""
    lv={}
    for b in B: lv.setdefault(pc(b&E1),[set(),set(),0]); q=lv[pc(b&E1)]; q[0].add(b&E1); q[1].add(b&~E1); q[2]+=1
    return all(len(a)*len(c)==k for a,c,k in lv.values())
def common_product_seps(n,A,B):
    return [S for S in range(1,1<<(n-1)) if 2<=pc(S)<=n-2 and product_sep(n,A,S) and product_sep(n,B,S)]
def saturated(vs,n):
    """vs affinely independent and the simplex saturated: homogenised rows have elementary divisors all 1 (gcd elimination)"""
    M=[[1]+[v>>i&1 for i in range(n)] for v in vs]; k=len(M); idx=1
    r=0; cols=list(range(n+1))
    # column operations to lower-triangular form; index = product of |pivots|  (lattice index of Z^{n+1}∩span over row lattice)
    A=[list(x) for x in zip(*M)]              # A[c][row]
    for row in range(k):
        while True:
            nz=[c for c in range(r,len(A)) if A[c][row]]
            if not nz: return False,0
            c=min(nz,key=lambda c:abs(A[c][row])); A[r],A[c]=A[c],A[r]
            if len(nz)==1: break
            for c in range(r+1,len(A)):
                q=A[c][row]//A[r][row]
                if q: A[c]=[a-q*b for a,b in zip(A[c],A[r])]
        idx*=abs(A[r][row]); r+=1
    return idx==1,idx
def solve(vs,p,n):
    """exact barycentric coordinates of p (Fractions) in affinely independent vs, or None"""
    k=len(vs); M=[[F(1)]*k+[F(1)]]+[[F(v>>i&1) for v in vs]+[F(p[i])] for i in range(n)]
    r=0
    for c in range(k):
        q=next((i for i in range(r,n+1) if M[i][c]),None)
        if q is None: return None
        M[r],M[q]=M[q],M[r]; t=M[r][c]; M[r]=[a/t for a in M[r]]
        for i in range(n+1):
            if i!=r and M[i][c]: t=M[i][c]; M[i]=[a-t*b for a,b in zip(M[i],M[r])]
        r+=1
    if any(M[i][k] for i in range(r,n+1)): return None
    return [M[i][k] for i in range(k)]
