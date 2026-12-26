"""Mason's criterion: M strict gammoid iff alpha(S)>=0 for all S, alpha(S)=|S|-r(S)-sum of alpha over flats properly contained in S. Dual = transversal."""
from pt import *
def rk(B,n):
    r=[0]*(1<<n)
    for b in B:
        s=b
        while True:
            r[s]=pc(s)
            if not s: break
            s=(s-1)&b
    for S in range(1<<n): 
        if r[S]!=pc(S) or S==0:
            r[S]=max((r[S^(1<<x)] for x in range(n) if S>>x&1),default=0)
    return r
def strict_gammoid(B,n):
    r=rk(B,n); N=1<<n; fl=[S for S in range(N) if all(S>>x&1 or r[S|1<<x]>r[S] for x in range(n))]; a={}
    for S in sorted(range(N),key=pc):
        v=pc(S)-r[S]-sum(a[F] for F in fl if F!=S and F&~S==0)
        a[S]=v
        if v<0: return False
    return True
def dual(B,n): return [((1<<n)-1)^b for b in B]
def kind(B,n): return ('strict gammoid ' if strict_gammoid(B,n) else '')+('transversal' if strict_gammoid(dual(B,n),n) else '')
if __name__=='__main__':
    import sys,pickle; from an import parse
    T=[t for t in range(128) if pc(t)==3]
    for j,(a,b) in enumerate(pickle.load(open('p43.pkl','rb'))): print('P7 pair',j,[kind([t for t in T if t not in x],7) for x in (a,b)])
    U=[b for b in range(64) if pc(b)==3]; print('control M(K4)',kind([b for b in U if b not in (7,49,42,28)],6),'| U(3,6)',kind(U,6))
    seen={}
    for fn in sys.argv[1:]:
        for l in open(fn):
            if 'AAA' not in l: continue
            n,A,B,p=parse(l); k=[]
            for M in (A,B):
                t=tuple(M)
                if t not in seen: seen[t]=kind(M,n)
                k.append(seen[t])
            if all(k): print(fn,l[:40],k)
