"""LC_f fails for F12 + (V8,V8) at (p1, 1/2): exact, all pairs of bases, all sums g1+g2 (n=20, r=10, both matroids contain the Vamos matroid, so are not gammoids)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import f12
from f12 import F,C as C1,E as E1
import itertools
pc=lambda x: bin(x).count('1'); n=8
cd=[(0,1,2,3),(0,1,4,5),(2,3,4,5),(2,3,6,7),(4,5,6,7)]   # Vamos: pairs 01,23,45,67; all unions of two pairs except 01|67 are circuit-hyperplanes
V={b for b in range(256) if pc(b)==4}-{sum(1<<i for i in c) for c in cd}
open('v8.in','w').write(f"8 {len(V)} "+' '.join(map(str,sorted(V)))+'\n')
rk=[max(pc(b&S) for b in V) for S in range(256)]; Q=sorted(V); D={}
for i in range(n): D[tuple(b>>i&1 for b in Q)]=F(1,2)
for S in range(1,256):
    v=tuple(rk[S]-pc(b&S) for b in Q); s=rk[S]-F(pc(S),2); assert s>=0; D[v]=min(D.get(v,s),s)
C2=[(v,s) for v,s in D.items() if any(v)]; assert all(s>0 for v,s in C2); mu=F(28,64); assert min(s for v,s in C2)>=mu
C1=[(v,F(s,64)) for v,s in C1]
def win(C,a,b):
    lo,hi=F(0),F(1); T=[]
    for v,s in C:
        x,y=v[a],v[b]
        if x==y:
            if mu*x>s: return None
            if mu*x==s: T.append((None,0))
        else:
            t=(s/mu-y)/(x-y); T.append((t,x-y))
            if x>y: hi=min(hi,t)
            else: lo=max(lo,t)
    return None if lo>hi else (lo,hi,T)
A=[w for a in E1 for b in E1 if (w:=win(C1,a,b))]; B=[w for a in range(len(Q)) for b in range(len(Q)) if (w:=win(C2,a,b))]
print('V8 bases',len(V),'feasible ordered pairs: part 1',len(A),', part 2',len(B)); odd=feas=0
cache={}
for lo,hi,T in A:
    for i,(l2,h2,T2) in enumerate(B):
        l,h=max(lo,l2),min(hi,h2)
        if l>h: continue
        feas+=1
        for t in {l,h}:
            d1={0}|{d for x,d in T if x==t}; d2={0}|{d for x,d in T2 if x==t}
            if 0<t<1 and any(abs(x+y)==1 for x in d1 for y in d2): odd+=1
        if l==0 or h==1: odd+=1
print('feasible pairs of the sum in E_f:',feas,' odd or single:',odd,'-> LC_f holds:',odd>0)
