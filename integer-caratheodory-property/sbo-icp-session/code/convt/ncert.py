"""Extract a certificate from nwin.py: list of states in an order in which every move goes to an EARLIER state. usage: ncert.py N depth out.json"""
import sys,itertools,json
import nwin
from nwin import *
class S2(Solver):
    def __init__(s,N,tl): super().__init__(N,tl); s.mv={}; s.order=[]
    def win(s,m,P,dep):
        r=super().win(m,P,dep); key=canon(m,P)
        if r and key not in s.pos: s.pos[key]=len(s.order); s.order.append(key)
        return r
    pos={}
N=int(sys.argv[1]); dep=int(sys.argv[2]); s=S2(N,3000); P0=[x for x in itertools.product((0,1),repeat=N) if 2<=sum(x)<=N-2]
assert s.win([1]*N,P0,dep)
won={k for k,v in s.memo.items() if v is True}|{k for k in s.pos}
# second pass: for every won state pick moves into states won strictly earlier (s.order is a completion order)
def moves(m,S,W):
    k=len(m)
    for i in range(k):
        for j in range(i):
            if all(x[i]==x[j] for x in S): yield ('merge',i,j)
    for c in itertools.product((-1,0,1),repeat=k):
        if any(c) and not sum(c) and all(sum(a*b for a,b in zip(c,x))==0 for x in S): yield ('shift',c)
    for l,c in W:
        for lam in range(1,l):
            f=[lam*a%l for a in c]
            for t in range(1,max(1,min(m[i]*l//f[i] for i in range(k) if f[i]))+1):
                if all(t*f[i]<=l*m[i] for i in range(k)): yield ('dec',l,f,t)
def apply(m,S,mv):
    k=len(m)
    if mv[0]=='merge':
        _,i,j=mv; keep=[a for a in range(k) if a!=i]; return [m[a]+(m[i] if a==j else 0) for a in keep],{tuple(x[a] for a in keep) for x in S}
    if mv[0]=='shift':
        c=mv[1]; t=min(m[i] for i in range(k) if c[i]<0); m2=[a+t*b for a,b in zip(m,c)]; keep=[a for a in range(k) if m2[a]]; return [m2[a] for a in keep],{tuple(x[a] for a in keep) for x in S}
    _,l,f,t=mv; d=sum(f)//l; rest=[l*m[i]-t*f[i] for i in range(k)]; kp=[a//l for a in rest]; fr=[a%l for a in rest]; d2=sum(fr)//l; keep=[i for i in range(k) if kp[i]]; N2=set()
    for x in S:
        z=sum(a*b for a,b in zip(f,x))//l; z2=sum(a*b for a,b in zip(fr,x))//l
        for a in pats(d,z):
            for b in pats(d2,z2): N2.add(a+b+tuple(x[i] for i in keep))
    return [t]*d+[1]*d2+[kp[i] for i in keep],N2
def need(i,done):
    m,P=s.order[i]
    if i in done: return
    L=[]
    if len(m)>1:
        for S,W in bad(len(m),P):
            for mv in moves(m,S,W):
                a,b=apply(m,S,mv); 
                if len(a)>N: continue
                j=s.pos.get(canon(a,b))
                if j is not None and j<i: L.append((sorted(S),mv,j)); break
            else: raise SystemExit(f'no earlier target for state {i}')
        for _,_,j in L: need(j,done)
    done[i]=L
done={}; need(s.pos[canon([1]*N,P0)],done); ids=sorted(done); new={i:a for a,i in enumerate(ids)}
json.dump([dict(m=s.order[i][0],P=s.order[i][1],moves=[dict(S=S,mv=mv,to=new[j]) for S,mv,j in done[i]]) for i in ids],open(sys.argv[3],'w')); print('N',N,'states',len(ids),'moves',sum(len(done[i]) for i in ids))
