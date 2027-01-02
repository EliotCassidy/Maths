"""Exact checks for the choice of the coordinate. Standard library only."""
import itertools, random
from fractions import Fraction as F
from exact import splits, sets, faces, elim, inside
D=[0,3,5,6,7,9,10,11,12,13,14]; V=sets(D,4)
def region(x): a,b,c,d=x; return a+b>c+d and a+c>b+d and a+d>b+c and 2*a<b+c+d and a+b+c+d<2
p=(F(59,100),F(49,100),F(42,100),F(48,100))
print("nearest coordinate fails at",*p,"in region",region(p),"splits",*[splits(V,p,e) for e in range(4)])
d=lambda f:[[a-b for a,b in zip(v,f[0])] for v in f]
good=[a+b for a in faces([v for v in V if v[0]==0]) for b in faces([v for v in V if v[0]==1]) if (lambda r0,r1,r:r[0]==r0[0]+r1[0] and r[1]==1)(elim(d(a)),elim(d(b)),elim(d(a)+d(b)))]
rng=random.Random(3); n=[0,0]; wrong=0
while min(n)<60:
    w=[F(rng.randint(0,40)**3) for _ in V]; s=sum(w)
    if rng.random()<.5: w[0]+=s*rng.randint(0,6); s=sum(w)           # also points close to the empty set
    x=tuple(sum(a*v[i] for a,v in zip(w,V))/s for i in range(4)); r=region(x)
    if n[r]>=60: continue
    n[r]+=1; wrong+=any(inside(c,x) for c in good)==r
print("first coordinate fails exactly in the region: points outside, inside, disagreements",*n,wrong)
