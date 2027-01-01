"""Reads the shapes listed by shapes.cpp and sorts them into families and exceptions.  The missed classes are recomputed
from the definition.  No code is shared with core.h.  Then an exhaustive search in small boxes looks for omissions."""
import sys
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from multiprocessing import Pool
fs=[(s&1,s>>1&1,s>>2&1) for s in range(1,8)]; fs+=[tuple(-x for x in f) for f in fs]
dot=lambda f,v:f[0]*v[1]+f[1]*v[2]+f[2]*v[3]
def corners(e):
    p=[(0,0,0,0)]
    for v in e: p+=[tuple(a+b for a,b in zip(x,v)) for x in p]
    return p
def missed(e,pos):
    """classes of integral points missed by the smallest region, straight from the definition"""
    P=corners(e); lo=min(p[0] for p in P); hi=max(p[0] for p in P); R=max(dot(f,p) for f in fs for p in P)
    ine=[]
    for f in fs:
        sl={}
        for l in range(-2*R-1,2*R+2):
            v=[dot(f,p)+l*p[0] for p in P]; m=min(v)
            if pos and m==max(v): m-=1
            ine.append((f,l,m))
    got=set()
    for d in range(lo,hi+1):
        b={f:max(m-l*d for g,l,m in ine if g==f) for f in fs}
        for x in range(b[1,0,0],-b[-1,0,0]+1):
            for y in range(b[0,1,0],-b[0,-1,0]+1):
                if not b[1,1,0]<=x+y<=-b[-1,-1,0]: continue
                for z in range(b[0,0,1],-b[0,0,-1]+1):
                    if all(f[0]*x+f[1]*y+f[2]*z>=b[f] for f in fs): got.add((d&1,x&1,y&1,z&1))
    return set(product((0,1),repeat=4))-got
def red(v): return tuple(a&1 for a in v)
def satcls(e):
    e=[tuple(v) for v in e]
    while 1:
        for J in range(1,1<<len(e)):
            s=[sum(e[i][k] for i in range(len(e)) if J>>i&1) for k in range(4)]
            if not any(a&1 for a in s): break
        else: break
        e[min(i for i in range(len(e)) if J>>i&1)]=tuple(a//2 for a in s)
    return {red(c) for c in corners(e)}
four=lambda v:(v[1],v[2],v[3],-v[1]-v[2]-v[3])
key=lambda us:min(tuple(sorted(max(tuple(u[i] for i in p),tuple(-u[i] for i in p)) for u in us)) for p in permutations(range(4)))
BOX=((0,0,1,-1),(1,-1,0,0),(1,1,-1,-1)); CROSS=((0,0,0,0),(1,-1,-1,1),(1,-1,1,-1))
SHEAR=list(product((0,1,-1,2,-2),repeat=3))
def shear(e,n): return [four((0,)+tuple(v[i+1]-n[i]*v[0] for i in range(3))) for v in e]
def family(e):
    """name and degrees: axis, generator of type (1,1,-1,-1), the two others"""
    for n in SHEAR:
        u=shear(e,n); k=key(u); z=[(sum(map(abs,x)),v[0]) for x,v in zip(u,e)]
        if len(e)==4 and k==((0,0,0,0),)+BOX: return "box+axis",tuple(d for a,d in sorted(z))
        if len(e)==3 and k==BOX: return "box",tuple(d for a,d in sorted(z))
        if len(e)==3 and k==CROSS: return "cross",tuple(d for a,d in sorted(z))
def canon(e):
    """canonical form under permutations, sign, shears and signs of generators; separate from core.h"""
    D=max(v[0] for v in e); best=None
    for w in e:
        if w[0]!=D: continue
        for p in permutations(range(4)):
            for s in (1,-1):
                sp=lambda v:tuple(s*four(v)[i] for i in p)
                n=[x//D if D else 0 for x in sp(w)[:3]]; t=[]
                for v in e:
                    q=sp(v); q=(v[0],)+tuple(q[i]-n[i]*v[0] for i in range(3)); t.append(max(q,tuple(-a for a in q)) if v[0]==0 else q)
                t=tuple(sorted(t))
                if best is None or t<best: best=t
    return best
def miss(e):
    m=missed(e,len(e)==3); return m&satcls(e) if len(e)==3 else m
def work(l):
    a=list(map(int,l.split())); e=[tuple(a[i:i+4]) for i in range(0,len(a),4)]
    return e,family(e),sorted(miss(e))
def expected(L):
    o=set()
    for a in range(L+1):
        for b in range(a,L+1-a):
            for c in range(L+1-a-b):
                h=L-a-b-c
                if h: o.add(("box+axis",(h,a,b,c)))
                elif L%2==0: o.add(("box",(a,b,c)))
            h=L-a-b
            if h: o.add(("cross",(h,a,b)))
    return o
def rank(M):
    M=[list(r) for r in M]; r=0
    for c in range(4):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)): M[i]=[a*M[r][c]-b*M[i][c] for a,b in zip(M[i],M[r])]
        r+=1
    return r
def small(job):
    dg,e1,B=job; U=[x for x in product(range(-B,B+1),repeat=3) if all(abs(f[0]*x[0]+f[1]*x[1]+f[2]*x[2])<=B for f in fs)]; o=set(); n=0
    for us in product(*([(d,)+x for x in U] for d in dg[:-1])):
        if any(dg[i]==dg[i+1] and us[i]>=us[i+1] for i in range(len(us)-1)) or any(v[0]==0 and v<=(0,0,0,0) for v in us): continue
        e=[e1]+list(us)
        if rank(e)<len(e): continue
        n+=1
        if miss(e): o.add(canon(e))
    return n,o
def ends(a):
    """parallelograms of degree zero with sides a,b: the classes met by {min f<=f<=max f for all forms f}.
    Without a constant form all eight classes should be met, with one the four classes of its plane."""
    n=Counter(); g=lambda f,x:f[0]*x[0]+f[1]*x[1]+f[2]*x[2]
    if any(abs(g(f,a))>4 for f in fs): return n
    for b in product(range(-4,5),repeat=3):
        if b<=a or any(abs(g(f,a))+abs(g(f,b))>4 for f in fs) or rank([(0,)+a,(0,)+b])<2: continue
        flat=any(g(f,a)==0==g(f,b) for f in fs); n[flat,"all"]+=1; hi={f:max(g(f,a),0)+max(g(f,b),0) for f in fs}
        c={tuple(t&1 for t in x) for x in product(*(range(-hi[tuple(-t for t in e)],hi[e]+1) for e in ((1,0,0),(0,1,0),(0,0,1)))) if all(g(f,x)<=hi[f] for f in fs)}
        if len(c)<(4 if flat else 8): n[flat,key([four((0,)+a),four((0,)+b)])]+=1
    return n
if __name__=="__main__":
    Ls=int(sys.argv[1]); L=[l for f in sys.argv[2:] for l in open(f)]
    with Pool(4) as p:
        O=p.map(work,L,8); assert all(o[2] for o in O); known={canon(e) for e,_,_ in O}; assert len(known)==len(O)
        got=[f for _,f,_ in O if f]; want=set().union(*map(expected,range(Ls+1)))
        norm=lambda f:(f[0],f[1]) if f[0]!="box+axis" else (f[0],f[1][:1]+tuple(sorted(f[1][1:3]))+f[1][3:])
        want={f for f in want if f[0]!='box' or sorted(f[1])!=[0,1,1]}   # even class at degrees (0,1,1): Proposition 3
        assert len(set(map(norm,got)))==len(got) and set(map(norm,got))==want
        print("families, total degree at most",Ls,dict(sorted(Counter(f[0] for f in got).items())),"equal to all admissible degrees")
        for k in (3,4):
            X=[o for o in O if o[1] is None and len(o[0])==k]; print(f"exceptions with {k} generators: {len(X)}")
            for e,_,m in X: print("  "," ".join(f"({v[0]};"+",".join(map(str,four(v)))+")" for v in e)," missed"," ".join("".join(map(str,x)) for x in m))
        jobs=[(dg,e,B) for dg,B in (((0,0,2),3),((1,1,1),3),((0,2,2),3),((1,1,2),3),((0,1,1,1),2),((1,1,1,1),2)) for e in sorted({canon([(dg[-1],)+x])[0] for x in product(range(dg[-1]),repeat=3)})]
        R=p.map(small,jobs,1); o=set().union(*(r[1] for r in R))
        print("independent search in small boxes:",sum(r[0] for r in R),"shapes, missing a class up to symmetry",len(o),", not listed",len(o-known))
        E=sum(p.map(ends,[x for x in product(range(-4,5),repeat=3) if x>(0,0,0)],8),Counter())
        for flat in (False,True): print("end slices,","one form" if flat else "no form","constant:",E[flat,"all"],"parallelograms, missing a class",[k[1] for k in E if k[0]==flat and k[1]!="all"])
