"""Controls for the all-subsets LC_f test of f12.py (same window routine): M(K4) x opposite pairs must fail for every f, P7 centroid must hold, F12 must fail."""
import io,contextlib,sys
with contextlib.redirect_stdout(io.StringIO()): import f12
from fractions import Fraction as F
pc=f12.pc
def setup(n,B1,B2,W,K):
    Q=sorted(set(B1)&set(B2)); r=pc(B1[0]); D={}
    wS=[sum(W[i] for i in range(n) if S>>i&1) for S in range(1<<n)]
    for i in range(n): D[tuple(b>>i&1 for b in Q)]=W[i]
    for B in (B1,B2):
        for S in range(1,1<<n):
            rk=max(pc(b&S) for b in B); s=rk*K-wS[S]; assert s>=0; v=tuple(rk-pc(b&S) for b in Q); D[v]=min(D.get(v,s),s)
    return Q,[(v,s) for v,s in D.items() if any(v)]
def run(name,n,B1,B2,W,K):
    Q,C=setup(n,B1,B2,W,K); m=min(s for v,s in C if s>0); f12.C=C; res=[]
    for fv in {v for v,s in C if s==m}:
        E=[i for i in range(len(Q)) if fv[i]==1]; one=sum(all(m*v[a]<=s for v,s in C) for a in E); odd=feas=0
        for a in E:
            for b in E:
                if a<b and (w:=f12.window(a,b,m)): feas+=1; odd+=(1 in w[2] and w[0]>0) or (1 in w[3] and w[1]<1)
        res.append((one,feas,odd))
    print(name,'|Q|',len(Q),'m',F(m,K),'(singles, feasible pairs, odd pairs) per f:',sorted(res),'LC_f holds for',sum(a>0 or c>0 for a,b,c in res),'of',len(res))
from sysx import parse
n,A,B,p=parse(open('k4c.in').readline()); run('M(K4) x pairs',n,sorted(A),sorted(B),[1]*n,2)
n,A,B,p=parse(open('p7c.in').readline()); run('P7 pair',n,sorted(A),sorted(B),[3]*n,7)
run('F12',12,sorted(f12.B1),sorted(f12.B2),f12.W,64)
