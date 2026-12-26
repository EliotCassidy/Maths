"""Exact pointwise test of the peeling rules (integers only). Point = (w,k): p=w/k, sum w = r k.
rule1p: all v with a Rule 1' choice.  rule2: Rule 2 of ag23_REPORT (total weight m, both eligible).
rule2g: general two-base rule: weights l,q>0, two inequalities g1,g2 vanishing at the remainder with |det|=1."""
import itertools
from fractions import Fraction as F
pc=lambda x:bin(x).count('1')
def flats(B,n):
    r=[0]*(1<<n)
    for S in range(1<<n): r[S]=max(pc(S&b) for b in B)
    R=r[-1]
    return {S:r[S] for S in range(1,1<<n) if r[S]<R and all(S>>x&1 or r[S|1<<x]>r[S] for x in range(n))}
class Pair:
    def __init__(s,n,B1,B2,sub=True):
        s.n=n; s.B1=B1; s.B2=B2; s2=set(B2); s.Q=[b for b in B1 if b in s2]; s.r=pc(B1[0])
        d={}
        for B in (B1,B2):
            for S,q in flats(B,n).items(): d[S]=min(q,d.get(S,99))
        s.cls=[S for S in d if d[S]==1]; s.F=[(S,q) for S,q in d.items() if q>=2 and pc(S)>q]
        s.ineq=[('x',1<<e,0) for e in range(n)]+[('c',S,1) for S in s.cls]+[('f',S,q) for S,q in s.F]
        s.h=[[(pc(b&S) if t=='x' else q-pc(b&S)) for t,S,q in s.ineq] for b in s.Q]
    def slack(s,w,k):
        wt=lambda S:sum(w[i] for i in range(s.n) if S>>i&1)
        return [wt(S) if t=='x' else q*k-wt(S) for t,S,q in s.ineq]
    def face(s,w,k):
        sl=s.slack(w,k); assert min(sl)>=0 and sum(w)==s.r*k
        z=[i for i,x in enumerate(sl) if x==0]
        return sl,[j for j,h in enumerate(s.h) if all(h[i]==0 for i in z)]
    def rule1p(s,w,k):
        sl,fa=s.face(w,k); out=[]
        for j in fa:
            h=s.h[j]; g=min((sl[i],i) for i in range(len(sl)) if h[i]==1)
            if all(sl[i]>=h[i]*g[0] for i in range(len(sl))): out.append((s.Q[j],g[0],s.ineq[g[1]]))
        return out
    def m(s,w,k):
        sl=s.slack(w,k); a=[(sl[i],i) for i,(t,S,q) in enumerate(s.ineq) if t in 'xc' and sl[i]>0]
        m=min(a)[0]; return m,[i for x,i in a if x==m]
    def windows(s,w,k):
        """for every functional f attaining m: list of (u,v,lo,hi) real windows of weight on u (total m), eligible u,v"""
        sl,fa=s.face(w,k); m,fs=s.m(w,k); out=[]
        for f in fs:
            E=[j for j in fa if s.h[j][f]==1]
            for u,v in itertools.combinations_with_replacement(E,2):
                lo,hi=F(0),F(m); ok=True
                for i in range(len(sl)):
                    a,b=s.h[u][i],s.h[v][i]        # l*a+(m-l)*b <= sl
                    c=a-b; t=sl[i]-m*b
                    if c==0: ok=t>=0
                    elif c>0: hi=min(hi,F(t,c))
                    else: lo=max(lo,F(t,c))
                    if not ok or lo>hi: ok=False;break
                if ok: out.append((s.ineq[f],s.Q[u],s.Q[v],lo,hi))
        return m,out
    def rule2(s,w,k):
        sl,fa=s.face(w,k); m,fs=s.m(w,k); out=[]
        fl=[i for i,(t,S,q) in enumerate(s.ineq) if t=='f']
        for f in fs:
            E=[j for j in fa if s.h[j][f]==1]
            for u in E:
                for v in E:
                    for g in fl:
                        if s.h[v][g]!=s.h[u][g]+1: continue
                        l=m*s.h[v][g]-sl[g]     # l*h(u)+(m-l)*h(v)=sl_g
                        if 0<=l<=m and all(l*a+(m-l)*b<=x for a,b,x in zip(s.h[u],s.h[v],sl)): out.append((s.ineq[f],s.Q[u],s.Q[v],s.ineq[g],l))
        return m,out
    def rule2g(s,w,k,first=True):
        sl,fa=s.face(w,k); N=len(sl); out=[]
        for u,v in itertools.combinations(fa,2):
            hu,hv=s.h[u],s.h[v]
            I=[i for i in range(N) if sl[i]>0 and (hu[i] or hv[i])]
            for a,b in itertools.combinations(I,2):
                D=hu[a]*hv[b]-hu[b]*hv[a]
                if abs(D)!=1: continue
                l=(sl[a]*hv[b]-sl[b]*hv[a])*D; q=(hu[a]*sl[b]-hu[b]*sl[a])*D
                if l<0 or q<0: continue
                if all(l*x+q*y<=z for x,y,z in zip(hu,hv,sl)):
                    out.append((s.Q[u],s.Q[v],l,q,s.ineq[a],s.ineq[b]))
                    if first: return out
        return out
def r3(n,lines,extra=()):
    L=[sum(1<<i for i in l) for l in lines]
    return [b for b in (sum(1<<i for i in c) for c in itertools.combinations(range(n),3)) if not any(b&~l==0 for l in L)]
def parse(t,mp=None): return [tuple(int(c) if mp is None else mp[int(c)] for c in x) for x in t.split()]
