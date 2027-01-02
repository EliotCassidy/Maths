"""Exact test of the two-swap lemma, and exact failures of two local rules. Standard library only."""
import itertools, random, sys
from fractions import Fraction as F
from exact import solve, sets

def det(M):
    M=[[F(x) for x in r] for r in M]; d=F(1); n=len(M)
    for c in range(n):
        q=next((i for i in range(c,n) if M[i][c]),None)
        if q is None: return F(0)
        if q!=c: M[c],M[q]=M[q],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            if M[i][c]: f=M[i][c]/M[c][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return d
def lemma(H,T,I,b1,b2,lam):
    """follow the proof: returns the two end simplices of the segment"""
    c1,c2=solve(T,b1),solve(T,b2); i0=min(I,key=lambda i:lam[i]); s=2*lam[i0]; A=[T[i] for i in range(len(T)) if i!=i0]+[b1,b2]
    w=[lam[i]-(lam[i0] if i in I else 0) for i in range(len(T)) if i!=i0]+[s,s]
    rel=[-(c2[i0]*c1[i]-c1[i0]*c2[i]) for i in range(len(T)) if i!=i0]+[c2[i0],-c1[i0]]
    assert all(sum(r*a[k] for r,a in zip(rel,A))==0 for k in range(len(b1)))
    out=[]
    for sg in (1,-1):
        t,z=min((w[k]/(-sg*rel[k]),k) for k in range(len(A)) if sg*rel[k]<0)
        new=[w[k]+sg*t*rel[k] for k in range(len(A))]; out.append((abs(det([A[k] for k in range(len(A)) if k!=z])),min(new),A[z]==b1))
    return out
def swaps(H,T,lam,r):
    """least index of a simplex containing the point after replacing exactly r vertices"""
    n=len(T); p=[sum(l*v[k] for l,v in zip(lam,T)) for k in range(n)]; best=None; rest=[v for v in H if v not in T]; co=[solve(T,v) for v in rest]; d0=abs(det(T))
    for new in itertools.combinations(co,r):
        for out in itertools.combinations(range(n),r):
            M=[[v[i] for v in new] for i in out]; d=abs(det(M))*d0
            if not d or d>=d0 or (best and d>=best): continue
            x=solve([tuple(v[i] for i in out) for v in new],[lam[i] for i in out])
            if min(x)>=0 and all(lam[i]-sum(a*v[i] for a,v in zip(x,new))>=0 for i in range(n) if i not in out): best=d
    return best
if __name__=="__main__":
    rng=random.Random(2); simp=four=hyp=0; types=[int(x) for x in open("hunt/t4.txt")]
    jobs=[(t,4) for t in types]+[(int(l),5) for l in open("hunt/five.txt")]
    for t,n in jobs:
        H=[v+(1,) for v in sets([S for S in range(1<<n) if t>>S&1],n)]
        for _ in range(400):
            T=rng.sample(H,n+1)
            if abs(det(T))!=2: continue
            simp+=1; I=next(I for k in range(2,n+2,2) for I in itertools.combinations(range(n+1),k) if all(sum(T[i][j] for i in I)%2==0 for j in range(n+1)))
            if len(I)!=4: continue
            four+=1; q=[sum(T[i][j] for i in I)//2 for j in range(n+1)]; ok=False
            for b in H:
                e=tuple(x-y for x,y in zip(q,b))
                if e not in H: continue
                c=solve(T,b)
                if c[I[0]].denominator==1 or max(map(abs,c))>1 or any(abs(c[i])!=F(1,2) for i in I): continue
                ok=True; w=[F(rng.randint(1,10**6)) for _ in T]; lam=[x/sum(w) for x in w]
                ends=lemma(H,T,I,b,e,lam); assert all(m>=0 for _,m,_ in ends) and any(d==1 for d,_,_ in ends) and all(d==1 for d,_,x in ends if not x)
            hyp+=ok
    print("simplices of index two",simp,"| half-sum of four vertices",four,"| hypothesis of the lemma holds",hyp)
    E=[[int(x) for x in l.split()] for l in open("swapfail.txt")]
    H=[v+(1,) for v in sets(E[0],6)]; T=[v+(1,) for v in sets(E[1],6)]; lam=[F(x,1000) for x in E[2]]; assert sum(lam)==1
    print("six elements, index",abs(det(T)),"| after one, two, three swaps:",*[swaps(H,T,lam,r) for r in (1,2,3)])
    H=[v+(1,) for v in sets([S for S in range(32) if 107703261>>S&1],5)]; T=[v+(1,) for v in sets([26,3,13,0,21],5)]; a=sets([16],5)[0]+(1,)
    lam=[F(x,1000) for x in (700,53,84,86,77)]; B=T+[a]; assert abs(det(B))==1 and sum(lam)==1; co=[solve(B,v) for v in H]
    assert min(c[5] for c in co)<0 and -1 not in [c[5] for c in co]; idx=set()
    for u in co:
        for v in co:
            if u[5]<0<v[5]:
                c=[v[5]*x-u[5]*y for x,y in zip(u,v)]; r=max((c[i]/lam[i],i) for i in range(5) if c[i]>0); idx.add(int(c[r[1]]))
    print("five elements, gap wall: indices reached with one base on each side:",sorted(idx))
