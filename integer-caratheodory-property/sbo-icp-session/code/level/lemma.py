"""Finite facts used in the hand proof, and a test of the insertion lemma on random instances in exact arithmetic."""
import random
from itertools import combinations,product
from math import gcd
from fractions import Fraction as Fr
from exact import solve,diagonal,level
# k distinct 0/1 points in any dimension: each coordinate is a 0/1 pattern of length k. Index = product of the diagonal.
def index(rows):
    d=diagonal(rows); p=1
    if d is None: return None
    for t in d: p*=t
    return p
for k,most in ((2,1),(3,1),(4,2),(5,3)):
    pats=[p for p in product((0,1),repeat=k) if p[0]==0 and any(p)]; worst=0; classes=set()
    for S in combinations(pats,k-1):           # some k-1 coordinates already separate affinely independent points; more only lower the index
        rows=[[1]+[p[i] for p in S] for i in range(k)]; q=index(rows)
        if q is None: continue
        worst=max(worst,q)
        if q>1:
            for f in product(range(q),repeat=k):
                if any(f) and all(sum(f[i]*rows[i][j] for i in range(k))%q==0 for j in range(k)): classes.add(tuple(Fr(a,q) for a in sorted(f)))
    assert worst==most; print(k,"points: largest index",worst,"classes",sorted(tuple(map(str,c)) for c in classes))
# insertion: index two, even set J of four vertices, x of total weight X < 6 min_J x, any split a+b
random.seed(5); done=0; bad0=0
while done<300:
    n=random.choice((7,8)); pts=[[1]+[random.randint(0,1) for _ in range(n-1)] for _ in range(n)]
    d=diagonal(pts)
    if d is None or index(pts)!=2: continue
    J=next((J for J in combinations(range(n),4) if all(sum(pts[i][e] for i in J)%2==0 for e in range(n))),None)
    if J is None: continue
    z=[sum(pts[i][e] for i in J)//2 for e in range(n)]; a=[1]; b=[1]
    for t in z[1:]:
        u=random.randint(0,1) if t==1 else t//2; a.append(u); b.append(t-u)
    if a in pts or b in pts: continue
    x=[Fr(random.randint(900,1100),1000) if i in J else Fr(random.randint(1,1000),1000*n) for i in range(n)]
    m=min(x[i] for i in J); X=sum(x)
    if X>=6*m: continue
    ca,cb=solve([list(p) for p in pts],a),solve([list(p) for p in pts],b); best=None
    def see(rows,w):
        global best
        t=level(rows,w)
        if t is not None and (best is None or t<best): best=t
    for c,u in ((ca,a),(cb,b)):
        t,i=min((x[i]/c[i],i) for i in range(n) if c[i]>0); see([u if k==i else pts[k] for k in range(n)],[t if k==i else x[k]-t*c[k] for k in range(n)])
    for p,q in combinations(range(n),2):
        D=ca[p]*cb[q]-cb[p]*ca[q]; c=ca if ca[J[0]].denominator==2 else cb
        assert 2*abs(D)==(abs(c[p]-c[q]) if p in J and q in J else abs(c[q]) if p in J else abs(c[p]) if q in J else 0)
        if D==0: continue
        s=(x[p]*cb[q]-cb[p]*x[q])/D; t=(ca[p]*x[q]-ca[q]*x[p])/D; w=[x[i]-s*ca[i]-t*cb[i] for i in range(n)]
        if s<0 or t<0 or any(w[i]<0 for i in range(n) if i not in(p,q)): continue
        R=[list(r) for r in pts]; R[p],R[q]=a,b; w[p],w[q]=s,t; see(R,w)
    assert best<=(X-4*m)/2<m; done+=1
print("insertion lemma: random instances",done,"all within the bound, index formulas confirmed")
