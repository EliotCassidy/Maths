s=open('nw2.py').read()
a=s.index("def options("); b=s.index("class Solver:")
new='''from fractions import Fraction as F
from math import gcd
MAXK=7
def norm(m):
    g=0
    for x in m: g=gcd(g,x)
    return [x//g for x in m]
def rat(q):
    L=1
    for x in q: L=L*x.denominator//gcd(L,x.denominator)
    return norm([int(x*L) for x in q])
def nullsp(rows,k):
    A=[[F(int(x)) for x in r] for r in rows]+[[F(1)]*k]; r=0; piv=[]
    for c in range(k):
        p=next((i for i in range(r,len(A)) if A[i][c]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; q=A[r][c]; A[r]=[x/q for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]: q=A[i][c]; A[i]=[x-q*y for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
    return A[:r],piv,[c for c in range(k) if c not in piv]
def circuits(S,k):
    """minimal-support rational relations sum c_i v_i=0 on the patterns S (and the all-one row)"""
    A,piv,fr=nullsp(sorted(set(S)),k)
    if not fr: return []
    out={}
    for size in range(2,k+1):
        for T in itertools.combinations(range(k),size):
            if any(set(q)<=set(T) for q in out): continue
            B,pv,f2=nullsp([[x[i] for i in T] for x in S],size)
            if len(f2)==1:
                c=[F(0)]*size; c[f2[0]]=F(1)
                for row,q in zip(B,pv): c[q]=-row[f2[0]]
                if all(c):
                    z=[F(0)]*k
                    for i,q in zip(T,c): z[i]=q
                    L=1
                    for x in z: L=L*x.denominator//gcd(L,x.denominator)
                    out[T]=[int(x*L) for x in z]
    return list(out.values())
def options(m,S,W,N):
    k=len(m); opts=[]
    for i in range(k):
        for j in range(i):
            if all(x[i]==x[j] for x in S):
                keep=[a for a in range(k) if a!=i]; return [(-1,len(keep),norm([m[a]+(m[i] if a==j else 0) for a in keep]),{tuple(x[a] for a in keep) for x in S},('merge',i,j))]
    for c0 in circuits(S,k):
        for sg in (1,-1):
            c=[sg*x for x in c0]; t=min(F(m[i],-c[i]) for i in range(k) if c[i]<0); q=[a+t*b for a,b in zip(m,c)]; keep=[a for a in range(k) if q[a]]; m2=rat([q[a] for a in keep]); opts.append((-1,len(keep),m2,{tuple(x[a] for a in keep) for x in S},('shift',c)))
    if opts and not DEEP: return opts
    seen=set()
    for l,c in W:
        for lam in range(1,l):
            f=[lam*a%l for a in c]; d=sum(f)//l; tm=min(F(m[i]*l,f[i]) for i in range(k) if f[i])
            if (l,tuple(f)) in seen: continue
            seen.add((l,tuple(f)))
            for t in [tm]:
                q=[m[i]-t*F(f[i],l) for i in range(k)]; keep=[i for i in range(k) if q[i]]
                if d+len(keep)>MAXK: continue
                m2=rat([t]*d+[q[i] for i in keep]); N2=set()
                for x in S:
                    z=sum(a*b for a,b in zip(f,x))//l; r=tuple(x[i] for i in keep)
                    for a in pats(d,z): N2.add(a+r)
                opts.append((0,len(m2),m2,N2,('rdec',l,f,[t.numerator,t.denominator])))
    return opts+OLD(m,S,W,N,seen)
def OLD(m,S,W,N,_):
    k=len(m); opts=[]; seen=set()
    for l,c in W:
        for lam in range(1,l):
            f=[lam*a%l for a in c]; d=sum(f)//l
            if (l,tuple(f)) in seen: continue
            seen.add((l,tuple(f)))
            for t in range(1,min(m[i]*l//f[i] for i in range(k) if f[i])+1):
                rest=[l*m[i]-t*f[i] for i in range(k)]; kp=[a//l for a in rest]; fr=[a%l for a in rest]; d2=sum(fr)//l; keep=[i for i in range(k) if kp[i]]
                if d+d2+len(keep)>MAXK: continue
                m2=norm([t]*d+[1]*d2+[kp[i] for i in keep]); N2=set()
                for x in S:
                    z=sum(a*b for a,b in zip(f,x))//l; z2=sum(a*b for a,b in zip(fr,x))//l; r=tuple(x[i] for i in keep)
                    for a in pats(d,z):
                        for b in pats(d2,z2): N2.add(a+b+r)
                opts.append((0,len(m2),m2,N2,('dec',l,f,t)))
    return opts
DEEP=True
'''
s=s[:a]+new+s[b:]; s=s.replace("f'd{N}.json'","f'e{N}.json'")
open('nw4.py','w').write(s)
