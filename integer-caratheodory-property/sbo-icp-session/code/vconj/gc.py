"""Gammoid covers.  M is gammoid-covered (GC) if B(M) = union of B(G) over gammoids G with bases(G) <= bases(M).
CEGAR: z3 (exact, rationals) looks for p in B(M) outside all B(G_i) found so far; a MILP looks for a gammoid G = T/Z
(T transversal on E+Z with r+|Z| bins, |Z| <= kmax) with p in B(G), bases(G) <= bases(M).  G is recomputed exactly
from its presentation (bases by brute-force matching), and checked to be contained in M.
Result 'GC' is exact: z3 unsat + explicit presentations.  Result 'stuck' only says: no such G with |Z|<=kmax found by MILP."""
import itertools, random, sys, time, json
import numpy as np, z3
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
pc=lambda x:bin(x).count('1')
def bases_TZ(A,n,r,k):
    """A: list of n+k bin-masks (elements 0..n-1, then Z). bases of T/Z of size r (requires full matching of size r+k)"""
    reach0={0}
    for z in range(k): reach0={s|1<<j for s in reach0 for j in range(r+k) if A[n+z]>>j&1 and not s>>j&1}
    out=[]
    def rec(i,B,c,st):
        if not st: return
        if c==r: out.append(B); return
        if n-i<r-c: return
        rec(i+1,B,c,st)
        rec(i+1,B|1<<i,c+1,{s|1<<j for s in st for j in range(r+k) if A[i]>>j&1 and not s>>j&1})
    rec(0,0,0,reach0); return out
def rank_ineqs(B,n):
    """connected-flat-free simple version: all S with r(S)<|S|, keep closed sets only"""
    r=pc(B[0]); R=[max(pc(S&b) for b in B) for S in range(1<<n)]; out=[]
    for S in range(1,1<<n):
        if R[S]<min(pc(S),r) or (pc(S)==1 and R[S]==0) or 0:
            if all(R[S|1<<f]>R[S] for f in range(n) if not S>>f&1): out.append((S,R[S]))
    return out
def find_G(M,n,r,p,k,tl=60,rng=None):
    Ms=set(M); allr=[sum(1<<i for i in c) for c in itertools.combinations(range(n),r)]
    supp=[i for i in range(n) if p[i]>0]; b=r+k; N=n+k; pp=[float(x) for x in p]+[1.0]*k
    bad=[H for H in allr if H not in Ms and all(p[i]>0 for i in range(n) if H>>i&1)]
    nv=2*N*b; opts=[]; 
    for H in bad:
        els=[i for i in range(n) if H>>i&1]+list(range(n,N)); L=[]
        for s in range(2,len(els)+1):
            for S in itertools.combinations(els,s):
                for J in itertools.combinations(range(b),s-1): L.append((S,J))
        opts.append((nv,L)); nv+=len(L)
    Y=lambda i,j:i*b+j; Zv=lambda i,j:N*b+i*b+j
    rows=[];lo=[];hi=[]
    for i in range(N): rows.append({Y(i,j):1 for j in range(b)}); lo.append(pp[i]);hi.append(pp[i])
    for j in range(b): rows.append({Y(i,j):1 for i in range(N)}); lo.append(1);hi.append(1)
    for i in range(N):
        for j in range(b): rows.append({Y(i,j):1,Zv(i,j):-1}); lo.append(-np.inf);hi.append(0)
    for off,L in opts:
        rows.append({off+q:1 for q in range(len(L))}); lo.append(1);hi.append(np.inf)
        agg={}
        for q,(S,J) in enumerate(L):
            for i in S:
                for j in range(b):
                    if j not in J: agg.setdefault((i,j,S[0] if 0 else 0),[]).append(off+q)
        # w_q <= 1 - z_ij ; w integral with sum>=1 : aggregated (sum over q of a chosen single option) valid if exactly one w chosen
        for (i,j,_),qs in agg.items():
            d={q:1 for q in qs}; d[Zv(i,j)]=1; rows.append(d); lo.append(-np.inf); hi.append(1)
    A=lil_matrix((len(rows),nv))
    for a,d in enumerate(rows):
        for c,v in d.items(): A[a,c]=v
    integ=np.zeros(nv); integ[N*b:]=1; c=np.zeros(nv)
    if rng is not None: c[N*b:2*N*b]=[-rng.random() for _ in range(N*b)]
    for off,L in opts: pass
    # sum of w = 1 (exactly one certificate per H; w.l.o.g.)
    for idx,(off,L) in enumerate(opts): pass
    hi=np.array(hi,float); lo=np.array(lo,float)
    for a,d in enumerate(rows):
        if lo[a]==1 and hi[a]==np.inf: hi[a]=1
    ub=np.ones(nv)
    for i in range(n):
        if p[i]==0:
            for j in range(b): ub[Zv(i,j)]=0
    res=milp(c,constraints=LinearConstraint(A.tocsr(),lo,hi),integrality=integ,bounds=Bounds(np.zeros(nv),ub),options=dict(time_limit=tl,mip_rel_gap=0.5 if rng is not None else 0))
    if res.x is None: return None,res.message
    z=[[res.x[Zv(i,j)]>.5 for j in range(b)] for i in range(N)]
    return [sum(1<<j for j in range(b) if z[i][j]) for i in range(N)],'ok'
def in_B(p,ineq): return all(sum(p[i] for i in range(len(p)) if S>>i&1)<=k for S,k in ineq)
def cover(M,n,kmax=1,rng=random.Random(1),maxit=300,tl=60,verbose=False):
    r=pc(M[0]); Ms=set(M); xs=[z3.Real('x%d'%i) for i in range(n)]; s=z3.Solver()
    for x in xs: s.add(x>=0,x<=1)
    s.add(z3.Sum(xs)==r)
    for S,k in rank_ineqs(M,n): s.add(z3.Sum([xs[i] for i in range(n) if S>>i&1])<=k)
    G=[]
    for it in range(maxit):
        if s.check()==z3.unsat: return 'GC',G
        m=s.model(); p=[]
        for x in xs: v=m.eval(x,model_completion=True); p.append(Fr(v.numerator_as_long(),v.denominator_as_long()))
        A=None
        for k in range(kmax+1):
            A,msg=find_G(M,n,r,p,k,tl,rng)
            if A: break
        if not A: return 'stuck',G,p,msg
        # greedy enlargement
        ijs=[(i,j) for i in range(n+k) for j in range(r+k) if not A[i]>>j&1]; rng.shuffle(ijs)
        B=bases_TZ(A,n,r,k)
        for i,j in ijs:
            A2=list(A); A2[i]|=1<<j; B2=bases_TZ(A2,n,r,k)
            if set(B2)<=Ms: A=A2; B=B2
        assert B and set(B)<=Ms
        iq=rank_ineqs(B,n); zero=[]
        if not in_B(p,iq): return 'numerical',G,p,A
        G.append((k,A,B)); s.add(z3.Or([z3.Sum([xs[i] for i in range(n) if S>>i&1])>kk for S,kk in iq]))
        if verbose: print(it,'k',k,'|G|',len(B),'of',len(M),[str(x) for x in p],flush=True)
    return 'maxit',G
if __name__=='__main__':
    sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w18/lib'); import cert
    K4=[7+0]; 
    E=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
    def forest(c):
        par=list(range(4))
        def f(x):
            while par[x]!=x:x=par[x]
            return x
        for i in c:
            a,b=f(E[i][0]),f(E[i][1])
            if a==b:return False
            par[a]=b
        return True
    K4=[sum(1<<i for i in c) for c in itertools.combinations(range(6),3) if forest(c)]
    for k in (0,1,2):
        t=time.time(); R=cover(K4,6,k); print('K4 kmax',k,R[0],len(R[1]),[str(x) for x in R[2]] if len(R)>2 else '',R[-1] if R[0]=='stuck' else '',round(time.time()-t,1),flush=True)
    n,B,_=cert.vamos(); t=time.time(); R=cover(B,n,1,verbose=True); print('V8',R[0],len(R[1]),R[2:] ,round(time.time()-t,1))
