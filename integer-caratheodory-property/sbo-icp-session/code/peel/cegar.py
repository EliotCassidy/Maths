"""Exact decision (z3 over Q, CEGAR): does every interior point p of the pair admit one of the chosen rules?
Every rule instance is a finite conjunction of linear conditions c.s >= 0 in the slack vector s; its negation is a clause."""
import sys, random, z3
from pt import *
from math import lcm
class Cegar:
    def __init__(s,P,rules=('1p','2'),tmo=20000,seed=0,face=(),add=None):
        s.P=P; s.rules=rules; s.N=len(P.ineq); s.S=z3.Solver(); s.S.set('timeout',tmo); s.S.set('random_seed',seed); n=P.n
        s.w=[z3.Real('w%d'%i) for i in range(n)]; s.k=z3.Real('k'); s.S.add(z3.Sum(s.w)==P.r*s.k, s.k==1)
        s.sl=[]
        for i,(ty,X,q) in enumerate(P.ineq):
            t=z3.Sum([s.w[j] for j in range(n) if X>>j&1]); e=t if ty=='x' else q*s.k-t; s.sl.append(e)
            zero=all(h[i]==0 for h in P.h); s.S.add(e==0 if zero or i in face else e>0)
        s.zero={i for i in range(s.N) if all(h[i]==0 for h in P.h)}
        s.xc=[i for i in range(s.N) if P.ineq[i][0] in 'xc' and i not in s.zero]
        if add: add(s)
    def lin(s,c): return z3.Sum([v*s.sl[i] for i,v in c.items() if v]) if any(c.values()) else z3.RealVal(0)
    def conds(s,inst):
        P=s.P; h=P.h; ty=inst[0]; out=[]
        if ty=='1p':
            _,v,g=inst
            for i in range(s.N):
                if i!=g and h[v][i]: out.append({i:1,g:-h[v][i]})
        elif ty=='2':
            _,f,u,v,G=inst
            for i in s.xc:
                if i!=f: out.append({i:1,f:-1})
            a=h[v][G]; lam={f:a,G:-1}; out.append(lam); out.append({f:1-a,G:1})
            for i in range(s.N):
                x,y=h[u][i],h[v][i]
                if i==G or not(x or y): continue
                c={i:1}   # s_i - lam*x - (s_f-lam)*y
                c[f]=c.get(f,0)-a*x-(1-a)*y; c[G]=c.get(G,0)+x-y; out.append(c)
        else:
            _,u,v,a,b=inst; hu,hv=h[u],h[v]; D=hu[a]*hv[b]-hu[b]*hv[a]
            l={a:hv[b]*D,b:-hv[a]*D}; q={b:hu[a]*D,a:-hu[b]*D}; out+= [l,q]
            for i in range(s.N):
                x,y=hu[i],hv[i]
                if i in(a,b) or not(x or y): continue
                c={i:1}
                for j in (a,b): c[j]=c.get(j,0)-x*l[j]-y*q[j]
                out.append(c)
        return out
    def find(s,sv,maxn=6):
        """rule instances valid at slack vector sv"""
        P=s.P; h=P.h; N=s.N; out=[]; z=[i for i in range(N) if sv[i]==0]
        fa=[j for j in range(len(h)) if all(h[j][i]==0 for i in z)]
        if '1p' in s.rules:
            for v in fa:
                g=min((sv[i],i) for i in range(N) if h[v][i]==1)[1]
                if all(sv[i]>=h[v][i]*sv[g] for i in range(N)): out.append(('1p',v,g))
        if out: return out
        if '2' in s.rules:
            m=min(sv[i] for i in s.xc if sv[i]>0)
            for f in s.xc:
                if sv[f]!=m: continue
                E=[j for j in fa if h[j][f]==1]
                for u in E:
                    for v in E:
                        for G in range(N):
                            if P.ineq[G][0]!='f' or h[v][G]!=h[u][G]+1: continue
                            l=m*h[v][G]-sv[G]
                            if 0<=l<=m and all(l*a+(m-l)*b<=x for a,b,x in zip(h[u],h[v],sv)): out.append(('2',f,u,v,G))
        if out: return out
        if '2g' in s.rules:
            for u,v in itertools.combinations(fa,2):
                hu,hv=h[u],h[v]; I=[i for i in range(N) if sv[i]>0 and (hu[i] or hv[i])]
                for a,b in itertools.combinations(I,2):
                    D=hu[a]*hv[b]-hu[b]*hv[a]
                    if abs(D)!=1: continue
                    l=(sv[a]*hv[b]-sv[b]*hv[a])*D; q=(hu[a]*sv[b]-hu[b]*sv[a])*D
                    if l>=0 and q>=0 and all(l*x+q*y<=t for x,y,t in zip(hu,hv,sv)):
                        out.append(('2g',u,v,a,b))
                        if len(out)>=maxn: return out
        return out
    def run(s,maxit=100000,maxadd=6,rng=random.Random(1)):
        s.it=0; s.used={'1p':0,'2':0,'2g':0}
        while s.it<maxit:
            s.it+=1; r=s.S.check()
            if r==z3.unsat: return 'PROVED',None
            if r!=z3.sat: return 'UNKNOWN',None
            M=s.S.model(); w=[M.eval(x,model_completion=True).as_fraction() for x in s.w]; d=1
            for x in w: d=lcm(d,x.denominator)
            W=[int(x*d) for x in w]; K=d; sv=s.P.slack(W,K); I=s.find(sv)
            if not I: return 'FAIL',(W,K)
            rng.shuffle(I)
            for t in I[:maxadd]:
                s.used[t[0]]+=1; s.S.add(z3.Or([s.lin(c)<0 for c in s.conds(t)]))
        return 'MAXIT',None
if __name__=='__main__':
    import time
    S=(2,5,6,7,8); mp={g:i for i,g in enumerate(S)}
    P5=Pair(5,r3(5,parse('258 678',mp)),r3(5,parse('578 268',mp)))
    G=(0,2,4,5,6,7,8); mp={g:i for i,g in enumerate(G)}
    P7=Pair(7,r3(7,parse('078 568 248 257 046',mp)),r3(7,parse('078 468 267 457 025',mp)))
    U=[b for b in range(64) if pc(b)==3]; K4=[b for b in U if b not in (7,49,42,28)]; op=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
    PK=Pair(6,K4,op)
    for nm,P in(('P5',P5),('P7',P7),('K4',PK)):
        for ru in (('1p',),('2',),('1p','2'),('1p','2g')):
            t=time.time(); C=Cegar(P,ru); r=C.run(); print(nm,ru,r,C.it,C.used,round(time.time()-t,2),flush=True)
