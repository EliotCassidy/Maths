"""F2 homology (reduced) of the complex of vertex sets spanning a saturated lattice. args file n from step maxN secs"""
import sys,itertools,time
from collections import Counter
def sat(rows,cache={}):
    """invariant factors all one? via integer elimination"""
    M=[list(r) for r in rows]; r=0; k=len(M[0]);
    # Smith-type test: gcd of maximal minors = 1 ; use column operations
    M=[list(c) for c in zip(*M)]  # k x m, want m x m unimodular pivots by row ops
    m=len(M[0])
    for c in range(m):
        while True:
            nz=[i for i in range(r,k) if M[i][c]]
            if not nz: return False
            q=min(nz,key=lambda i:abs(M[i][c])); M[r],M[q]=M[q],M[r]
            if len(nz)==1: break
            for i in range(r+1,k):
                f=M[i][c]//M[r][c]
                if f: M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        if abs(M[r][c])!=1: return False
        r+=1
    return True
def homology(V):
    """ranks of reduced homology, from sizes 0..rank"""
    N=len(V); d=len(V[0]); lev=[[()]]; S={()}
    for s in range(1,d+1):
        cur=[]
        for t in lev[-1]:
            for j in range(t[-1]+1 if t else 0,N):
                u=t+(j,)
                if all(u[:i]+u[i+1:] in S for i in range(s-1)) and sat([V[a] for a in u]): cur.append(u)
        S=set(cur); lev.append(cur)
    rk=[0]
    for s in range(1,d+1):
        ix={t:i for i,t in enumerate(lev[s-1])}; piv={}; r=0
        for u in lev[s]:
            v=0
            for i in range(s): v^=1<<ix[u[:i]+u[i+1:]]
            while v:
                b=v.bit_length()
                if b in piv: v^=piv[b]
                else: piv[b]=v; r+=1; break
        rk.append(r)
    rk.append(0)
    return [len(lev[s])-rk[s]-rk[s+1] for s in range(d+1)]
if __name__=="__main__":
    f,n,a,b,mx,secs=sys.argv[1],*map(int,sys.argv[2:7]); t0=time.time(); C=Counter(); ex={}
    L=open(f).read().split('\n')[:-1]
    for k in range(a,len(L),b):
        if time.time()-t0>secs: break
        l=L[k]; F=[S for S in range(1<<n) if int(l)>>S&1] if ' ' not in l else list(map(int,l.split()))
        if len(F)>mx: C['large']+=1; continue
        h=homology([tuple([X>>i&1 for i in range(n)]+[1]) for X in F]); key=tuple(h[:-1]); C[key]+=1; ex.setdefault(key,(k,len(F),h[-1]))
    print(f,C); print({k:v for k,v in ex.items() if any(k)})
