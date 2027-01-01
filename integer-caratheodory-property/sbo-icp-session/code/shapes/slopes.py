"""PART OF THE PROOF of Theorems 1 and 2 in shapes_REPORT.md: total degree at least 13.
Input: the regions listed by ../zerorank/slices.cpp, one per line, a prism flag and 14 bounds.  For each region up to
symmetry, positive relations between genuine facets force integral slopes to agree with a shear."""
from fractions import Fraction as Fr
from itertools import combinations,permutations,product
from collections import Counter
from math import gcd
import sys
from multiprocessing import Pool
M=[tuple(m>>i&1 for i in range(3)) for m in range(1,8)]
F=[tuple(-x for x in v) for v in M]+M   # slack i<7: b-f ; i>=7: f-a
def rank(rows):
    rows=[list(map(Fr,r)) for r in rows];r=0
    for c in range(len(rows[0]) if rows else 0):
        p=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(r+1,len(rows)):
            if rows[i][c]:
                q=rows[i][c]/rows[r][c]; rows[i]=[a-q*b for a,b in zip(rows[i],rows[r])]
        r+=1
    return r
def det(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
T=[(t,det(*(F[i] for i in t))) for t in combinations(range(14),3)]; T=[x for x in T if x[1]]
def circuits():
    out=[]
    for k in (2,3,4):
        for t in combinations(range(14),k):
            if rank([F[i] for i in t])!=k-1 or any(rank([F[i] for i in t if i!=q])!=k-1 for q in t): continue
            # kernel vector: brute force, coefficients are minors, at most two
            for c in product((1,2),repeat=k):
                if min(c)==2: continue
                if all(sum(a*F[i][j] for a,i in zip(c,t))==0 for j in range(3)):
                    out.append(tuple(i for a,i in zip(c,t) for _ in range(a)))
    return out
rel=circuits()
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def facets(c):   # constants: slack i = c[i]+F[i].u
    V=set()
    for t,D in T:
        A=[F[i] for i in t]; r=[-c[i] for i in t]; x=[]
        for j in range(3):
            B=[list(a) for a in A]
            for k in range(3): B[k][j]=r[k]
            x.append(2*det(*B)//D if 2*det(*B)%D==0 else None)
        assert None not in x   # vertices are half-integral
        if all(2*c[i]+dot(F[i],x)>=0 for i in range(14)): V.add(tuple(x))
    out=[]
    for i in range(14):
        W=[v for v in V if 2*c[i]+dot(F[i],v)==0]
        if len(W)>=3 and rank([[a-b for a,b in zip(w,W[0])] for w in W[1:]])==2: out.append(i)
    return out,V
def form(mask,r): # interval of u(S) for mask of {1,2,3,4}
    if mask&8:
        c=15^mask; return (-r[c+6],-r[c-1])
    return (r[mask-1],r[mask+6])
def images(r):
    for p in permutations(range(4)):
        for s in (1,-1):
            q=[]
            for m in range(1,8):
                k=sum(1<<p[i] for i in range(3) if m>>i&1); a,b=form(k,r); q.append((a,b) if s==1 else (-b,-a))
            t=[q[0][0]//2*2,q[1][0]//2*2,q[3][0]//2*2]; q=[(a-sum(t[i] for i in range(3) if m>>i&1),b-sum(t[i] for i in range(3) if m>>i&1)) for m,(a,b) in zip(range(1,8),q)]
            yield tuple(a for a,b in q)+tuple(b for a,b in q)
def reps(lines):
    o={}
    for l in lines:
        r=tuple(map(int,l.split())); k=min(images(r[1:])); assert o.setdefault(k,r[0])==r[0]
    return o

f=lambda s,u:sum(u[i] for i in range(3) if s>>i&1)
add=lambda p,v:tuple(a+b for a,b in zip(p,v))
def info(r):
    """sides: three facets with constant sum one.  s: relations with constant below s have full rank.  g: index of the facet lattice"""
    c=list(r[7:])+[-a for a in r[:7]]; fs,_=facets(c); S=set(fs); rl=[(sum(c[i] for i in q),q) for q in rel if set(q)<=S]
    sides=any(k==1 and len(set(q))==3==len(q) for k,q in rl); g=0
    for t,D in T:
        if set(t)<=S: g=gcd(g,D)
    s=next(k for k in range(1,20) if rank([[q.count(i) for i in fs] for d,q in rl if d<k])==len(fs)-3)
    return sides,s,g,fs,c
def inplane(vs):
    """parity classes of the integral points of the rational span of vs"""
    n=rank(vs); return {tuple(a&1 for a in x) for x in product(range(-3,4),repeat=3) if rank(list(vs)+[x])==n}
def key(vs):
    vs=[v+(-sum(v),) for v in vs]
    return min(tuple(sorted(max(tuple(u[i] for i in p),tuple(-u[i] for i in p)) for u in vs)) for p in permutations(range(4)))
def boxes(r,fs,c):
    """spatial parts of three generators (rank at least two) whose corners lie in the region; extra: a nonzero fourth fits"""
    P=[x for x in product(range(r[0],r[7]+1),range(r[1],r[8]+1),range(r[3],r[10]+1)) if all(c[i]+dot(F[i],x)>=0 for i in range(14))]
    PS=set(P); four=Counter(); three=Counter()
    for p in P:
        D=[tuple(a-b for a,b in zip(x,p)) for x in P if x!=p]
        for i,a in enumerate(D):
            for j in range(i,len(D)):
                b=D[j]; pa=add(p,a); pb=add(p,b); ab=add(pa,b)
                if ab not in PS or rank([a,b])<2: continue
                for e in D[j:]+[(0,0,0)]:
                    Q=[p,pa,pb,ab]; E=[add(q,e) for q in Q]
                    if not all(q in PS for q in E): continue
                    vs=[a,b,e]; full=rank(vs)==3
                    if full: four[key(vs),any(all(add(q,y) in PS for q in Q+E) for y in D)]+=1
                    if all(any(dot(F[i],v) for v in vs) or c[i]+dot(F[i],p)>=1 for i in fs) and (full or tuple(x&1 for x in p) in inplane(vs)): three[key(vs)]+=1
    return four,three
def work(r):
    sd,s,g,fs,c=info(r); w=max(r[i+7]-r[i] for i in range(7))
    return r,sd,s,g,w,([],[]) if sd else boxes(r,fs,c)
if __name__=="__main__":
    A=[tuple(map(int,l.split())) for l in open(sys.argv[1])]; R=reps(" ".join(map(str,a)) for a in A)
    with Pool(4) as p: O=p.map(work,sorted(R),2)
    X=[o for o in O if not o[1]]
    print(f"regions {len(A)}, up to symmetry {len(R)}, with the three sides of a unit prism as facets {len(O)-len(X)}, others {len(X)}")
    print("others: width at most",max(o[4] for o in X),"; constants of the relations below",dict(sorted(Counter(o[2] for o in X).items())))
    print("outside unit prisms: width at most",max(o[4] for o in O if not R[o[0]]))
    assert max(o[2] for o in X)<=6 and {o[3] for o in X}<={1,2}
    n=0
    for r,sd,s,g,w,_ in X:
        if g==1: continue
        H=[h for h in product((0,1),repeat=3) if any(h) and all(dot(F[i],h)%2==0 for i in info(r)[3])]; assert H==[(1,1,1)]
        sh=[f(k,(1,1,1)) for k in range(1,8)]; lo=[r[i]+sh[i] for i in range(7)]; hi=[r[i+7]+sh[i] for i in range(7)]; n+=1
        for q in A:   # every region missing the class inside the copy of r shifted by (1,1,1)
            q=q[1:]
            for e in product(*(range(-((q[j]-lo[j])//2),(hi[j]-q[j+7])//2+1) for j in (0,1,3))):
                a=[2*f(k,e) for k in range(1,8)]
                if all(lo[i]<=q[i]+a[i] and q[i+7]+a[i]<=hi[i] for i in range(7)):
                    i=info(q); assert not i[0] and i[1]==2 and i[2]==1 and all(q[j+7]-q[j]==1 for j in range(7))
    print("facet lattices of index two",n,", and two degrees later the slice is a single chamber")
    print("four generators:",sorted({k for o in X for k in o[5][0]}))
    print("three generators:",sorted({k for o in X for k in o[5][1]}))
