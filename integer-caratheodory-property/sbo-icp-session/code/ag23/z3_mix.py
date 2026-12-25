"""CEGAR: add rule-2 mixtures (u,v,G) lazily.  Exact test of a model for mixtures; learned clause valid for all (N,p)."""
import sys, itertools, time, z3
from z3_base import *
def lines_of(cls,ln,Q):   # all lines as sets: N lines, AG lines
    return [('N',L) for L in ln]+[('A',tuple(L)) for L in Q.L1]
def elig(Q,p,m,cls,ln,v):
    if any(set(v)<=set(L) for L in ln): return False
    K={x:tuple(c) for c in cls for x in c}
    if len({K[x] for x in v})<3: return False
    if Q.mode=='om' and any(x in K[Q.e] for x in v): return False
    for c in cls:
        if sum(p[x] for x in c)==1 and not set(c)&set(v): return False
    return True
def find_mix(Q,p,m,cls,ln):
    L=lines_of(cls,ln,Q); dem=[sum(p[x] for x in l)-2+2*m for _,l in L]
    idx=[i for i,d in enumerate(dem) if d>0]
    E=[v for v in Q.cand if elig(Q,p,m,cls,ln,v)]
    H={v:[sum(x in L[i][1] for x in v) for i in idx] for v in E}; D=[dem[i] for i in idx]; out=[]
    for u in E:
        for v in E:
            for j,i in enumerate(idx):
                if H[u][j]==H[v][j]+1:
                    lam=D[j]-H[v][j]*m
                    if 0<=lam<=m and all(lam*a+(m-lam)*b>=d for a,b,d in zip(H[u],H[v],D)): out.append((u,v,L[i]))
    return out,len(E)
cnt=[0]
def learn(Q,u,v,G):
    cnt[0]+=1; lam=z3.Real('lam%d'%cnt[0]); m=Q.m; k,L=G[0],G[1]
    if k=='A':
        a=sum(x in L for x in v); assert sum(x in L for x in u)==a+1
        Q.sol.add(lam==Q.p[L[0]]+Q.p[L[1]]+Q.p[L[2]]-2+2*m-a*m)
        Q.sol.add(z3.Or(lam<0,lam>m,Q.bad(((u,lam),(v,m-lam)))))
    else:
        K=None
        # representative non-parallel pair chosen inside G
        a,b=G[2]
        ind=lambda x: z3.BoolVal(True) if x in(a,b) else Q.CO(a,b,x)
        Q.sol.add(lam==Q.pL[a,b]-2+2*m-z3.Sum([z3.If(ind(x),m,0) for x in v]))
        hu=z3.Sum([z3.If(ind(x),z3.RealVal(1),z3.RealVal(0)) for x in u]); hv=z3.Sum([z3.If(ind(x),z3.RealVal(1),z3.RealVal(0)) for x in v])
        Q.sol.add(z3.Or(Q.PA(a,b),hu!=hv+1,lam<0,lam>m,Q.bad(((u,lam),(v,m-lam)))))
